#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ArchivalEra
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Unified tar, dylink.0, DESCRIPTION, and 5-line contract inspector for Octave packages.

Handles ustar prefixes, GNU LongName ('L'), and POSIX PAX extended headers ('x'),
verifies tar checksums, rejects path traversal / absolute paths / symlinks / hardlinks,
and enforces the asymmetric contracts of Octave-Full-Wasm's five lines:
wasm32, wasm64, wasi32, cabi, and nshm.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import re
import sys
import tarfile
import tempfile

TARGETS = ("wasm32", "wasm64", "wasi32", "cabi", "nshm")
TRIPLE = {
    "wasm32": "wasm32-unknown-emscripten",
    "wasm64": "wasm64-unknown-emscripten",
}
DEFAULT_API = "api-v61"
TARGET_FEATURES = 6
NON_C_TOKENS = frozenset({
    "python", "python3", "sympy", "mpmath", "java",
    "node", "nodejs", "chromium", "puppeteer", "php", "frida",
})
_OCT_DIR_RE = re.compile(r"(?:^|/)(wasm32|wasm64)-unknown-emscripten-api-v(\d+)/")
_DEP_SPLIT_RE = re.compile(r",")
_DEP_NAME_RE = re.compile(r"^\s*([A-Za-z0-9_.-]+)")
_PAX_MAX = 65536
_TAR_BLOCK = 512


