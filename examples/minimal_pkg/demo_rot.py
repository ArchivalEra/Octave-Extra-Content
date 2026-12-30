#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Blast test proving every gate in the 5-line feeding toolchain actually goes red."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))

import pkg_inspect  # noqa: E402

INSPECT = os.path.join(REPO_ROOT, "tools", "pkg_inspect.py")
PACK = os.path.join(REPO_ROOT, "tools", "pkg_pack.py")


def _must_fail(name: str, argv: list[str], expect_token: str) -> bool:
    proc = subprocess.run(argv, capture_output=True, text=True, check=False)
    combined = proc.stdout + proc.stderr
    ok = proc.returncode != 0 and expect_token in combined
    print(f"{'PASS' if ok else 'fail'} | {name} (rc={proc.returncode})")
    if not ok:
        print(f"       expected {expect_token!r}, got: {combined.strip()[:240]}")
    return ok


def main() -> int:
    results: list[bool] = []
    with tempfile.TemporaryDirectory() as td:
        pure = os.path.join(td, "pure-1.0.0.tar.gz")
        pkg_inspect._write_tar(pure, [
            ("pure-1.0.0/DESCRIPTION", b"Name: pure\nVersion: 1.0.0\n", "file"),
            ("pure-1.0.0/COPYING", b"GPL\n", "file"),
            ("pure-1.0.0/inst/a.m", b"1;\n", "file"),
        ])
        results.append(_must_fail(
            "tampered_sha256_fails",
            [sys.executable, INSPECT, pure, "--expected-sha256", "a" * 64],
            "SHA256_MISMATCH",
        ))

        lnk = os.path.join(td, "lnk.tar.gz")
        pkg_inspect._write_tar(lnk, [
            ("lnk/DESCRIPTION", b"Name: lnk\nVersion: 1.0.0\n", "file"),
            ("lnk/COPYING", b"GPL\n", "file"),
            ("lnk/inst/x", b"", "symlink"),
        ])
        results.append(_must_fail(
            "symlink_in_tar_fails",
            [sys.executable, INSPECT, lnk],
            "TAR_LINK_FORBIDDEN",
        ))

        trav = os.path.join(td, "trav.tar.gz")
        pkg_inspect._write_tar(trav, [("../evil.m", b"1;\n", "file")])
        results.append(_must_fail(
            "path_traversal_fails",
            [sys.executable, INSPECT, trav],
            "TAR_BAD_PATH",
        ))

        o64 = os.path.join(td, "o64")
        os.makedirs(o64)
        open(os.path.join(o64, "k.oct"), "wb").write(pkg_inspect.make_fake_side_module(wasm64=True))
        results.append(_must_fail(
            "wasm64_oct_into_wasm32_fails",
            [sys.executable, PACK, "--src-tar", pure, "--target", "wasm32",
             "--oct-dir", o64, "--out", os.path.join(td, "bad.tar.gz")],
            "ARCH_MISMATCH",
        ))

        with_src = os.path.join(td, "with_src-1.0.0.tar.gz")
        pkg_inspect._write_tar(with_src, [
            ("with_src-1.0.0/DESCRIPTION", b"Name: s\nVersion: 1.0.0\n", "file"),
            ("with_src-1.0.0/COPYING", b"GPL\n", "file"),
            ("with_src-1.0.0/src/a.cc", b"int x;\n", "file"),
        ])
        results.append(_must_fail(
            "src_into_wasi32_fails",
            [sys.executable, INSPECT, with_src, "--target", "wasi32"],
            "WASI32_SRC_FORBIDDEN",
        ))

        non_c = os.path.join(td, "nonc-1.0.0.tar.gz")
        pkg_inspect._write_tar(non_c, [
            ("nonc-1.0.0/DESCRIPTION", b"Name: n\nVersion: 1.0.0\nSystemRequirements: python, sympy\n", "file"),
            ("nonc-1.0.0/COPYING", b"GPL\n", "file"),
            ("nonc-1.0.0/inst/a.m", b"1;\n", "file"),
        ])
        results.append(_must_fail(
            "hidden_python_req_flagged_on_wasm32",
            [sys.executable, INSPECT, non_c, "--target", "wasm32"],
            "NON_C_REQUIREMENT",
        ))

    bad = sum(1 for ok in results if not ok)
    print(f"=== demo_rot: {len(results) - bad} PASS / {bad} fail ===")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
