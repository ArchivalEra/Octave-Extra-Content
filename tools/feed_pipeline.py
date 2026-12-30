#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Explicit Source -> Inspect -> Build/Passthrough -> Pack -> Verify -> Clean-Unpack pipeline.

Designed to be invoked either directly by CI/humans or as a single `shell=False`
step inside Einfacht `steps`. Emits a deterministic `feed_report.json` and
`SHA256SUMS` covering every produced tarball and rejected line verdict.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pkg_inspect  # noqa: E402
import pkg_pack  # noqa: E402


def _sha256_file(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _out_name(report: dict[str, object], target: str, api_version: str) -> str:
    base = f"{report['name']}-{report['version']}"
    if target in ("wasm32", "wasm64"):
        return f"{base}-{target}-{api_version}.tar.gz"
    return f"{base}-{target}.tar.gz"


def _process_one_target(
    src_tar: str,
    target: str,
    out_dir: str,
    *,
    oct_dir: str | None,
    api_version: str,
    aliases: dict[str, list[str]],
    expected_sha256: str,
    allow_non_c: bool,
) -> dict[str, object]:
    src_rep = pkg_inspect.inspect_tarball(src_tar, expected_sha256=expected_sha256)
    out_tar = os.path.join(out_dir, _out_name(src_rep, target, api_version))
    try:
        packed = pkg_pack.pack_for_target(
            src_tar, target, out_tar,
            oct_dir=oct_dir, api_version=api_version,
            aliases=aliases, expected_sha256=expected_sha256,
            allow_non_c=allow_non_c,
        )
    except pkg_inspect.InspectError as exc:
        return {
            "target": target,
            "status": "rejected",
            "code": exc.code,
            "reason": exc.message,
        }
    clean = pkg_inspect.inspect_tarball(out_tar, expected_sha256=str(packed["output_sha256"]))
    verdict = pkg_inspect.evaluate_target(
        clean, target, api_version=api_version, allow_non_c=allow_non_c,
    )
    if not verdict["ok"]:
        raise pkg_inspect.InspectError(
            "CLEAN_VERIFY_FAILED",
            f"{target}: {'; '.join(verdict['reasons'])}",  # type: ignore[arg-type]
        )
    return {
        "target": target,
        "status": "ok",
        "artifact": os.path.basename(out_tar),
        "sha256": packed["output_sha256"],
        "oct_count": packed["oct_count"],
        "file_count": packed["file_count"],
    }


def run_feed(
    src_tar: str,
    out_dir: str,
    targets: list[str],
    *,
    oct_dirs: dict[str, str] | None = None,
    api_version: str = pkg_inspect.DEFAULT_API,
    aliases: dict[str, list[str]] | None = None,
    expected_sha256: str = "",
    allow_non_c: bool = False,
) -> dict[str, object]:
    """Run the full feeding pipeline across `targets` and write manifest + SHA256SUMS."""
    os.makedirs(out_dir, exist_ok=True)
    src_rep = pkg_inspect.inspect_tarball(src_tar, expected_sha256=expected_sha256)
    results = [
        _process_one_target(
            src_tar, t, out_dir,
            oct_dir=(oct_dirs or {}).get(t),
            api_version=api_version,
            aliases=aliases or {},
            expected_sha256=expected_sha256,
            allow_non_c=allow_non_c,
        )
        for t in targets
    ]
    sums = [f"{r['sha256']}  {r['artifact']}" for r in results if r["status"] == "ok"]
    sums_path = os.path.join(out_dir, "SHA256SUMS")
    with open(sums_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(sums) + ("\n" if sums else ""))
    report = {
        "schema": 1,
        "source": {
            "name": src_rep["name"],
            "version": src_rep["version"],
            "sha256": src_rep["sha256"],
            "has_src": src_rep["has_src"],
            "non_c_requirements": src_rep["non_c_requirements"],
            "depends": src_rep["depends"],
        },
        "api_version": api_version,
        "results": results,
        "sha256sums_sha256": _sha256_file(sums_path),
    }
    report_path = os.path.join(out_dir, "feed_report.json")
    with open(report_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return report


def _parse_oct_map(items: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise pkg_inspect.InspectError("BAD_OCT_MAP", f"expected target=dir, got {item!r}")
        k, v = item.split("=", 1)
        if k not in pkg_inspect.TARGETS:
            raise pkg_inspect.InspectError("TARGET_UNKNOWN", f"unknown target {k!r}")
        out[k] = v
    return out


def _selftest() -> int:
    checks: list[tuple[str, bool]] = []
    with tempfile.TemporaryDirectory() as td:
        pure = os.path.join(td, "pure-1.0.0.tar.gz")
        pkg_inspect._write_tar(pure, [
            ("pure-1.0.0/DESCRIPTION", b"Name: pure\nVersion: 1.0.0\n", "file"),
            ("pure-1.0.0/COPYING", b"GPL\n", "file"),
            ("pure-1.0.0/inst/hi.m", b"function y = hi(); y = 1; end\n", "file"),
        ])
        out1 = os.path.join(td, "out1")
        out2 = os.path.join(td, "out2")
        r1 = run_feed(pure, out1, list(pkg_inspect.TARGETS))
        r2 = run_feed(pure, out2, list(pkg_inspect.TARGETS))
        statuses = {x["target"]: x["status"] for x in r1["results"]}  # type: ignore[index]
        checks.append(("pure_m_feeds_all_5_lines", all(v == "ok" for v in statuses.values())))
        checks.append(("feed_report_deterministic", r1["sha256sums_sha256"] == r2["sha256sums_sha256"]))
        checks.append(("sha256sums_written", os.path.isfile(os.path.join(out1, "SHA256SUMS"))))

        mixed = os.path.join(td, "mixed-1.0.0.tar.gz")
        pkg_inspect._write_tar(mixed, [
            ("mixed-1.0.0/DESCRIPTION", b"Name: mixed\nVersion: 1.0.0\n", "file"),
            ("mixed-1.0.0/COPYING", b"GPL\n", "file"),
            ("mixed-1.0.0/inst/f.m", b"1;\n", "file"),
            ("mixed-1.0.0/src/f.cc", b"int x;\n", "file"),
        ])
        o32 = os.path.join(td, "o32")
        os.makedirs(o32)
        open(os.path.join(o32, "f.oct"), "wb").write(pkg_inspect.make_fake_side_module(wasm64=False))
        rm = run_feed(mixed, os.path.join(td, "outm"), list(pkg_inspect.TARGETS), oct_dirs={"wasm32": o32})
        ms = {x["target"]: x["status"] for x in rm["results"]}  # type: ignore[index]
        checks.append(("mixed_wasm32_ok_and_wasi32_rejected",
                       ms["wasm32"] == "ok" and ms["wasi32"] == "rejected" and ms["cabi"] == "ok"))

    bad = sum(1 for _, ok in checks if not ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'fail'} | {name}")
    print(f"=== feed_pipeline selftest: {len(checks) - bad} PASS / {bad} fail ===")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in args:
        return _selftest()
    ap = argparse.ArgumentParser(description="Run the 5-line Octave pkg feeding pipeline.")
    ap.add_argument("--src-tar", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--target", choices=pkg_inspect.TARGETS, action="append")
    ap.add_argument("--oct-dir", action="append", default=[], help="target=/path/to/oct_dir")
    ap.add_argument("--api", default=pkg_inspect.DEFAULT_API)
    ap.add_argument("--alias", action="append", default=[])
    ap.add_argument("--expected-sha256", default="")
    ap.add_argument("--allow-non-c", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any requested target is rejected")
    ns = ap.parse_args(args)
    try:
        report = run_feed(
            ns.src_tar, ns.out_dir, ns.target or list(pkg_inspect.TARGETS),
            oct_dirs=_parse_oct_map(ns.oct_dir), api_version=ns.api,
            aliases=pkg_pack._parse_aliases(ns.alias),
            expected_sha256=ns.expected_sha256,
            allow_non_c=ns.allow_non_c,
        )
    except pkg_inspect.InspectError as exc:
        print(f"FAIL | {exc}", file=sys.stderr)
        return 1
    results = report["results"]
    for item in results:  # type: ignore[attr-defined]
        if item["status"] == "ok":
            print(f"OK     | {item['target']:6s} | {item['artifact']} ({item['sha256'][:12]}...)")
        else:
            print(f"REJECT | {item['target']:6s} | {item['code']}: {item['reason']}")
    rejected = sum(1 for item in results if item["status"] != "ok")  # type: ignore[attr-defined]
    if ns.strict and rejected:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
