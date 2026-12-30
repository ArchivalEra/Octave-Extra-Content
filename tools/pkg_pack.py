#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Deterministic Octave Forge package packager for the five Octave-Full-Wasm lines.

- Always parses input strictly via `pkg_inspect` (no silent symlink skipping).
- For `wasm32` / `wasm64`: strips `src/`, validates `.oct` dylink.0 arch, injects
  `<top>/inst/<triple>-<api>/*.oct` and optional `PKG_ADD autoload()`.
- For `wasi32`: rejects any `.oct`, `.mex`, or `oct_dir` loudly and strips nothing
  silently (pure `.m` only).
- For `cabi` / `nshm`: emits verified deterministic passthrough source/pure-.m tarball.
- Uses fixed gzip mtime=0 and tar uid/gid/mtime=0 so identical inputs give identical SHA256.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import sys
import tarfile
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pkg_inspect  # noqa: E402


def _add_det_file(tf: tarfile.TarFile, arcname: str, data: bytes, mode: int = 0o644) -> None:
    info = tarfile.TarInfo(name=arcname)
    info.size = len(data)
    info.mode = mode
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    info.mtime = 0
    tf.addfile(info, io.BytesIO(data))


def _load_oct_dir(oct_dir: str, target: str) -> list[tuple[str, bytes]]:
    if not os.path.isdir(oct_dir):
        raise pkg_inspect.InspectError("OCT_DIR_MISSING", f"oct_dir not found: {oct_dir}")
    out: list[tuple[str, bytes]] = []
    for name in sorted(os.listdir(oct_dir)):
        if not name.endswith(".oct"):
            continue
        data = open(os.path.join(oct_dir, name), "rb").read()
        got = pkg_inspect.arch_of_bytes(data)
        if got != target:
            raise pkg_inspect.InspectError(
                "ARCH_MISMATCH",
                f"{name} has dylink.0 arch {got}, expected {target}",
            )
        out.append((name, data))
    if not out:
        raise pkg_inspect.InspectError("OCT_DIR_EMPTY", f"no .oct files in {oct_dir}")
    return out


def _render_pkg_add(aliases: dict[str, list[str]]) -> bytes:
    lines: list[str] = []
    for base, names in sorted(aliases.items()):
        oct_fn = base if base.endswith(".oct") else f"{base}.oct"
        for fn_name in names:
            lines.append(
                f'autoload ("{fn_name}", fullfile (fileparts (mfilename ("fullpath")), "{oct_fn}"));',
            )
    return ("\n".join(lines) + "\n").encode("utf-8") if lines else b""


def _write_deterministic_tgz(out_path: str, files: list[tuple[str, bytes, int]]) -> str:
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    raw_buf = io.BytesIO()
    with tarfile.open(fileobj=raw_buf, mode="w", format=tarfile.PAX_FORMAT) as tf:
        for arcname, data, mode in sorted(files, key=lambda x: x[0]):
            _add_det_file(tf, arcname, data, mode)
    gz_buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=gz_buf, mtime=0) as gz:
        gz.write(raw_buf.getvalue())
    blob = gz_buf.getvalue()
    with open(out_path, "wb") as fh:
        fh.write(blob)
    return hashlib.sha256(blob).hexdigest()


def _collect_pack_files(
    src_tar: str,
    target: str,
    oct_dir: str | None,
    api_version: str,
    aliases: dict[str, list[str]],
) -> tuple[list[tuple[str, bytes, int]], int]:
    raw = open(src_tar, "rb").read()
    entries = pkg_inspect.iter_tar_entries(pkg_inspect._gunzip_if_needed(raw))
    top, stripped = pkg_inspect._strip_top(entries)
    strip_src = target in ("wasm32", "wasm64")
    files = [
        (f"{top}/{rel}", data, 0o644)
        for rel, data in stripped
        if not (strip_src and (rel == "src" or rel.startswith("src/")))
    ]
    if not oct_dir:
        return files, 0
    oct_items = _load_oct_dir(oct_dir, target)
    arch_dir = f"{pkg_inspect.TRIPLE[target]}-{api_version}"
    for fn, data in oct_items:
        files.append((f"{top}/inst/{arch_dir}/{fn}", data, 0o755))
    pkg_add = _render_pkg_add(aliases)
    if pkg_add:
        files.append((f"{top}/inst/{arch_dir}/PKG_ADD", pkg_add, 0o644))
    return files, len(oct_items)


