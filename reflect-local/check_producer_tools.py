#!/usr/bin/env python3
"""Producer tools selftest and contract-decoupling gate for Octave-Extra-Content."""
from __future__ import annotations

import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "zreflect"))
from gate import main_selftest_or, meta, module_meta, repo  # noqa: E402

GATE = meta(
    "生产者工具与解耦闸门",
    "五个发布/解耦工具自证全绿；宿主市场表在场时实跑内容/分发解耦核验",
    runs_at="commit",
)

MODULE = module_meta(
    "生产者工具与解耦闸门",
    "把 tools/*.py 自证与跨协议解耦核验挂进 commit 相位",
    selftest=True,
)

PRODUCER_TOOLS = (
    "tools/make-manifest-v4.py",
    "tools/check-release-v4.py",
    "tools/upgrade-manifest-license.py",
    "tools/check-contract-decoupling.py",
    "tools/compare-release-payloads.py",
)

HOST_CATALOG = "/mnt/hdd/zcode-projects/Octave-Full-Wasm/site/assets/forge-catalog.json"


def _last_line(out):
    """Return the final non-empty output line, or a fallback marker."""
    lines = (out or "").strip().splitlines()
    return lines[-1] if lines else "no output"


def check_tools(root, tools, runner):
    """Run `--selftest` on declared `tools`; return list of error strings."""
    if not tools:
        return ["producer tools list is empty"]
    probs = []
    for rel in tools:
        full = os.path.join(root, rel)
        if not os.path.isfile(full):
            probs.append(f"missing tool: {rel}")
            continue
        rc, out = runner([sys.executable, rel, "--selftest"], root)
        if rc != 0:
            probs.append(f"{rel} --selftest failed (rc={rc}): {_last_line(out)}")
    return probs


def check_catalog_decoupling(root, catalog_path, runner):
    """Verify host market table decoupling when `catalog_path` exists locally."""
    if not isinstance(catalog_path, str) or not catalog_path.strip():
        return ["catalog path is empty"], None
    if not os.path.isfile(catalog_path):
        return [], f"skipped (host catalog absent on disk: {catalog_path})"
    rc, out = runner(
        [sys.executable, "tools/check-contract-decoupling.py", "--market", catalog_path],
        root,
    )
    if rc != 0:
        return [f"contract decoupling failed: {_last_line(out)}"], None
    return [], None


def _subproc_runner(cmd, cwd):
    """Execute `cmd` in `cwd` with timeout; return `(returncode, combined_output)`."""
    try:
        p = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return 127, f"runner error: {exc}"
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def run(_argv=()):
    """Execute producer tool selftests and optional host catalog decoupling check."""
    root = repo("")
    probs = check_tools(root, PRODUCER_TOOLS, _subproc_runner)
    cprobs, note = check_catalog_decoupling(root, HOST_CATALOG, _subproc_runner)
    probs.extend(cprobs)
    for err in probs:
        print(f"  - {err}", file=sys.stderr)
    if probs:
        print(f"check_producer_tools: {len(probs)} problem(s)", file=sys.stderr)
        return 1
    if note:
        print(f"check_producer_tools: ok ({note})")
    else:
        print(f"check_producer_tools: ok ({len(PRODUCER_TOOLS)} tools + host catalog decoupling)")
    return 0


def _cases():
    """Selftest cases covering normal pass, failure rejection, and empty-input guards."""
    import tempfile  # noqa: PLC0415

    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "tools"))
        tpath = os.path.join(d, "tools", "ok.py")
        with open(tpath, "w", encoding="utf-8") as fh:
            fh.write("# ok\n")
        cat = os.path.join(d, "forge-catalog.json")
        with open(cat, "w", encoding="utf-8") as fh:
            fh.write("{}\n")

        ok_pass = check_tools(d, ("tools/ok.py",), lambda _c, _r: (0, "PASS")) == []
        fail_tool = len(check_tools(d, ("tools/ok.py",), lambda _c, _r: (1, "fail"))) == 1
        empty_fail = len(check_tools(d, (), lambda _c, _r: (0, "PASS"))) == 1
        missing_fail = len(check_tools(d, ("tools/nope.py",), lambda _c, _r: (0, "PASS"))) == 1
        cat_pass, _ = check_catalog_decoupling(d, cat, lambda _c, _r: (0, "ok"))
        cat_fail, _ = check_catalog_decoupling(d, cat, lambda _c, _r: (1, "coupled"))
        cat_empty, _ = check_catalog_decoupling(d, "", lambda _c, _r: (0, "ok"))
        cat_skip, skip_note = check_catalog_decoupling(
            d, os.path.join(d, "absent.json"), lambda _c, _r: (1, "should not run")
        )
    return [
        ("producer_tools.all_pass", lambda: ok_pass),
        ("★ producer_tools.failed_selftest_rejected", lambda: fail_tool),
        ("★ producer_tools.empty_list_rejected", lambda: empty_fail),
        ("★ producer_tools.missing_file_rejected", lambda: missing_fail),
        ("producer_tools.decoupling_pass_and_skip", lambda: cat_pass == [] and cat_skip == [] and bool(skip_note)),
        ("★ producer_tools.decoupling_empty_path_rejected", lambda: len(cat_empty) == 1),
        ("★ producer_tools.decoupling_violation_rejected", lambda: len(cat_fail) == 1),
    ]


if __name__ == "__main__":
    sys.exit(main_selftest_or(sys.argv[1:], "check_producer_tools", _cases, run))
