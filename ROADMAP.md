# Roadmap

Status values: `pending`, `in-progress`, `partial`, `done`, `blocked`. A phase is `done` only
when every completion criterion of its section of the
[master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) is met; dependencies are those of its
section 6. The project rules in [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md), section 3, apply to
every phase.

| Phase | Goal | Depends on | Status | Basis |
|---|---|---|---|---|
| 1 | Foundation | none | done | PR #1 (earlier private repository) merged at `4ded0031` |
| 2 | LANA integration and asset migration | 1 | partial | Index refreshed for IUT `e6f4650` on 2026-12-12. [Cross-check](IUT.md#compare-two-checkouts) added. No formal LANA fork will be made (owner, 2026-12-07); the master-plan criterion is settled that way, and the phase stays `partial` until the owner confirms it as met. |
| 3 | Core research tracks A to D | 1, 2 | in-progress | A is indexed. C and D merged in #3. B awaits owner review in [#2](https://github.com/hirorylabo/abc-proof-navigator/pull/2). |
| 4 | Expand the landscape, E to H | 1 | in-progress | E to H merged in #3. [Track H integer abc comparison](ABC.md#integer-abc) added on 2026-12-13 in `131a33e`. The eight-track comparison remains open. |
| 5 | Interactive web MVP | 3, 4 | pending | Hosting is undecided ([INVENTORY.md](INVENTORY.md), section 6) |
| 6 | Advanced navigation | 5 | pending | |
| 7 | Lean verification infrastructure | 2, 3 | pending | |
| 8 | Cross-approach audit | 7 | pending | |
| 9 | OSS release v0.1 (the formal v0.1.0) | 6, 8 | pending | Not satisfied by `v0.1.0-beta` below. License is decided (2026-12-07). |

## Beta snapshots

- The [December 8 public beta](https://github.com/hirorylabo/abc-proof-navigator/releases/tag/v0.1.0-beta)
  had IUT data and seven stubs. [PR #3](https://github.com/hirorylabo/abc-proof-navigator/pull/3)
  then added records for C–H. PR #5 added instructions for contributors.
- The December 12 companion candidate `v0.1.0-beta.2` refreshes the Phase 2 IUT index.
  The [handoff](HANDOFF.md) records verification and the remaining release steps.
  No phase was advanced by this maintenance work. The web portal and independent audit
  infrastructure remain on the roadmap.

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
| Formal fork and upstream contributions | Decided 2026-12-07: no formal LANA fork. `iut-proof-explorer` is published as a new independent repository, not a GitHub fork, and is linked to upstream by pinned commits. Upstream contributions require a separate decision. | Decided: no fork |
| Inheritance and provenance | [Asset table](INVENTORY.md#7-phase-2-inheritance), repository license, original module commits and 67 registry rows, each with both revisions and the source line. | Complete |
| IUT index and working rules | [IUT track](data/track/iut.yaml), Problems 1–8 in source order, five historical rejections, and [cross-repository workflow](AGENTS.md#7-updating-the-iut-index). The existing Mac research checkout was clean before migration. | Complete |
| Verification and handoff | [HANDOFF.md](HANDOFF.md) records the data/schema tests, registry replay, statement checks and their scope. | Complete on the PR branch |

## Phases 3 and 4 — in progress

Current scope as of December 13. See master plan sections 9 and 10.

- [x] A and C–H include sources, claims and tasks. H links to shared records.
- [x] Record validation and local reference checks pass for the indexed tracks.
- [ ] Review track B separately and check all eight against the completion criteria.
- [x] Compare the two integer formulations across OpenAI, the Alpöge announcement and Explorer. [Evidence and limits](ABC.md) · [Verification](HANDOFF.md#verification-on-the-comparison-branch).
- [ ] Complete the cross-track comparison, with unverified sources and gaps clearly labelled.

## Decisions

Code uses Apache-2.0 and data and documents use CC BY 4.0. IUT Proof Explorer is an
independent repository. The December 7 decision against a formal LANA fork stands.
Hosting and upstream contributions remain undecided. Neither blocks the beta.
