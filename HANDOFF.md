# ABC Proof Navigator — Handoff

## Current state

Updated 2026-12-08 JST. On 2026-12-08 the owner had this repository recreated as a new
repository with SHA-256 object ids and the same history up to
`66aef951e6b2b2a4a8d6feb54cbdc713fb71cf28dbd9cc808df40f69a80eea1b` (pull requests #1 to #3
were made in the earlier private repository), and moved its publication as `v0.1.0-beta`
forward to that day; `iut-proof-explorer` was published after it. What remains is
listed under [Release preparation](#release-preparation-for-v010-beta-branch-clauderelease-v010-beta).
The repository was made public and `v0.1.0-beta` was released on 2026-12-08 at 13:45 JST. Records
for tracks C to H were then added on a branch; see
[Records for tracks C to H](#records-for-tracks-c-to-h-branch-claudetracks-cdg-recent).
The rest of this section describes Phase 2 as of 2026-12-06.

Phase 2 as of 2026-12-06 JST: repository `hirorylabo/abc-proof-navigator` (private then), branch
`codex/navigator-phase2-iut-index`, based on the merge of Phase 1 PR #1 (`4ded0031`).
The Phase 2 data, importer, tests and operating instructions are at
`953d363e8e9d46c4ddb3fc70553c92f7da29ab1029e342d3f9b78fdf7c8858e1` (SHA-256).

**Phase 2 is partial.** The migration is complete on this branch. The owner decided on
2026-12-07 that no formal LANA fork is made. The research pin is
`879a7365af262adb3b18d03a5b3dfe1528625d17` (SHA-1). Its upstream base matches
`lana-agents/iut` main as checked on December 6. See the [inventory](INVENTORY.md#7-phase-2-inheritance)
for the Git relationships, original modules, licenses and setup for a future fork.

## Goal and changes

This execution makes the existing IUT research discoverable and its prior-art metadata
reproducible from a pinned private source. All eight tasks keep their original numbering.
The five historical attempts link the rejected approach to a relevant task and the reason it
failed. Start with the [IUT track](data/track/iut.yaml) and the
[cross-repository workflow](AGENTS.md#7-updating-the-iut-index).

The canonical registry has 67 rows. Two matched existing source records, 65 added new
sources, and one additional source identifies the private research repository. Imported
rows preserve the prior review date, external SHA, license and reuse decision alongside
the source registry commit and row number. The private source uses a repository coordinate
and commit. The schema still requires a URL for other kinds of source.

## Verification

The following checks ran on a clean clone of the Phase 2 content commit above on macOS arm64,
with Python 3.13.1, jsonschema 4.26.0 and PyYAML 6.0.4. The original Mac research working
tree was clean at `dfe74b7`; verification used a separate checkout at the pinned revision.

| Check | Method | Result |
|---|---|---|
| Data, references, links, policies, importer regressions | `./scripts/check.sh` | 8 tracks, 21 claims, 76 sources, 1 dependency, 14 formalizations, 0 audits, 8 tasks, 5 attempts. All 35 tests passed. |
| Registry replay | `python3 scripts/import_iut_registry.py ../iut-proof-explorer 879a7365af262adb3b18d03a5b3dfe1528625d17 --check` | 67 rows, zero differences. |
| Source cross-check | Compare each imported field to its original TSV line, all declaration names and paths to the pinned Git blobs, and library versions to the lockfile. Compare task and rejection numbers to the source headings. | All 67 rows, 14 declarations, 8 problems and 5 rejections matched. |
| Upstream | Research checkout: `./scripts/prior_art_check.sh --topic ALL --review` and `git merge-base --is-ancestor b4a9966 879a736` | Both ALL-tagged repositories unchanged. Upstream base is an ancestor. |
| Working tree | `git diff --check` and `git status --porcelain` in the verification clone | Clean. |

## Mathematical evidence

`Iut.abc_of_cor312Variant` takes the universal variant hypothesis as input and returns the
finite-exceptional-set formulation of abc. No edge to the constant-bound formulation has
been inferred. `gap_pos` quantifies over genuine formal initial data in the chosen tensorAut
model. The zero-gap results use specified smaller families. The numerical package
counterexamples have the scope of `Thm311Package`.

All 14 formalizations have status `statement-formalized`. Previous IUT gate results are
reported in [the inventory](INVENTORY.md#7-phase-2-inheritance). This execution checked the
pinned source; it did not run Lean, compare the IUT papers or reproduce an axiom audit.
It adds no result on Wall, SSIneq, Corollary 3.12 or abc.

## Release preparation for v0.1.0-beta (branch `claude/release-v0.1.0-beta`)

Prepared 2026-12-07 on top of PR #2. It adds `LICENSE` (Apache-2.0), `LICENSE-DATA`
(CC BY 4.0), `CITATION.cff` and `RELEASE_NOTES.md`; updates README.md, README.ja.md,
ROADMAP.md and INVENTORY.md section 6 to the owner's decisions of 2026-12-07. It does not
change `data/`, the visibility, tags or releases. The `v0.1.0-beta` release is separate from
Phase 9, and no phase status changed.

The publication was first planned for 2026-12-10, after `iut-proof-explorer`. On 2026-12-08
the owner moved this repository's publication forward to that day. TODO:

- [x] Merge PR #2 and PR #3 of the earlier private repository (2026-12-07).
- [x] Update the wording that says the repositories are private (README.md, README.ja.md,
  PROJECT_CONTEXT.md, AGENTS.md, ROADMAP.md, HANDOFF.md, INVENTORY.md) and the Related
  repositories entry; set the publication date in the release notes and `date-released` in
  `CITATION.cff` (early-release pull request, 2026-12-08).
- [x] Change the repository visibility to public (the owner confirmed it; done 2026-12-08 13:45 JST
  after the merge of the early-release pull request #1, merge commit
  `4ba80049bfa350a91df90ee4e20f23dd3ad24182fb89df6a4e8e8587217cf549`).
- [x] Create the `v0.1.0-beta` tag and the GitHub release (pre-release) from `RELEASE_NOTES.md`
  (the owner confirmed it; annotated tag on that merge commit, release published 2026-12-08
  04:45 UTC).
- [x] After `iut-proof-explorer` is published (2026-12-08; see
  [Pin switch](#pin-switch-to-the-public-iut-repository-branch-claudeproject-thread-7i138z)): replace the research pin
  `879a7365af262adb3b18d03a5b3dfe1528625d17` and the private repository coordinate in `data/`
  (IUT track, formalizations, the research-repository source, AGENTS.md section 7) with
  `https://github.com/hirorylabo/iut-proof-explorer` and the new SHA of the same tree; rerun
  `python3 scripts/import_iut_registry.py ../iut-proof-explorer <new-sha> --check` and
  `./scripts/check.sh`; then remove the notes about the unpublished research repository from
  README.md, README.ja.md and RELEASE_NOTES.md.
- [ ] Add records with sources to four tracks (function field analogues, transcendence theory,
  Pasten / Shimura curves, Joshi / Arithmetic Teichmüller Spaces) by pull request. The owner
  reads the Joshi track before it is merged. In progress on 2026-12-08: the Joshi track in pull
  request #2; the other three, with the recent items of tracks E, F and H, on the branch below.

## Records for tracks C to H (branch `claude/tracks-cdg-recent`)

Prepared 2026-12-08 on top of `main` (the merge commit above). It seeds tracks C (Pasten /
Shimura curves), D (transcendence theory), E (analytic number theory), F (Vojta), G (function
field analogues) and H (AI-assisted formal mathematics) with sourced records and sets their
`data_status` to `seeded`. Track B (Joshi) is in the separate pull request #2, which the owner
reads before it is merged; this branch does not depend on it.

| Track | Claims | Other records |
|---|---|---|
| C | `pasten-shimura-valuation-product` and `pasten-invent-subexp-abc` (published, `partial-result`); `pasten-2612-02284-loglog` (preprint of 2026-12-01, `proof-claimed`) | 2 new and 1 updated sources; dependencies `uses` (two) and `related` (to Zhang); task `pasten-p1` |
| D | `stewart-tijdeman-1986` and `stewart-yu-2001` (`partial-result`); `zhang-subexp-log-c` (Zenodo preprint of 2026-11-20, `proof-claimed`) | 3 new and 1 updated sources; formalization `zhang-subexp-lean` (`statement-formalized`); task `zhang-subexp-audit` |
| E | `bclt-exceptional-set` (`partial-result`; journal version of 2026-12-07) | 1 updated source; task `bclt-lean-check` |
| F | `vojta-truncated-conjecture` (`conjecture`) | 4 new sources, among them Soulé's arXiv:2611.05217, whose v2 comment says the paper is false; dependency `implies` to abc; task `vojta-p1` |
| G | `mason-stothers` (`established-theorem`) | 5 new sources; formalization `mathlib-polynomial-abc` (`statement-formalized`); dependency `analogue` to abc; task `mathlib-polynomial-abc-audit` |
| H | none new; its key claims point to the formal statements above | 3 new sources for Levent Alpöge's announcement on X of 2026-12-07 (the post and two news reports; no claim record); 1 updated source (`miyamoto-renya-abc-research`) |

Verification: `./scripts/check.sh` printed `OK: records: 8 track, 30 claim, 93 source, 6
dependency, 16 formalization, 0 audit, 13 task, 5 attempt`, and the 35 tests passed (Python
3.13.1, jsonschema 4.26.0, PyYAML 6.0.4); `git diff --check` was clean. Sources were read through
the arXiv API and arXiv HTML, Crossref, the Zenodo API, the GitHub API and the pages named in each
record. No file was downloaded.

Not verified: the original papers behind publishers (Stewart–Tijdeman, Stewart–Yu, Stothers,
Mason, Snyder, Vojta's book), whose source records stay `unverified` and whose statements come from
restatements in later papers or from Mathlib; the journal texts of the Pasten and
Bernert–Browning–Lichtman–Teräväinen papers, read only through arXiv; the build and the axioms of
every formalization, all `statement-formalized`; the statements-only Lean archive linked to the
Alpöge announcement, which was neither downloaded nor used; the X post beyond its opening.

Next bounded tasks: the five open tasks of these tracks; reading the Lean code of
`Miyamoto-Renya/ABC-RESEARCH` at a pinned commit; the eight-track comparison of Phase 4, after the
track pull requests are merged.

## Pin switch to the public IUT repository (branch `claude/project-thread-7i138z`)

Prepared 2026-12-08 for the publication of `hirorylabo/iut-proof-explorer`, which the owner
then moved to a later date, as a new independent public repository whose history rewrites only
the commit metadata of the private development history (author and committer addresses replaced
by the GitHub noreply address; every commit keeps its tree; the map is `docs/history-map.tsv` in
that repository).

- The research pin `879a7365af262adb3b18d03a5b3dfe1528625d17` becomes
  `0677c951eeef9676a2c024e008b3bb264bf5451b`, the same tree, in all 90 records of `data/` that
  carry it and in AGENTS.md section 7. The source record of the research repository gets
  `locator.url`, and its retrieval note says why the 2026-12-06 inspection still applies.
- README.md, README.ja.md, RELEASE_NOTES.md, PROJECT_CONTEXT.md and AGENTS.md no longer say that
  the research repository is private. README.md and README.ja.md also describe tracks C to H as
  seeded (pull request #3) instead of stubs. INVENTORY.md stays a record of 2026-12-06.

Verification: `python3 scripts/import_iut_registry.py <clone of the rewritten history>
0677c951eeef9676a2c024e008b3bb264bf5451b --check` reported 67 registry rows and 0 differing
source records; `./scripts/check.sh` printed `OK: records: 8 track, 30 claim, 93 source, 6
dependency, 16 formalization, 0 audit, 13 task, 5 attempt` and the 35 tests passed; `git diff
--check` was clean. Merge only after the public repository serves that commit.

Rechecked 2026-12-09 against the research repository's `main` at `80ab56c`: the pinned commit is
still an ancestor of `main` with the same tree, `docs/history-map.tsv` still maps
`879a7365` to it, and the changes since `0ed4b10` touch documents only. The statements that the
research repository was published on 2026-12-08 were changed so that they hold for a later date.

## Next execution

The owner reviews the Navigator PRs and decides their merge. To reproduce the Phase 2 work,
use [AGENTS.md §7](AGENTS.md#7-updating-the-iut-index). For a later execution see the
[roadmap](ROADMAP.md). No LANA fork will be made (owner, 2026-12-07). Problem 8(c) steps 3 and
4 are mathematically open, and work on step 3 is on hold in the separate IUT project.
