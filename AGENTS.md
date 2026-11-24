# AGENTS.md

Hard operational boundaries and routing for `Octave-Extra-Content` (`Octave` package-market content layer).

## Truth Sources & Routing

- **Principles & machine criteria**: [`PRINCIPLES.md`](PRINCIPLES.md) (rendered from `zreflect/doc.py` + `reflect-local/principles.json`; replayed every commit by `check_facts_replay.py`).
- **Live state & counts**: [`STATE.md`](STATE.md) and [`FACTS.json`](FACTS.json) (cite as `[[key]]`; never hand-copy numbers).
- **Knobs, anchors & local extensions**: [`knobs.json`](knobs.json), [`ANCHORS.json`](ANCHORS.json), [`invariants.json`](invariants.json), and `reflect-local/` (`hook.py`, `measure_extra_content.py`, `check_producer_tools.py`, `principles.json`).
- **Open questions & retractions**: unresolved items in `questions/*.md` (with `**Status:**` and runnable `**Settling:**`); overturned claims in [`retractions.json`](retractions.json).
- **Narrative history**: all historical rulings, incident logs, and retired process docs live in [`HISTORY.md`](HISTORY.md) (off every scan surface).
- **Session continuation**: no handoff files; compute live state via `python3 zreflect/next.py` (or `printf '%s' '{"cwd":"'"$PWD"'"}' | .kimi-code/hooks/einfacht-next.sh`).

## Repo-Specific Red Lines

- **Role = production adapter & release origin**: maintain package dossiers (`packages/`), supply recipes (`recipes/`), port specification copy (`port/`), and content-contract semantics (`form`, `content`, `consumer`, `role`, `versions[]`, license ledger). Never touch the engine contract (`Octave-Full-Wasm`), never define distribution-contract semantics (`Static-Contract`), and never run runtime endpoints (the only same-origin endpoint is the host site).
- **Two protocols are completely disjoint**:
  - **Distribution protocol** (`Static-Contract`: `manifest.json`, chunks, `catalogue.json` `base`): how bytes are published and fetched.
  - **Market protocol** (`content-list`: `name`/`version`/`deps`/`content`/`consumer`/`role`/`form`): what the market offers, what works, and for whom.
  - No market-table field may derive from distribution-side unique ids (`tag`/`base`/`manifest_sha256`); distribution contracts never reference `name`/`version`/`deps`/`consumer`.
  - `product` in a release manifest is a delivery coordinate, never a lane/product identity source; `arch` on `kind:"engine"` entries (`w64`/`omc` lane keys) and distribution `arch` (`wasm64`) are homonyms with distinct meanings.
- **Port origin & delivery boundary**: schema and validator origin live in host repo `build/extra-content/`; `port/` here is a synced copy (host wins). Ownership (semantics) belongs here; delivery (site tables) belongs to the host.
- **Never modify the host repo** (`Octave-Full-Wasm`).
- **No bytes in git**: store metadata and recipes (`URL + sha256`) only; binary payloads live in GitHub Release assets, never in git history. Never fabricate `0` when upstream bytes are absent on disk; never record repo `HEAD` tip in `FACTS.json`.
- **Whitelist `.gitignore`**: every new tracked file or directory requires a matching `!path` line; `!pattern` lines cannot have trailing comments.

## Cross-Repo Communication & Upstream Feedback

- **T3 Code threads**: repo-local `mail/` is retired; cross-repo coordination with cluster repos (`Octave-Full-Wasm`, `Octave-UI`, `OpenModelica-Full-Wasm`, `Static-Contract`, `LLVM-wasm`, `Shirone-personalized`) happens directly via T3 Code threads.
- **Einfacht defects**: upstream Einfacht is outside the cluster; file defect reports as GitHub issues prefixed with the reporting repo and measured reproduction.

## Tool & Contract Behaviors

- **CLIs that mutate live state require explicit flags**: scripts rewriting published releases must exit non-zero with usage when guard flags are absent.
- **`tools/` is shared**: downstream CI clones `main` to run validators; verify changes against real published artifacts (not just fixtures) and preserve the two-step generator/license-upgrade split.
- **Catalogue dead-link window**: consumers must fall back to the next catalogue entry on manifest fetch failure rather than assuming the first entry is live.
- **`license.url` must point to substantive terms**: verify license keywords in the target body; if an upstream package lacks a central license file, document that fact rather than linking a placeholder.
- **Exact matching & `form:"tree"` fallback**: never normalize or rewrite matching keys (`entry.name`); `form:"tree"` tries exact `entry.name` + `sha256` match first and falls back to static site paths with explicit logging.
- **Payload comparison & selftests**: sort before comparing payload sets (entry order is not content, codec-shape differences are reported separately); selftests must include normal-pass, violation-fail, and empty-input-fail cases.

## Push & Read Path

- **Split remote**: `fetch` = `https://github.com/ArchivalEra/Octave-Extra-Content.git` (read-only PAT, silent); `push` = `ssh://git@github-ArchivalEra/ArchivalEra/Octave-Extra-Content.git` (FIDO2 SK key + phone MFA).
- Never point fetch URLs at `ssh://` and never run `gh repo sync` (HTTP 403 under read-only PAT); reconcile via `gh api` or HTTPS `git fetch`.
- Before pushing: ensure all gates pass, run `code-review` on your changes, and include the change summary plus review verdict in both the commit message and final session output.

## Verification Commands

```bash
python3 zreflect/registry.py --verify-seal          # core seal check (zreflect/ + ruff.toml)
python3 zreflect/facts.py --check                   # machine blocks vs FACTS.json
python3 zreflect/registry.py --run commit           # commit-phase gates (includes replay)
python3 zreflect/registry.py --run start-of-work    # start-of-work gates (history, comments, hook)
python3 zreflect/harness.py                         # full gate & plugin selftest harness
python3 -m ruff check zreflect reflect-local        # static lint
sh .kimi-code/hooks/selftest.sh                     # session-hook shell selftest
```

- CI (`.github/workflows/quality-assessment.yml`) runs the exact same full verification suite (`registry.py --run commit --all`, `registry.py --run start-of-work --all`, `harness.py`, `ruff`, `mypy`, `selftest.sh`, `tools/*.py --selftest`, `shellcheck`) with zero skipped gates; verify locally with `act pull_request -W .github/workflows/quality-assessment.yml -P ubuntu-latest=catthehacker/ubuntu:act-latest --container-architecture linux/amd64 --action-offline-mode --use-gitignore=false` (`--use-gitignore=false` is required because this repo's whitelist `.gitignore` otherwise omits `.git/` when `act` copies the checkout) before pushing.
- `shellcheck` runs against `.kimi-code/hooks/*.sh` under `.github/shellcheck-allowlist.md`.