def pack_for_target(
    src_tar: str,
    target: str,
    out_tar: str,
    *,
    oct_dir: str | None = None,
    api_version: str = pkg_inspect.DEFAULT_API,
    aliases: dict[str, list[str]] | None = None,
    expected_sha256: str = "",
    allow_non_c: bool = False,
) -> dict[str, object]:
    """Pack a verified deterministic tarball for `target` and self-verify the output."""
    if target not in pkg_inspect.TARGETS:
        raise pkg_inspect.InspectError("TARGET_UNKNOWN", f"unknown target {target!r}")
    src_report = pkg_inspect.inspect_tarball(src_tar, expected_sha256=expected_sha256)
    if oct_dir and target not in ("wasm32", "wasm64"):
        raise pkg_inspect.InspectError(
            "OCT_TARGET_INVALID",
            f"target {target!r} does not accept prebuilt wasm oct_dir",
        )
    files, oct_count = _collect_pack_files(src_tar, target, oct_dir, api_version, aliases or {})
    out_sha = _write_deterministic_tgz(out_tar, files)
    out_report = pkg_inspect.inspect_tarball(out_tar, expected_sha256=out_sha)
    verdict = pkg_inspect.evaluate_target(
        out_report, target, api_version=api_version, allow_non_c=allow_non_c,
    )
    if not verdict["ok"]:
        os.remove(out_tar)
        raise pkg_inspect.InspectError(
            "OUTPUT_INVALID",
            f"packed output failed {target} check: {'; '.join(verdict['reasons'])}",  # type: ignore[arg-type]
        )
    return {
        "target": target,
        "source_sha256": src_report["sha256"],
        "output": out_tar,
        "output_sha256": out_sha,
        "oct_count": oct_count,
        "file_count": len(files),
        "verdict": verdict,
    }


def _parse_aliases(raw: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for item in raw:
        if ":" not in item:
            raise pkg_inspect.InspectError("BAD_ALIAS", f"expected base:fn1,fn2, got {item!r}")
        base, fns = item.split(":", 1)
        out[base.strip()] = [x.strip() for x in fns.split(",") if x.strip()]
    return out


def _selftest() -> int:
    checks: list[tuple[str, bool]] = []
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "demo-1.0.0.tar.gz")
        pkg_inspect._write_tar(src, [
            ("demo-1.0.0/DESCRIPTION", b"Name: demo\nVersion: 1.0.0\n", "file"),
            ("demo-1.0.0/COPYING", b"GPL\n", "file"),
            ("demo-1.0.0/inst/f.m", b"function y = f(x); y = x; end\n", "file"),
            ("demo-1.0.0/src/foo.cc", b"int x;\n", "file"),
        ])
        oct32 = os.path.join(td, "oct32")
        os.makedirs(oct32)
        open(os.path.join(oct32, "foo.oct"), "wb").write(pkg_inspect.make_fake_side_module(wasm64=False))

        out_a = os.path.join(td, "a.tar.gz")
        out_b = os.path.join(td, "b.tar.gz")
        ra = pack_for_target(src, "wasm32", out_a, oct_dir=oct32, aliases={"foo": ["foo_a"]})
        rb = pack_for_target(src, "wasm32", out_b, oct_dir=oct32, aliases={"foo": ["foo_a"]})
        checks.append(("deterministic_sha256", ra["output_sha256"] == rb["output_sha256"]))
        checks.append(("wasm32_strips_src", not pkg_inspect.inspect_tarball(out_a)["has_src"]))

        out_c = os.path.join(td, "cabi.tar.gz")
        pack_for_target(src, "cabi", out_c)
        checks.append(("cabi_keeps_src", bool(pkg_inspect.inspect_tarball(out_c)["has_src"])))

        checks.append(("wasi32_rejects_src", pkg_inspect._must_fail(
            "OUTPUT_INVALID",
            lambda: pack_for_target(src, "wasi32", os.path.join(td, "w.tar.gz")),
        )))
        checks.append(("wasm64_rejects_wasm32_oct", pkg_inspect._must_fail(
            "ARCH_MISMATCH",
            lambda: pack_for_target(src, "wasm64", os.path.join(td, "bad64.tar.gz"), oct_dir=oct32),
        )))
        checks.append(("wasi32_rejects_oct_dir", pkg_inspect._must_fail(
            "OCT_TARGET_INVALID",
            lambda: pack_for_target(src, "wasi32", os.path.join(td, "badw.tar.gz"), oct_dir=oct32),
        )))

    bad = sum(1 for _, ok in checks if not ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'fail'} | {name}")
    print(f"=== pkg_pack selftest: {len(checks) - bad} PASS / {bad} fail ===")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in args:
        return _selftest()
    ap = argparse.ArgumentParser(description="Pack a deterministic Octave package for one line.")
    ap.add_argument("--src-tar", required=True)
    ap.add_argument("--target", required=True, choices=pkg_inspect.TARGETS)
    ap.add_argument("--out", required=True)
    ap.add_argument("--oct-dir", default=None)
    ap.add_argument("--api", default=pkg_inspect.DEFAULT_API)
    ap.add_argument("--alias", action="append", default=[])
    ap.add_argument("--expected-sha256", default="")
    ap.add_argument("--allow-non-c", action="store_true")
    ap.add_argument("--json", action="store_true")
    ns = ap.parse_args(args)
    try:
        res = pack_for_target(
            ns.src_tar, ns.target, ns.out, oct_dir=ns.oct_dir, api_version=ns.api,
            aliases=_parse_aliases(ns.alias), expected_sha256=ns.expected_sha256,
            allow_non_c=ns.allow_non_c,
        )
    except pkg_inspect.InspectError as exc:
        print(f"FAIL | {exc}", file=sys.stderr)
        return 1
    if ns.json:
        print(json.dumps(res, indent=2, sort_keys=True))
    else:
        print(f"PACKED | {res['target']} | {res['output']} | sha256={res['output_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
