#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Synthetic end-to-end demo of the 5-line Octave pkg feeding pipeline.

Zero real Octave Forge packages are included. Generates three synthetic tarballs
in a temporary directory (pure-.m, mixed C++ with fake wasm32/wasm64 dylink.0
side modules, and Python-dependent symbolic-like stub) and drives them through
`tools/feed_pipeline.py` as explicit `shell=False` steps.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))

import pkg_inspect  # noqa: E402

PIPELINE = os.path.join(REPO_ROOT, "tools", "feed_pipeline.py")


def _run_step(argv: list[str]) -> str:
    proc = subprocess.run(argv, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"step failed (rc={proc.returncode}): {argv}\n{proc.stdout}{proc.stderr}")
    return proc.stdout


def _build_fixtures(td: str) -> tuple[str, str, str, str, str]:
    pure = os.path.join(td, "pure-1.0.0.tar.gz")
    pkg_inspect._write_tar(pure, [
        ("pure-1.0.0/DESCRIPTION", b"Name: pure\nVersion: 1.0.0\nLicense: GPL-3.0-or-later\n", "file"),
        ("pure-1.0.0/COPYING", b"GPL-3.0-or-later\n", "file"),
        ("pure-1.0.0/inst/id_demo.m", b"function y = id_demo(x); y = x; end\n", "file"),
    ])
    mixed = os.path.join(td, "mixed-1.0.0.tar.gz")
    pkg_inspect._write_tar(mixed, [
        ("mixed-1.0.0/DESCRIPTION", b"Name: mixed\nVersion: 1.0.0\nLicense: GPL-3.0-or-later\n", "file"),
        ("mixed-1.0.0/COPYING", b"GPL-3.0-or-later\n", "file"),
        ("mixed-1.0.0/inst/m_helper.m", b"function y = m_helper(x); y = x + 1; end\n", "file"),
        ("mixed-1.0.0/src/k.cc", b"// synthetic source stub\n", "file"),
    ])
    sym_stub = os.path.join(td, "symstub-1.0.0.tar.gz")
    pkg_inspect._write_tar(sym_stub, [
        ("symstub-1.0.0/DESCRIPTION",
         b"Name: symstub\nVersion: 1.0.0\nSystemRequirements: python, sympy\n", "file"),
        ("symstub-1.0.0/COPYING", b"GPL-3.0-or-later\n", "file"),
        ("symstub-1.0.0/inst/stub.m", b"function y = stub(); y = 0; end\n", "file"),
    ])
    o32 = os.path.join(td, "oct32")
    o64 = os.path.join(td, "oct64")
    os.makedirs(o32)
    os.makedirs(o64)
    open(os.path.join(o32, "k.oct"), "wb").write(pkg_inspect.make_fake_side_module(wasm64=False))
    open(os.path.join(o64, "k.oct"), "wb").write(pkg_inspect.make_fake_side_module(wasm64=True))
    return pure, mixed, sym_stub, o32, o64


def run_demo() -> int:
    with tempfile.TemporaryDirectory() as td:
        pure, mixed, sym_stub, o32, o64 = _build_fixtures(td)
        out_pure = os.path.join(td, "out_pure")
        out_mixed = os.path.join(td, "out_mixed")
        out_sym = os.path.join(td, "out_sym")

        steps = [
            [sys.executable, PIPELINE, "--src-tar", pure, "--out-dir", out_pure, "--strict"],
            [sys.executable, PIPELINE, "--src-tar", mixed, "--out-dir", out_mixed,
             "--oct-dir", f"wasm32={o32}", "--oct-dir", f"wasm64={o64}"],
            [sys.executable, PIPELINE, "--src-tar", sym_stub, "--out-dir", out_sym],
        ]
        for argv in steps:
            print(_run_step(argv).rstrip())

        rep_m = json.load(open(os.path.join(out_mixed, "feed_report.json"), encoding="utf-8"))
        ms = {r["target"]: r["status"] for r in rep_m["results"]}
        assert ms == {"wasm32": "ok", "wasm64": "ok", "wasi32": "rejected", "cabi": "ok", "nshm": "ok"}, ms

        rep_s = json.load(open(os.path.join(out_sym, "feed_report.json"), encoding="utf-8"))
        ss = {r["target"]: r["status"] for r in rep_s["results"]}
        assert ss == {"wasm32": "rejected", "wasm64": "rejected", "wasi32": "rejected", "cabi": "ok", "nshm": "ok"}, ss

    print("DEMO OK | synthetic 5-line feed pipeline verified (pure/mixed/non-C)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_demo())
