#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Domain gate enforcing Static-Contract l2.1 license compliance offline."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(THIS_DIR)
sys.path.insert(0, os.path.join(REPO_ROOT, "zreflect"))

from i18n import finish, main_selftest_or  # noqa: E402

VALIDATOR = os.path.join(REPO_ROOT, "tools", "check-license-l2.py")


def problems(base: str | None = None) -> list[str]:
    """Run offline l2.1 license validator against `base` (defaults to repo root)."""
    target = REPO_ROOT if base is None else base
    if not os.path.isfile(VALIDATOR):
        return [f"missing validator: {VALIDATOR}"]
    proc = subprocess.run(
        [sys.executable, VALIDATOR, "--base", target],
        capture_output=True, text=True, check=False,
    )
    if proc.returncode == 0:
        return []
    tail = (proc.stdout + proc.stderr).strip().splitlines()
    return [line for line in tail[-5:] if line.strip()] or ["check-license-l2 failed"]


def run(argv: list[str] | None = None) -> int:
    _ = argv
    probs = problems()
    return finish("license-l2", probs, "l2.1 license contract ok")


def _selftest_bad_missing() -> bool:
    with tempfile.TemporaryDirectory() as td:
        return bool(problems(td))


def _cases():
    return [
        ("license_l2.repo_ok", lambda: not problems(REPO_ROOT)),
        ("★ license_l2.empty_dir_fails", _selftest_bad_missing),
    ]


if __name__ == "__main__":
    raise SystemExit(main_selftest_or(sys.argv[1:], "license-l2", _cases, run))
