# Roadmap

Status values: `pending`, `in-progress`, `partial`, `done`, `blocked`. A phase is `done` only
when every completion criterion of its section of the
[master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) is met; dependencies are those of its
section 6. The project rules in [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md), section 3, apply to
every phase.

| Phase | Goal | Depends on | Status | Basis |
|---|---|---|---|---|
| 1 | Foundation | none | done, in review | Criteria below; pull request #1 awaits the owner's review |
| 2 | LANA integration and asset migration | 1 | pending | Can start. The fork is on hold until publication is approved (the owner's decision, 2026-12-06); upstream contributions stay prohibited (below) |
| 3 | Core research tracks A to D | 1, 2 | pending | |
| 4 | Expand the landscape, E to H | 1 | pending | Can start now; the schemas are fixed |
| 5 | Interactive web MVP | 3, 4 | pending | Hosting needs a decision: free GitHub Pages serves public repositories only ([INVENTORY.md](INVENTORY.md), section 6) |
| 6 | Advanced navigation | 5 | pending | |
| 7 | Lean verification infrastructure | 2, 3 | pending | |
| 8 | Cross-approach audit | 7 | pending | |
| 9 | OSS release v0.1 | 6, 8 | pending | Needs the owner's decisions on license and visibility |

## Phase 1: Foundation

Completion criteria, master plan section 7:

- [x] Inventory of existing assets, Git state, licenses and what may be published:
  [INVENTORY.md](INVENTORY.md).
- [x] Basic structure and main documents: [README.md](README.md), [README.ja.md](README.ja.md),
  [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md), [AGENTS.md](AGENTS.md),
  [RESEARCH_POLICY.md](RESEARCH_POLICY.md), this file, [HANDOFF.md](HANDOFF.md), and the master
  plan, copied unchanged.
- [x] Basic schemas and runnable data validation: [schemas/](schemas/) (eight record types and
  shared definitions), [scripts/validate.py](scripts/validate.py),
  [scripts/check.sh](scripts/check.sh), [tests/](tests/) (29 tests).
- [x] Hybrid repository strategy and concrete Phase 2 tasks: [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md),
  section 5, and the Phase 2 section below.
- [x] Test results, commit, handoff and roadmap: [HANDOFF.md](HANDOFF.md).

Seed data, real but minimal: the eight tracks as stubs, the abc conjecture with its
formal-conjectures formulation beside it, and ten source records that are all unverified.

## Phase 2: concrete tasks

Adjusted to the project rules. Nothing here publishes anything.

1. **Re-check the relations.** Compare the current head of `lana-agents/iut` with the base
   `b4a9966` (`scripts/prior_art_check.sh --review` in `iut-proof-explorer`), and confirm again
   that `iut-proof-explorer` is not a GitHub fork.
2. **Fork: on hold until publication is approved** (the owner's decision, 2026-12-06). A fork
   of `lana-agents/iut` would be public. Until publication is approved, the Navigator
   cross-references the private research repository by commit, and the fork criterion of
   Phase 2 stays `partial`, as master plan section 8 requires.
3. **Upstream contributions: the owner's decision.** Prohibited by the project rules today.
   Nothing to do until the owner decides otherwise.
4. **Local working copy.** Run `git status` in the owner's copy on the Mac (the owner, or a
   Remote Control session) before migrating anything, so that uncommitted work is not lost.
5. **IUT track index**, as records that link into `iut-proof-explorer` at a pinned commit:
   - a source record for `hirorylabo/iut-proof-explorer` (private);
   - claim records for the statements the research is about, for example the conditional
     implication from `Cor312VariantHolds` to formal-conjectures' `ABC.abc`, with each formal
     definition labelled as following the source or as a modelling choice (`RESEARCH.md`,
     section 2);
   - formalization records for the main declarations. Their status stays below `conditional-proof`
     until an audit record exists (Phase 7, or an audit re-run in Phase 2); earlier sessions'
     reports go in notes as reported, not reproduced;
   - task records that point to each problem of `OPEN_PROBLEMS.md` without changing their order,
     and attempt records for the rejected hypotheses of `RESEARCH.md`, section 5.
6. **Importer.** A script that turns rows of `prior-art/registry.tsv` into source records, with
   the registry revision and row as provenance; the registry stays canonical for IUT prior art.
7. **Working rules.** Write down how the repositories are updated: Navigator pull requests to
   `main`; `iut-proof-explorer` pull requests to its research branch; upstream synchronization
   as in its `ROADMAP.md`, section 3. A link from `iut-proof-explorer` to the Navigator is a
   change to that repository and needs the owner's approval.
8. **Verify and hand off.** `./scripts/check.sh`, then this file and `HANDOFF.md`.

## Decisions awaiting the owner

Upstream contributions, the license and the web hosting: [INVENTORY.md](INVENTORY.md),
section 6. None of them blocks Phase 1. The fork is decided: on hold until publication is
approved (the owner's decision, 2026-12-06).