class InspectError(ValueError):
    """Structured inspection failure carrying a stable machine-readable code."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


def read_uleb(buf: bytes, pos: int) -> tuple[int, int]:
    """Decode an unsigned LEB128 integer from `buf` starting at `pos`."""
    val = 0
    shift = 0
    while pos < len(buf):
        b = buf[pos]
        pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, pos
        shift += 7
    raise InspectError("DYLINK_TRUNCATED", "truncated LEB128 in wasm module")


def _dylink_has_wasm64(buf: bytes, start: int, end: int) -> bool:
    pos = start
    while pos < end:
        sub = buf[pos]
        sub_size, pos = read_uleb(buf, pos + 1)
        pay_end = pos + sub_size
        if pay_end > end:
            raise InspectError("DYLINK_TRUNCATED", "truncated dylink.0 subsection")
        if sub == TARGET_FEATURES and _features_have_wasm64(buf, pos, pay_end):
            return True
        pos = pay_end
    return False


def _features_have_wasm64(buf: bytes, start: int, end: int) -> bool:
    k = start
    while k < end:
        flen, k = read_uleb(buf, k)
        if k + flen > end:
            raise InspectError("DYLINK_TRUNCATED", "truncated target_features entry")
        if buf[k:k + flen].decode("utf-8", "replace") == "wasm64":
            return True
        k += flen
    return False


def arch_of_bytes(buf: bytes) -> str:
    """Return 'wasm32', 'wasm64', or 'unknown' by inspecting dylink.0 TARGET_FEATURES."""
    if len(buf) < 8 or buf[:4] != b"\x00asm":
        return "unknown"
    pos = 8
    while pos < len(buf):
        sid = buf[pos]
        size, pos = read_uleb(buf, pos + 1)
        end = pos + size
        if end > len(buf):
            raise InspectError("DYLINK_TRUNCATED", "truncated wasm section")
        if sid == 0:
            nlen, q = read_uleb(buf, pos)
            if q + nlen > end:
                raise InspectError("DYLINK_TRUNCATED", "truncated custom section name")
            name = buf[q:q + nlen].decode("utf-8", "replace")
            if name == "dylink.0":
                return "wasm64" if _dylink_has_wasm64(buf, q + nlen, end) else "wasm32"
        pos = end
    return "unknown"


def _verify_tar_checksum(hdr: bytes) -> None:
    raw = hdr[148:156].rstrip(b"\x00 ").strip()
    if not raw:
        raise InspectError("TAR_CORRUPT", "empty tar header checksum")
    try:
        want = int(raw, 8)
    except ValueError as exc:
        raise InspectError("TAR_CORRUPT", f"invalid tar octal checksum: {raw!r}") from exc
    got = sum(hdr[:148]) + 8 * 32 + sum(hdr[156:512])
    if got != want:
        raise InspectError("TAR_CORRUPT", f"checksum mismatch (got {got}, want {want})")


def _parse_tar_size(raw: bytes) -> int:
    text = raw.rstrip(b"\x00 ").strip()
    if not text:
        return 0
    try:
        size = int(text, 8)
    except ValueError as exc:
        raise InspectError("TAR_CORRUPT", f"invalid tar entry size: {text!r}") from exc
    if size < 0:
        raise InspectError("TAR_CORRUPT", "negative tar entry size")
    return size


def _parse_pax(payload: bytes) -> dict[str, str]:
    out: dict[str, str] = {}
    pos = 0
    while pos < len(payload):
        sp = payload.find(b" ", pos)
        if sp < 0:
            raise InspectError("TAR_CORRUPT", "malformed PAX header record")
        try:
            rlen = int(payload[pos:sp])
        except ValueError as exc:
            raise InspectError("TAR_CORRUPT", "invalid PAX record length") from exc
        if rlen <= 0 or pos + rlen > len(payload):
            raise InspectError("TAR_CORRUPT", "PAX record length out of bounds")
        rec = payload[sp + 1:pos + rlen].rstrip(b"\n").decode("utf-8", "replace")
        if "=" in rec:
            k, v = rec.split("=", 1)
            out[k] = v
        pos += rlen
    return out


def sanitize_tar_path(raw: str) -> str:
    """Validate and normalize a relative POSIX tar member path; reject traversal."""
    if not raw:
        raise InspectError("TAR_BAD_PATH", "empty tar entry path")
    if "\x00" in raw or "\\" in raw:
        raise InspectError("TAR_BAD_PATH", f"illegal character in path: {raw!r}")
    if raw.startswith("/"):
        raise InspectError("TAR_BAD_PATH", f"absolute path rejected: {raw!r}")
    parts: list[str] = []
    for seg in raw.split("/"):
        if seg in ("", "."):
            continue
        if seg == "..":
            raise InspectError("TAR_BAD_PATH", f"path traversal rejected: {raw!r}")
        parts.append(seg)
    return "/".join(parts)


def _decode_tar_name(hdr: bytes, long_name: str, pax: dict[str, str]) -> str:
    if "path" in pax:
        return pax["path"]
    if long_name:
        return long_name
    name = hdr[:100].split(b"\x00", 1)[0].decode("utf-8", "replace")
    if hdr[257:262] == b"ustar":
        prefix = hdr[345:500].split(b"\x00", 1)[0].decode("utf-8", "replace")
        if prefix:
            return f"{prefix}/{name}"
    return name


def _gunzip_if_needed(raw: bytes) -> bytes:
    if len(raw) >= 2 and raw[:2] == b"\x1f\x8b":
        try:
            return gzip.decompress(raw)
        except OSError as exc:
            raise InspectError("GZIP_CORRUPT", f"failed to decompress gzip: {exc}") from exc
    return raw


def _read_header_payload(tar_bytes: bytes, pos: int, size: int) -> tuple[bytes, int]:
    end = pos + size
    if end > len(tar_bytes):
        raise InspectError("TAR_CORRUPT", "unexpected EOF inside tar entry")
    padded = pos + ((size + _TAR_BLOCK - 1) // _TAR_BLOCK) * _TAR_BLOCK
    if padded > len(tar_bytes):
        raise InspectError("TAR_CORRUPT", "unexpected EOF in tar padding")
    return tar_bytes[pos:end], padded


def _handle_meta_entry(
    tf: str,
    payload: bytes,
    long_name: str,
    pax: dict[str, str],
) -> tuple[bool, str, dict[str, str]]:
    if tf == "L":
        if len(payload) > _PAX_MAX:
            raise InspectError("TAR_CORRUPT", "GNU longname exceeds limit")
        return True, payload.rstrip(b"\x00").decode("utf-8", "replace"), pax
    if tf == "x":
        if len(payload) > _PAX_MAX:
            raise InspectError("TAR_CORRUPT", "PAX header exceeds limit")
        merged = dict(pax)
        merged.update(_parse_pax(payload))
        return True, long_name, merged
    if tf == "g":
        return True, long_name, pax
    return False, long_name, pax


def iter_tar_entries(tar_bytes: bytes) -> list[tuple[str, bytes]]:
    """Parse raw tar bytes strictly, returning ``[(normalized_rel_path, data), ...]``."""
    entries: list[tuple[str, bytes]] = []
    pos = 0
    long_name = ""
    pax: dict[str, str] = {}
    while pos + _TAR_BLOCK <= len(tar_bytes):
        hdr = tar_bytes[pos:pos + _TAR_BLOCK]
        if hdr == b"\x00" * _TAR_BLOCK:
            break
        _verify_tar_checksum(hdr)
        size = int(pax["size"]) if "size" in pax else _parse_tar_size(hdr[124:136])
        tf = chr(hdr[156])
        payload, next_pos = _read_header_payload(tar_bytes, pos + _TAR_BLOCK, size)
        is_meta, long_name, pax = _handle_meta_entry(tf, payload, long_name, pax)
        if is_meta:
            pos = next_pos
            continue
        raw_name = _decode_tar_name(hdr, long_name, pax)
        long_name, pax = "", {}
        rel = sanitize_tar_path(raw_name)
        _validate_entry_type(tf, rel, size)
        if tf in ("0", "\x00", "7") and rel:
            entries.append((rel, payload))
        pos = next_pos
    if not entries:
        raise InspectError("TAR_EMPTY", "tar archive contains no regular files")
    return entries


def _validate_entry_type(tf: str, rel: str, size: int) -> None:
    if tf in ("1", "2"):
        kind = "hardlink" if tf == "1" else "symlink"
        raise InspectError("TAR_LINK_FORBIDDEN", f"{kind} rejected: {rel!r}")
    if tf == "5":
        if size != 0:
            raise InspectError("TAR_CORRUPT", f"directory entry has non-zero size: {rel!r}")
        return
    if tf not in ("0", "\x00", "7"):
        raise InspectError("TAR_UNSUPPORTED_TYPE", f"unsupported tar type {tf!r}: {rel!r}")


def parse_description(text: str) -> dict[str, str]:
    """Parse RFC-822-style GNU Octave package DESCRIPTION fields."""
    fields: dict[str, str] = {}
    cur_key: str | None = None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            cur_key = None
            continue
        if line[0] in (" ", "\t") and cur_key:
            fields[cur_key] = f"{fields[cur_key]} {line.strip()}".strip()
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            cur_key = k.strip().lower()
            fields[cur_key] = v.strip()
    return fields


def _extract_dep_list(raw: str, *, drop_octave: bool) -> list[str]:
    out: list[str] = []
    for chunk in _DEP_SPLIT_RE.split(raw):
        m = _DEP_NAME_RE.match(chunk)
        if not m:
            continue
        name = m.group(1)
        if drop_octave and name.lower() == "octave":
            continue
        out.append(chunk.strip())
    return out


def _detect_non_c_reqs(sys_reqs: list[str]) -> list[str]:
    found: set[str] = set()
    for item in sys_reqs:
        for tok in re.findall(r"[A-Za-z0-9_.-]+", item.lower()):
            if tok in NON_C_TOKENS:
                found.add(tok)
    return sorted(found)


def _strip_top(entries: list[tuple[str, bytes]]) -> tuple[str, list[tuple[str, bytes]]]:
    tops = {rel.split("/", 1)[0] for rel, _ in entries}
    if len(tops) != 1:
        raise InspectError("PKG_LAYOUT", f"expected single top-level directory, got {sorted(tops)}")
    top = next(iter(tops))
    stripped: list[tuple[str, bytes]] = []
    for rel, data in entries:
        if "/" not in rel:
            raise InspectError("PKG_LAYOUT", f"stray root-level file outside {top}/: {rel}")
        stripped.append((rel.split("/", 1)[1], data))
    return top, stripped


def _classify_files(
    stripped: list[tuple[str, bytes]],
) -> tuple[dict[str, str], list[str], list[str], list[dict[str, str]]]:
    meta_texts: dict[str, str] = {}
    src_files: list[str] = []
    mex_files: list[str] = []
    oct_entries: list[dict[str, str]] = []
    for rel, data in stripped:
        if rel in ("DESCRIPTION", "COPYING"):
            meta_texts[rel] = data.decode("utf-8", "replace")
        if rel == "src" or rel.startswith("src/"):
            src_files.append(rel)
        low = rel.lower()
        if low.endswith(".mex"):
            mex_files.append(rel)
        if low.endswith(".oct"):
            m = _OCT_DIR_RE.search(rel)
            oct_entries.append({
                "path": rel,
                "dir_arch": m.group(1) if m else "",
                "dir_api": f"api-v{m.group(2)}" if m else "",
                "dylink_arch": arch_of_bytes(data),
            })
    return meta_texts, src_files, mex_files, oct_entries


def inspect_tarball(path: str, *, expected_sha256: str = "") -> dict[str, object]:
    """Read and inspect a package tarball without executing any code inside it."""
    if not os.path.isfile(path):
        raise InspectError("INPUT_MISSING", f"tarball not found: {path}")
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    if expected_sha256 and digest != expected_sha256.lower():
        raise InspectError("SHA256_MISMATCH", f"got {digest}, expected {expected_sha256.lower()}")
    entries = iter_tar_entries(_gunzip_if_needed(raw))
    top, stripped = _strip_top(entries)
    meta_texts, src_files, mex_files, oct_entries = _classify_files(stripped)
    for req in ("DESCRIPTION", "COPYING"):
        if req not in meta_texts:
            raise InspectError("PKG_META_MISSING", f"missing required {req}")
    desc = parse_description(meta_texts["DESCRIPTION"])
    sys_reqs = _extract_dep_list(desc.get("systemrequirements", ""), drop_octave=False)
    pkg_deps = _extract_dep_list(desc.get("depends", ""), drop_octave=True)
    return {
        "name": desc.get("name", ""),
        "version": desc.get("version", ""),
        "license": desc.get("license", ""),
        "top": top,
        "sha256": digest,
        "bytes": len(raw),
        "file_count": len(stripped),
        "has_src": bool(src_files),
        "src_count": len(src_files),
        "mex_files": mex_files,
        "oct_files": oct_entries,
        "depends": pkg_deps,
        "system_requirements": sys_reqs,
        "non_c_requirements": _detect_non_c_reqs(sys_reqs),
    }


def _check_wasm_target(
    report: dict[str, object],
    target: str,
    api_version: str,
) -> list[str]:
    reasons: list[str] = []
    if report["has_src"]:
        reasons.append("SRC_FORBIDDEN: wasm targets require prebuilt tarballs with zero src/")
    if report["mex_files"]:
        reasons.append("MEX_FORBIDDEN: .mex modules are not supported in browser wasm targets")
    for oct_info in report["oct_files"]:  # type: ignore[attr-defined]
        if oct_info["dir_arch"] != target or oct_info["dir_api"] != api_version:
            reasons.append(
                f"OCT_DIR_MISMATCH: {oct_info['path']} does not match "
                f"{TRIPLE[target]}-{api_version}/",
            )
        if oct_info["dylink_arch"] != target:
            reasons.append(
                f"ARCH_MISMATCH: {oct_info['path']} has dylink.0 arch "
                f"{oct_info['dylink_arch']}, expected {target}",
            )
    if report["non_c_requirements"]:
        reqs = ",".join(report["non_c_requirements"])  # type: ignore[arg-type]
        reasons.append(f"NON_C_REQUIREMENT: requires external runtime ({reqs})")
    return reasons


def _check_wasi32_target(report: dict[str, object]) -> list[str]:
    reasons: list[str] = []
    if report["has_src"]:
        reasons.append("WASI32_SRC_FORBIDDEN: static wasi32 cannot compile src/")
    if report["oct_files"]:
        reasons.append("WASI32_OCT_FORBIDDEN: static wasi32 has no dlopen for .oct")
    if report["mex_files"]:
        reasons.append("WASI32_MEX_FORBIDDEN: static wasi32 has no dlopen for .mex")
    if report["non_c_requirements"]:
        reqs = ",".join(report["non_c_requirements"])  # type: ignore[arg-type]
        reasons.append(f"NON_C_REQUIREMENT: requires external runtime ({reqs})")
    return reasons


def _check_native_target(report: dict[str, object]) -> list[str]:
    return [
        f"WASM_OCT_IN_NATIVE: {oct_info['path']} is a wasm side module"
        for oct_info in report["oct_files"]  # type: ignore[attr-defined]
        if oct_info["dylink_arch"] in ("wasm32", "wasm64")
    ]


def evaluate_target(
    report: dict[str, object],
    target: str,
    *,
    api_version: str = DEFAULT_API,
    allow_non_c: bool = False,
) -> dict[str, object]:
    """Evaluate an inspection report against one of the five Octave-Full-Wasm lines."""
    if target not in TARGETS:
        raise InspectError("TARGET_UNKNOWN", f"unknown target {target!r} (expected {TARGETS})")
    if target in ("wasm32", "wasm64"):
        reasons = _check_wasm_target(report, target, api_version)
    elif target == "wasi32":
        reasons = _check_wasi32_target(report)
    else:
        reasons = _check_native_target(report)
    if allow_non_c:
        reasons = [r for r in reasons if not r.startswith("NON_C_REQUIREMENT:")]
    return {"target": target, "ok": not reasons, "reasons": reasons}


def make_fake_side_module(*, wasm64: bool = False) -> bytes:
    """Create a minimal valid wasm side module with dylink.0 for selftests."""
    def uleb(n: int) -> bytes:
        out = bytearray()
        while True:
            b = n & 0x7F
            n >>= 7
            out.append(b | 0x80 if n else b)
            if not n:
                return bytes(out)

    dylink = bytearray()
    dylink += uleb(len(b"dylink.0")) + b"dylink.0"
    if wasm64:
        feat = b"wasm64"
        sub = uleb(len(feat)) + feat
        dylink += bytes([TARGET_FEATURES]) + uleb(len(sub)) + sub
    return b"\x00asm\x01\x00\x00\x00" + bytes([0]) + uleb(len(dylink)) + bytes(dylink)


def _write_tar(path: str, entries: list[tuple[str, bytes, str]], *, use_pax: bool = False) -> None:
    fmt = tarfile.PAX_FORMAT if use_pax else tarfile.USTAR_FORMAT
    with tarfile.open(path, "w:gz", format=fmt) as tf:
        for name, data, kind in entries:
            info = tarfile.TarInfo(name=name)
            if kind == "symlink":
                info.type = tarfile.SYMTYPE
                info.linkname = "target"
                tf.addfile(info)
            else:
                info.size = len(data)
                info.mode = 0o644
                tf.addfile(info, io.BytesIO(data))


def _must_fail(code: str, fn) -> bool:
    try:
        fn()
    except InspectError as exc:
        return exc.code == code
    return False


def _selftest() -> int:
    checks: list[tuple[str, bool]] = []
    with tempfile.TemporaryDirectory() as td:
        pure = os.path.join(td, "pure-1.0.0.tar.gz")
        desc = b"Name: pure\nVersion: 1.0.0\nLicense: GPL-3.0-or-later\nDepends: octave (>= 8.0)\n"
        _write_tar(pure, [
            ("pure-1.0.0/DESCRIPTION", desc, "file"),
            ("pure-1.0.0/COPYING", b"GPL\n", "file"),
            ("pure-1.0.0/inst/f.m", b"function y = f(x); y = x; end\n", "file"),
        ])
        rep = inspect_tarball(pure)
        checks.append(("pure_m_passes_all_5_lines", all(evaluate_target(rep, t)["ok"] for t in TARGETS)))
        checks.append(("sha256_mismatch_rejected", _must_fail(
            "SHA256_MISMATCH", lambda: inspect_tarball(pure, expected_sha256="0" * 64),
        )))

        pax_bin = os.path.join(td, "paxbin-1.0.0.tar.gz")
        long_dir = "paxbin-1.0.0/inst/" + ("deepdir/" * 15) + "wasm64-unknown-emscripten-api-v61"
        _write_tar(pax_bin, [
            ("paxbin-1.0.0/DESCRIPTION", b"Name: paxbin\nVersion: 1.0.0\n", "file"),
            ("paxbin-1.0.0/COPYING", b"GPL\n", "file"),
            (f"{long_dir}/x.oct", make_fake_side_module(wasm64=True), "file"),
        ], use_pax=True)
        prep = inspect_tarball(pax_bin)
        checks.append(("pax_long_name_wasm64_accepted", evaluate_target(prep, "wasm64")["ok"]))
        checks.append(("pax_long_name_wasm32_rejected", not evaluate_target(prep, "wasm32")["ok"]))
        checks.append(("pax_long_name_wasi32_rejected", not evaluate_target(prep, "wasi32")["ok"]))
        checks.append(("pax_long_name_cabi_rejects_wasm_oct", not evaluate_target(prep, "cabi")["ok"]))

        sym = os.path.join(td, "sym-1.0.0.tar.gz")
        _write_tar(sym, [
            ("sym-1.0.0/DESCRIPTION", b"Name: sym\nVersion: 1.0.0\nSystemRequirements: python, sympy\n", "file"),
            ("sym-1.0.0/COPYING", b"GPL\n", "file"),
            ("sym-1.0.0/inst/a.m", b"1;\n", "file"),
        ])
        srep = inspect_tarball(sym)
        checks.append(("non_c_req_flagged", not evaluate_target(srep, "wasm32")["ok"]))
        checks.append(("non_c_req_cabi_passes", evaluate_target(srep, "cabi")["ok"]))

        lnk = os.path.join(td, "lnk.tar.gz")
        _write_tar(lnk, [
            ("lnk/DESCRIPTION", b"Name: lnk\nVersion: 1.0.0\n", "file"),
            ("lnk/COPYING", b"GPL\n", "file"),
            ("lnk/inst/bad", b"", "symlink"),
        ])
        checks.append(("symlink_rejected", _must_fail("TAR_LINK_FORBIDDEN", lambda: inspect_tarball(lnk))))

        trav = os.path.join(td, "trav.tar.gz")
        _write_tar(trav, [("../escape.m", b"1;\n", "file")])
        checks.append(("traversal_rejected", _must_fail("TAR_BAD_PATH", lambda: inspect_tarball(trav))))

        empty = os.path.join(td, "empty.tar.gz")
        _write_tar(empty, [])
        checks.append(("empty_tar_rejected", _must_fail("TAR_EMPTY", lambda: inspect_tarball(empty))))

    bad = sum(1 for _, ok in checks if not ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'fail'} | {name}")
    print(f"=== pkg_inspect selftest: {len(checks) - bad} PASS / {bad} fail ===")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in args:
        return _selftest()
    ap = argparse.ArgumentParser(description="Inspect an Octave package tarball for the 5 lines.")
    ap.add_argument("tarball", help="path to .tar or .tar.gz package")
    ap.add_argument("--target", choices=TARGETS, action="append", help="check target line(s)")
    ap.add_argument("--expected-sha256", default="", help="pin exact tarball sha256")
    ap.add_argument("--api", default=DEFAULT_API, help="Octave API dir version (default: api-v61)")
    ap.add_argument("--allow-non-c", action="store_true", help="do not fail on non-C SystemRequirements")
    ap.add_argument("--json", action="store_true", help="emit JSON report")
    ns = ap.parse_args(args)
    try:
        report = inspect_tarball(ns.tarball, expected_sha256=ns.expected_sha256)
        want = ns.target or list(TARGETS)
        verdicts = [evaluate_target(report, t, api_version=ns.api, allow_non_c=ns.allow_non_c) for t in want]
    except InspectError as exc:
        print(f"FAIL | {exc}", file=sys.stderr)
        return 1
    out = {"package": report, "verdicts": verdicts}
    if ns.json:
        print(json.dumps(out, indent=2, sort_keys=True))
    else:
        print(f"{report['name']}-{report['version']} sha256={report['sha256']}")
        for v in verdicts:
            tag = "PASS" if v["ok"] else "REJECT"
            detail = "; ".join(v["reasons"]) if v["reasons"] else "ok"
            print(f"  {tag:6s} | {v['target']:6s} | {detail}")
    return 0 if all(v["ok"] for v in verdicts) else 1


if __name__ == "__main__":
    raise SystemExit(main())
