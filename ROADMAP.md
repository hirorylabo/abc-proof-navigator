# Roadmap

Status values: `pending`, `in-progress`, `partial`, `done`, `blocked`. A phase is `done` only
when every completion criterion of its section of the
[master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) is met; dependencies are those of its
section 6. The project rules in [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md), section 3, apply to
every phase.

| Phase | Goal | Depends on | Status | Basis |
|---|---|---|---|---|
| 1 | Foundation | none | done | PR #1 merged at `4ded0031` |
| 2 | LANA integration and asset migration | 1 | partial | Private index, importer, source checks and handoff complete. Formal fork deferred by the owner. |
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

## Phase 2 — LANA integration and asset migration

| Master-plan criterion | Evidence at the December 6 research pin | Status |
|---|---|---|
| Repository relationships | Upstream main matches the base in the registry. The private research branch contains that base. GitHub lists no fork owned by this project. Navigator indexes the research branch by revision. | Checked |
| Formal fork and upstream contributions | Owner deferred the public fork. The approved private configuration and the later setup are documented in [the inventory](INVENTORY.md#7-phase-2-inheritance). Upstream contributions require a separate decision. | Deferred |
| Inheritance and provenance | [Asset table](INVENTORY.md#7-phase-2-inheritance), repository license, original module commits and 67 registry rows, each with both revisions and the source line. | Complete |
| IUT index and working rules | [IUT track](data/track/iut.yaml), Problems 1–8 in source order, five historical rejections, and [cross-repository workflow](AGENTS.md#7-updating-the-iut-index). The existing Mac research checkout was clean before migration. | Complete |
| Verification and handoff | [HANDOFF.md](HANDOFF.md) records the data/schema tests, registry replay, statement checks and their scope. | Complete on the PR branch |

## Decisions awaiting the owner

Upstream contributions, the license and the web hosting: [INVENTORY.md](INVENTORY.md),
section 6. None of them blocks Phase 1. The fork is decided: on hold until publication is
approved (the owner's decision, 2026-12-06).
