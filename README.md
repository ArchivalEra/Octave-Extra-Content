# Octave-Extra-Content

> Framework-only, reproducible feeding toolchain for [Octave-Full-Wasm](https://github.com/ArchivalEra/Octave-Full-WASM-and-WASI)'s five lines (`wasm32`, `wasm64`, `wasi32`, `cabi`, `nshm`).
> **No real Octave Forge packages, shadow catalogs, or unrelated engines are included.**

## Pipeline

```mermaid
flowchart TD
  A["upstream Forge .tar.gz + sha256 pin"] --> B["tools/pkg_inspect.py — tar(ustar/L/x) + dylink.0 + DESCRIPTION"]
  B --> C["tools/build_oct.py (wasm32/wasm64 em++) / passthrough (pure .m, cabi, nshm)"]
  C --> D["tools/pkg_pack.py — deterministic .tar.gz + PKG_ADD autoload()"]
  D --> E["tools/feed_pipeline.py — clean verify + feed_report.json + SHA256SUMS"]
  E --> F["reflect-local/check_*.py + l2.1 license gate"]
```

## Five-Line Contract

| Line | Pure `.m` | C++ / `src/` | Hard checks |
|---|---|---|---|
| `wasm32` | Verified passthrough | Prebuilt `.oct` (`<triple>-api-v61/`) | Zero `src/`, zero `.mex`, zero symlinks, `dylink.0` == `wasm32`, flags non-C `SystemRequirements` |
| `wasm64` | Verified passthrough | Prebuilt `.oct` (`<triple>-api-v61/`) | Same as `wasm32`, with `dylink.0` `TARGET_FEATURES=6` containing `wasm64` |
| `wasi32` | Verified passthrough | Rejected loudly | Zero `src/`, zero `.oct`, zero `.mex`, zero symlinks, flags non-C `SystemRequirements` |
| `cabi` | Verified passthrough | Source tarball passthrough | Zero symlinks, rejects wasm `.oct` |
| `nshm` | Verified passthrough | Source tarball passthrough | Same as `cabi` |

## Run the Synthetic Demo & Blast Test

Requires Python 3.11+ standard library only (`em++` is only needed when actually compiling real `.oct` side modules via `tools/build_oct.py`).

```bash
python3 examples/minimal_pkg/run_pipeline.py
python3 examples/minimal_pkg/demo_rot.py
python3 tools/check-license-l2.py --base .
```

## Layout

| Path | Role |
|---|---|
| `tools/` | `pkg_inspect.py`, `pkg_pack.py`, `build_oct.py`, `feed_pipeline.py`, and Static-Contract `check-license-l2.py` (+ `tools/data/`, `tools/ort/`). |
| `reflect-local/` | `check_feed_contract.py`, `check_license.py`, and `hook.py`. |
| `examples/minimal_pkg/` | Synthetic end-to-end demo (`run_pipeline.py`) and blast test (`demo_rot.py`). |
| `licenses.json`, `LICENSE`, `LICENSES/` | Static-Contract `l2.1` offline license contract. |
| `zreflect/`, `knobs.json` | Einfacht sealed verification core and gate configuration. |

## Licensing

- **Toolchain code** (`tools/`, `reflect-local/`, `examples/`): **AGPL-3.0-or-later** ([LICENSE](LICENSE)).
- **Docs & schemas**: **CC-BY-4.0** ([LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt)).
- **License contract (`l2.1`, L1–L8)**: [licenses.json](licenses.json).
