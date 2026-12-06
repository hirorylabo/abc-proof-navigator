# ABC Proof Navigator — Handoff

## Current state

- Updated at: 2026-12-06 (JST)
- Phase: 1, Foundation
- Status: done, in review. The merge is the owner's decision.
- Repository / working directory: `hirorylabo/abc-proof-navigator` (private)
- Branch: `claude/project-thread-mp2sfa`, pull request to `main`. `main` holds only an empty
  root commit, so the pull request shows all of Phase 1.
- Commit(s): `196b4a63f451dde34b52fba7cfe29403485f9df6b501e839570af555e14cc65b` (Phase 1), on the
  empty root `a57223c4`; pull request #1 to `main`
- Object format: SHA-256. The repository was created that way on GitHub, so the local clone
  needs Git 2.29 or later, and SHA-1 repositories cannot be added as submodules.
- Upstream references: `hirorylabo/iut-proof-explorer` research branch at `879a7365` (read
  only); `lana-agents/iut` at `b4a9966`, as recorded there (its current head was not re-checked)
- Public/private status: private. Nothing was published, forked or pushed to any third-party
  repository.

## Goal and scope

- Goal of this execution: Phase 1 of the master plan, and nothing beyond it.
- Scope completed: inventory of existing assets; schemas for the eight record types; a
  validator with policy rules and a Markdown link check; 29 tests; the main documents; minimal
  seed records (eight track stubs, the abc conjecture, ten unverified source candidates).
- Explicitly out of scope: data entry beyond stubs, opening or verifying any source, the web
  portal, any Lean build, any work of Phase 2.

## Changes

- Implemented features / datasets: `schemas/*.schema.json` (draft 2020-12, shared definitions
  in `common.schema.json`); `scripts/validate.py` (layout, strict YAML, identity, schema,
  references, policy rules, links); `scripts/check.sh`; `tests/test_validate.py` with an invented
  fixture under `tests/fixtures/valid/`; records under `data/`.
- Files added: `README.md`, `README.ja.md`, `PROJECT_CONTEXT.md`, `AGENTS.md`, `ROADMAP.md`,
  `HANDOFF.md`, `RESEARCH_POLICY.md`, `INVENTORY.md`, `ABC_PROOF_NAVIGATOR_MASTER_PLAN.md`,
  `requirements.txt`, `.gitignore`, `schemas/`, `scripts/`, `tests/`, `data/`.
- Reused research assets and provenance:
  - The master plan, copied unchanged from the owner's upload (SHA-256 begins `3296c07ed1d89e8f`).
  - Facts about `iut-proof-explorer` at `879a7365` (`INVENTORY.md`); no file of it was copied.
  - The formal-conjectures statement of `ABC.abc`, read from the verbatim copy in
    `iut-proof-explorer` `Comparator/Challenge.lean`, which cites formal-conjectures `1646ca1`.
- Decisions and rationale:
  - Records at `data/<type>/<slug>.yaml`, one per file, instead of the plan's `routes/<route>/`:
    a record that concerns several tracks has a single home, and Phases 3 and 4 can run in
    parallel without editing the same files.
  - JSON Schema plus a strict YAML loader: YAML 1.2 booleans, dates kept as strings, duplicate
    keys rejected, because PyYAML's defaults turn `yes` into `true`, dates into objects, and keep
    the last of two duplicate keys.
  - Each status axis is a list of dated assertions, so concurrent values and history are kept.
    Claim records hold no formalization status; it is read from formalization and audit
    records, so that the two cannot disagree.
  - Commit ids in records accept 40 or 64 hex digits: this repository is SHA-256, while the
    external Lean repositories are SHA-1.
  - No GitHub Actions workflow: checks run with `scripts/check.sh` in cloud sessions, as the
    owner decided for the research repository.
  - No `LICENSE` yet and no deployment: owner's decisions (`INVENTORY.md`, section 6). No fork:
    on hold until publication is approved (the owner's decision, 2026-12-06).
  - Documents in English for international use, with a Japanese README.

## Verification

| Check | Command or method | Result | Evidence / log |
|---|---|---|---|
| Records and links | `python3 scripts/validate.py` | OK: 8 track, 1 claim, 10 source records, no errors | run in this session |
| Validator tests | `python3 -m unittest discover -s tests` | 29 tests, all passed | run in this session |
| Schemas against the 2020-12 meta-schema | `Draft202012Validator.check_schema`, inside `validate.py` | passed | same run |
| Master plan copy | `sha256sum` of the copy and of the upload | identical | this session |
| Clean checkout | `git clone --depth 1` of the pushed branch from GitHub, then `./scripts/check.sh` | exit 0 at `196b4a63` | this session |
| Environment | Linux cloud session, Python 3.13.18, jsonschema 4.26.0, PyYAML 6.0.1 | | |

Not run: any Lean build (there is no Lean code here); reachability of external links (the
sources are deliberately unverified); `scripts/check.sh` on macOS.

## Mathematical evidence

- Verified claims and exact versions: none. Phase 1 records no mathematical result.
- Author-reported but not independently verified claims: none recorded yet. The ten source
  records are unverified candidates; none was opened.
- Conditional results / open assumptions: none recorded.
- Known limitations / failed attempts: the track records are stubs taken from the master plan;
  the abc statement is the plan's formulation, with the formal-conjectures form listed beside it
  and not compared.
- Contribution to Wall, SS, Corollary 3.12 or abc: none.

## Remaining work and blockers

- Incomplete acceptance criteria: none for Phase 1.
- Access / budget / publication constraints: the cloud session could not create repositories
  (the GitHub API answered 403), so the owner created this repository. The LANA fork is on
  hold until publication is approved (the owner's decision, 2026-12-06). Upstream
  contributions, the license and the web hosting wait for the owner (`INVENTORY.md`,
  section 6).
- Reproduction steps for failures: none.

## Next execution

- Recommended next phase: Phase 2 (tasks in `ROADMAP.md`). Phase 4 can run in parallel, because
  the schemas are fixed.
- Dependencies: the Phase 1 pull request merged. The fork criterion of Phase 2 stays `partial`
  until publication is approved (the owner's decision, 2026-12-06).
- Exact starting instruction: the prompt of master plan section 0.3, followed by
  "Phase 2 のみ実行してください".
- Files to read first: `AGENTS.md`, then the files it lists.
