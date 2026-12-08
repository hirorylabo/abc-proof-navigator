# Roadmap

Status values: `pending`, `in-progress`, `partial`, `done`, `blocked`. A phase is `done` only
when every completion criterion of its section of the
[master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) is met; dependencies are those of its
section 6. The project rules in [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md), section 3, apply to
every phase.

| Phase | Goal | Depends on | Status | Basis |
|---|---|---|---|---|
| 1 | Foundation | none | done | PR #1 (earlier private repository) merged at `4ded0031` |
| 2 | LANA integration and asset migration | 1 | partial | Index, importer, source checks and handoff complete. No formal LANA fork will be made (owner, 2026-12-07); the master-plan criterion is settled that way, and the phase stays `partial` until the owner confirms it as met. |
| 3 | Core research tracks A to D | 1, 2 | in-progress | A was indexed in Phase 2. C and D were seeded on 2026-12-08 (branch `claude/tracks-cdg-recent`); B is in a separate pull request that the owner reads before it is merged. Not `done`: the records await review and merge, and the criteria have not been checked as a whole. |
| 4 | Expand the landscape, E to H | 1 | in-progress | E to H were seeded on 2026-12-08 (branch `claude/tracks-cdg-recent`). Not `done`: the eight-track comparison is still to do, and the records await review and merge. |
| 5 | Interactive web MVP | 3, 4 | pending | Hosting is not decided. Once the repository is public, free GitHub Pages is available ([INVENTORY.md](INVENTORY.md), section 6) |
| 6 | Advanced navigation | 5 | pending | |
| 7 | Lean verification infrastructure | 2, 3 | pending | |
| 8 | Cross-approach audit | 7 | pending | |
| 9 | OSS release v0.1 (the formal v0.1.0) | 6, 8 | pending | Not satisfied by `v0.1.0-beta` below. License is decided (2026-12-07). |

## v0.1.0-beta: early public release (not Phase 9)

On 2026-12-07 the owner decided to publish this repository and `iut-proof-explorer` as open
source, announced as `v0.1.0-beta`. On 2026-12-08 the owner moved the publication of this
repository forward to that day, ahead of `iut-proof-explorer` (then planned for 2026-12-11), and it was
published at 13:45 JST (tag `v0.1.0-beta`, pre-release). It is an
early public beta of what exists after Phase 2: one IUT track with content, seven stub tracks,
no web portal, no Navigator audit records. It is separate from Phase 9 (the formal v0.1.0), whose completion
criteria are not met, and it does not change the status of any phase. What remains is listed in
[HANDOFF.md](HANDOFF.md); the contents and limits are in
[RELEASE_NOTES.md](RELEASE_NOTES.md).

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

Completion criteria of master plan sections 9 and 10, as of 2026-12-08. None is checked yet, because
the records are on branches that the owner has not merged.

- [ ] The records of the eight tracks conform to the common schemas. On the branch
  `claude/tracks-cdg-recent`, tracks A and C to H pass the validator; B is in its own pull request.
- [ ] Key claims, sources, statuses and tasks are recorded with evidence. Each seeded track has at
  least one claim and one open task.
- [ ] Unverified links, claims and gaps are not hidden. Sources that were not opened keep
  `retrieval.status: unverified`, and the `limits` of each status say what was not checked.
- [ ] The eight tracks can be compared, or the comparison is a stated task after merge. It is a
  stated task in [HANDOFF.md](HANDOFF.md).
- [ ] Data validation and reference checks pass. They pass on the branch.
- [ ] Commit, HANDOFF and ROADMAP are updated. Done on the branch; the phases are reassessed after
  the merge.

## Decisions awaiting the owner

Decided on 2026-12-07: the license (Apache-2.0 for code, CC BY 4.0 for data and documents),
the publication of both repositories as `v0.1.0-beta` (this repository on 2026-12-08,
`iut-proof-explorer` then planned for 2026-12-11), the form of the
`iut-proof-explorer` publication (a new independent repository with noreply commit metadata),
and no formal LANA fork. Still open: upstream contributions and the web hosting
([INVENTORY.md](INVENTORY.md), section 6). Neither blocks the beta.
