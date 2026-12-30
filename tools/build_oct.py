#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Parameterized em++ side-module builder for wasm32/wasm64 Octave `.oct` modules.

Replaces hardcoded container scripts with explicit `--target`, `--sdk`, `--src-dir`,
`--out-dir`, and JSON recipe inputs. Always invokes `subprocess.run(..., shell=False)`
and supports `--dry-run` so build plans are verifiable without Emscripten installed.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

WASM_TARGETS = ("wasm32", "wasm64")
_REQUIRED_RECIPE_KEYS = ("name", "modules")


class BuildError(ValueError):
    """Structured build-driver failure carrying a machine-readable code."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code


def load_recipe(path: str) -> dict[str, object]:
    """Load and validate a minimal JSON build recipe."""
    if not os.path.isfile(path):
        raise BuildError("RECIPE_MISSING", f"recipe not found: {path}")
    data = json.load(open(path, encoding="utf-8"))
    if not isinstance(data, dict):
        raise BuildError("RECIPE_BAD", "recipe must be a JSON object")
    for key in _REQUIRED_RECIPE_KEYS:
        if key not in data or not data[key]:
            raise BuildError("RECIPE_BAD", f"missing or empty required key: {key}")
    mods = data["modules"]
    if not isinstance(mods, list) or not mods:
        raise BuildError("RECIPE_BAD", "modules must be a non-empty list")
    for mod in mods:
        _validate_module(mod)
    return data


def _validate_module(mod: object) -> None:
    if not isinstance(mod, dict):
        raise BuildError("RECIPE_BAD", "each module entry must be an object")
    if not isinstance(mod.get("name"), str) or not mod["name"].strip():
        raise BuildError("RECIPE_BAD", "module missing non-empty name")
    srcs = mod.get("sources")
    if not isinstance(srcs, list) or not srcs or any(not isinstance(s, str) for s in srcs):
        raise BuildError("RECIPE_BAD", f"module {mod['name']} needs non-empty sources list")
    flags = mod.get("flags", [])
    if not isinstance(flags, list) or any(not isinstance(f, str) for f in flags):
        raise BuildError("RECIPE_BAD", f"module {mod['name']} flags must be a string list")


def _arch_flags(target: str) -> list[str]:
    if target == "wasm64":
        return ["-sMEMORY64=1", "-pthread"]
    return []


def plan_commands(
    recipe: dict[str, object],
    target: str,
    sdk: str,
    octave_ver: str,
    src_dir: str,
    out_dir: str,
    *,
    compiler: str = "em++",
    include_dirs: list[str] | None = None,
) -> list[list[str]]:
    """Build exact `shell=False` argv sequences for every module in `recipe`."""
    if target not in WASM_TARGETS:
        raise BuildError("TARGET_INVALID", f"build_oct supports only {WASM_TARGETS}, got {target!r}")
    incs = [
        f"-I{os.path.join(sdk, 'include', f'octave-{octave_ver}')}",
        f"-I{os.path.join(sdk, 'include', f'octave-{octave_ver}', 'octave')}",
        f"-I{src_dir}",
    ] + [f"-I{d}" for d in (include_dirs or [])]
    base = [
        compiler, "-DHAVE_CONFIG_H", "-O2", "-std=c++17",
        "-fwasm-exceptions", "-fPIC", *_arch_flags(target), *incs,
    ]
    link_base = [
        compiler, "-sSIDE_MODULE=1", "-fPIC", "-O2",
        "-fwasm-exceptions", "-shared", *_arch_flags(target),
    ]
    cmds: list[list[str]] = []
    for mod in recipe["modules"]:  # type: ignore[attr-defined]
        objs: list[str] = []
        for s in mod["sources"]:
            obj = os.path.join(out_dir, f"{mod['name']}--{os.path.basename(s)}.o")
            cmds.append([*base, *mod.get("flags", []), "-c", os.path.join(src_dir, s), "-o", obj])
            objs.append(obj)
        out_oct = os.path.join(out_dir, f"{mod['name']}.oct")
        cmds.append([*link_base, *objs, "-o", out_oct])
    return cmds


def run_build(cmds: list[list[str]], out_dir: str, *, dry_run: bool) -> int:
    """Execute planned commands sequentially with `shell=False`, or print plan."""
    if dry_run:
        print(json.dumps({"steps": [{"argv": c} for c in cmds]}, indent=2))
        return 0
    if not cmds or shutil.which(cmds[0][0]) is None:
        exe = cmds[0][0] if cmds else "em++"
        raise BuildError("COMPILER_MISSING", f"compiler not found on PATH: {exe}")
    os.makedirs(out_dir, exist_ok=True)
    for argv in cmds:
        proc = subprocess.run(argv, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise BuildError("COMPILE_FAILED", f"{argv!r}: {proc.stderr[-400:]}")
    return 0


def _selftest() -> int:
    checks: list[tuple[str, bool]] = []
    with tempfile.TemporaryDirectory() as td:
        rp = os.path.join(td, "demo.json")
        open(rp, "w", encoding="utf-8").write(json.dumps({
            "name": "demo",
            "modules": [{"name": "foo", "sources": ["foo.cc"], "flags": ["-DEXTRA=1"]}],
        }))
        rec = load_recipe(rp)
        c32 = plan_commands(rec, "wasm32", "/sdk", "11.3.0", "/src", os.path.join(td, "o32"))
        c64 = plan_commands(rec, "wasm64", "/sdk", "11.3.0", "/src", os.path.join(td, "o64"))
        checks.append(("wasm32_has_no_memory64", "-sMEMORY64=1" not in " ".join(c32[0])))
        checks.append(("wasm64_has_memory64_and_pthread",
                       "-sMEMORY64=1" in c64[0] and "-pthread" in c64[1]))
        checks.append(("side_module_flag_present", "-sSIDE_MODULE=1" in c32[1]))
        try:
            plan_commands(rec, "wasi32", "/sdk", "11.3.0", "/src", td)
            checks.append(("wasi32_rejected", False))
        except BuildError as exc:
            checks.append(("wasi32_rejected", exc.code == "TARGET_INVALID"))
        bad_rp = os.path.join(td, "bad.json")
        open(bad_rp, "w", encoding="utf-8").write('{"name": "x", "modules": []}')
        try:
            load_recipe(bad_rp)
            checks.append(("empty_modules_rejected", False))
        except BuildError as exc:
            checks.append(("empty_modules_rejected", exc.code == "RECIPE_BAD"))

    bad = sum(1 for _, ok in checks if not ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'fail'} | {name}")
    print(f"=== build_oct selftest: {len(checks) - bad} PASS / {bad} fail ===")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in args:
        return _selftest()
    ap = argparse.ArgumentParser(description="Build wasm32/wasm64 .oct modules from a recipe.")
    ap.add_argument("--recipe", required=True)
    ap.add_argument("--target", required=True, choices=WASM_TARGETS)
    ap.add_argument("--sdk", required=True)
    ap.add_argument("--octave-ver", default="11.3.0")
    ap.add_argument("--src-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--compiler", default="em++")
    ap.add_argument("--include-dir", action="append", default=[])
    ap.add_argument("--dry-run", action="store_true")
    ns = ap.parse_args(args)
    try:
        rec = load_recipe(ns.recipe)
        cmds = plan_commands(
            rec, ns.target, ns.sdk, ns.octave_ver, ns.src_dir, ns.out_dir,
            compiler=ns.compiler, include_dirs=ns.include_dir,
        )
        return run_build(cmds, ns.out_dir, dry_run=ns.dry_run)
    except BuildError as exc:
        print(f"FAIL | {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
