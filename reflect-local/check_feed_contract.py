#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Domain gate verifying the 5-line Octave pkg feeding toolchain self-tests."""
from __future__ import annotations

import os
import subprocess
import sys

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(THIS_DIR)
sys.path.insert(0, os.path.join(REPO_ROOT, "zreflect"))

from i18n import finish, main_selftest_or  # noqa: E402

TOOLS = (
    "tools/pkg_inspect.py",
    "tools/pkg_pack.py",
    "tools/build_oct.py",
    "tools/feed_pipeline.py",
)


def _run_tool_selftest(rel: str, root: str = REPO_ROOT) -> str | None:
    path = os.path.join(root, rel)
    if not os.path.isfile(path):
        return f"missing tool: {rel}"
    proc = subprocess.run(
        [sys.executable, path, "--selftest"],
        capture_output=True, text=True, check=False,
    )
    if proc.returncode == 0:
        return None
    tail = (proc.stdout + proc.stderr).strip().splitlines()
    return f"{rel} selftest failed: {tail[-1] if tail else proc.returncode}"


def problems(root: str = REPO_ROOT) -> list[str]:
    out: list[str] = []
    for rel in TOOLS:
        err = _run_tool_selftest(rel, root)
        if err:
            out.append(err)
    return out


def run(argv: list[str] | None = None) -> int:
    _ = argv
    probs = problems()
    return finish("feed-contract", probs, f"all {len(TOOLS)} feeding tools selftest ok")


def _cases():
    return [
        ("feed_contract.tools_ok", lambda: not problems(REPO_ROOT)),
        ("★ feed_contract.missing_tool_fails", lambda: _run_tool_selftest("tools/nonexistent.py") is not None),
    ]


if __name__ == "__main__":
    raise SystemExit(main_selftest_or(sys.argv[1:], "feed-contract", _cases, run))
