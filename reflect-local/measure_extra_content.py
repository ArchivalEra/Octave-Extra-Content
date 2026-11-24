#!/usr/bin/env python3
"""Octave-Extra-Content data layer: measure shelf dossiers, tool selftests, releases, and recipes."""
from __future__ import annotations

import glob
import json
import os
import shlex
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "zreflect"))
from facts import fact  # noqa: E402
from gate import activate_or_fatal, module_meta  # noqa: E402

MODULE = module_meta(
    "OEC data layer",
    "Measure package dossiers, tool selftests, published releases, and recipe upstream bytes",
    selftest=False,
)

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Recipe upstream bytes on persistent local disk; omit when absent rather than fabricating 0.
# Repo HEAD tip never enters FACTS.json (self-mutating input violates replay convergence).
LLVM_BUNDLE = os.environ.get(
    "LLVM_BUNDLE",
    "/mnt/hdd/zcode-projects/LLVM-wasm/release/llvm-wasm-bundle-v0.1.3.tar.gz",
)
PYODIDE_CORE = os.environ.get(
    "PYODIDE_CORE",
    "/mnt/hdd/octave-wasm-build/symprobe/cache/pyodide-core-314.0.7.tar.bz2",
)
_NEEDS_CAP_TOKEN = "".join(chr(c) for c in (0x80FD, 0x529B, 0x5C42, 0x9700, 0x6C42))


def _one(cmd):
    """Run one bare-value shell command; return stripped stdout or None on failure."""
    try:
        p = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=REPO,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if p.returncode != 0:
        return None
    return p.stdout.strip()


def _measure_shelf(facts):
    """Measure package dossier counts and capability/oct attributes under `packages/`."""
    n_packs = len(glob.glob(os.path.join(REPO, "packages", "*.json")))
    if n_packs:
        facts["shelf_packs"] = fact(
            n_packs,
            "ls packages/*.json | wc -l",
            "packages/",
            "package dossier count (one JSON file per package)",
        )
    n_ver = _one("grep -l '\"verified\": {' packages/*.json | wc -l")
    if n_ver is not None and n_ver.isdigit():
        facts["shelf_verified"] = fact(
            int(n_ver),
            "grep -l '\"verified\": {' packages/*.json | wc -l",
            "packages/",
            "probed/verified package count (unverified entries stay off shelf)",
        )
    versions_cmd = (
        "python3 -c \"import json,glob;print(sum(len(json.load(open(f))['versions']) "
        "for f in glob.glob('packages/*.json')))\""
    )
    n_versions = _one(versions_cmd)
    if n_versions is not None and n_versions.isdigit():
        facts["shelf_versions"] = fact(
            int(n_versions),
            versions_cmd,
            "packages/",
            "total version candidate entries across all package dossiers",
        )
    oct_cmd = (
        "python3 -c \"import json,glob;print(sum(1 for f in glob.glob('packages/*.json') "
        "if any('oct' in (v.get('kinds') or []) for v in json.load(open(f))['versions'])))\""
    )
    n_oct = _one(oct_cmd)
    if n_oct is not None and n_oct.isdigit():
        facts["shelf_oct_packs"] = fact(
            int(n_oct),
            oct_cmd,
            "packages/",
            "packages containing foreign-arch precompiled .oct binaries",
        )
    needs_cmd = f"grep -l '{_NEEDS_CAP_TOKEN}' packages/*.json | wc -l"
    n_needs = _one(needs_cmd)
    if n_needs is not None and n_needs.isdigit():
        facts["shelf_needs_capability"] = fact(
            int(n_needs),
            needs_cmd,
            "packages/",
            "packages declaring capability-layer requirement (pure .m needing runtime)",
        )


def _measure_upstream_bytes(facts):
    """Measure local recipe upstream archives when present on persistent disk."""
    targets = (
        (
            LLVM_BUNDLE,
            "llvm_bundle_sha",
            "llvm_bundle_bytes",
            "recipes/llvm-wasm.md",
            "LLVM-wasm toolchain bundle",
        ),
        (
            PYODIDE_CORE,
            "pyodide_core_sha",
            "pyodide_core_bytes",
            "recipes/pyodide.md",
            "Pyodide runtime core",
        ),
    )
    for path, sha_key, bytes_key, source, label in targets:
        if not os.path.isfile(path):
            continue
        qpath = shlex.quote(path)
        sha_cmd = f"sha256sum {qpath} | cut -d' ' -f1"
        size_cmd = f"stat -c%s {qpath}"
        sha = _one(sha_cmd)
        size = _one(size_cmd)
        if sha and size and size.isdigit():
            facts[sha_key] = fact(sha, sha_cmd, source, f"{label} SHA-256")
            facts[bytes_key] = fact(int(size), size_cmd, source, f"{label} byte size")


def measure():
    """Measure all live disk and release-surface facts for Octave-Extra-Content."""
    facts: dict[str, dict[str, object]] = {}
    _measure_shelf(facts)

    selftest_cmd = (
        "python3 -c \"import subprocess,sys;"
        "p=subprocess.run([sys.executable,'tools/forge-shelf.py','--selftest'],capture_output=True,text=True);"
        "sys.exit(p.returncode) if p.returncode else "
        "print(sum(1 for ln in p.stdout.splitlines() if ln.startswith('PASS')))\""
    )
    n_pass = _one(selftest_cmd)
    if n_pass is not None and n_pass.isdigit():
        facts["tool_selftest_pass"] = fact(
            int(n_pass),
            selftest_cmd,
            "tools/forge-shelf.py",
            "forge-shelf.py selftest pass count",
        )

    rel_cmd = (
        "gh api 'repos/ArchivalEra/Octave-Extra-Content/releases?per_page=100' "
        "--jq '[.[]|select(.draft==false)]|length' 2>/dev/null"
    )
    n_rel = _one(rel_cmd)
    if n_rel is not None and n_rel.isdigit():
        facts["releases_published"] = fact(
            int(n_rel),
            rel_cmd,
            "github releases",
            "published non-draft GitHub releases owned by this origin",
        )

    for key, d, what in (
        ("recipes_count", "recipes", "capability-layer supply recipe count"),
        ("docs_count", "docs", "retained technical reference doc count"),
        ("port_docs_count", "port", "synced port specification doc count"),
    ):
        n = len(glob.glob(os.path.join(REPO, d, "*.md")))
        if n:
            facts[key] = fact(n, f"ls {d}/*.md | wc -l", f"{d}/", what)

    ret_cmd = "python3 -c \"import json;print(len(json.load(open('retractions.json'))['retractions']))\""
    n_ret = _one(ret_cmd)
    if n_ret is not None and n_ret.isdigit():
        facts["retractions_count"] = fact(
            int(n_ret),
            ret_cmd,
            "retractions.json",
            "retracted assertions guarded against resurfacing",
        )

    _measure_upstream_bytes(facts)
    return facts


if __name__ == "__main__":
    _rc = activate_or_fatal()
    if _rc:
        sys.exit(_rc)
    print(json.dumps(measure(), ensure_ascii=False, indent=1))
