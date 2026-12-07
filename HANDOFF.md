# ABC Proof Navigator — Handoff

## Current state

Updated 2026-12-06 JST. Private repository `hirorylabo/abc-proof-navigator`, branch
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

TODO on the publication day (planned 2026-12-10), after the owner publishes
`iut-proof-explorer`:

- [ ] Replace the research pin `879a7365af262adb3b18d03a5b3dfe1528625d17` and the private
  repository coordinate in `data/` (IUT track, formalizations, the research-repository source,
  AGENTS.md section 7) with `https://github.com/hirorylabo/iut-proof-explorer` and the new
  SHA of the same tree; rerun
  `python3 scripts/import_iut_registry.py ../iut-proof-explorer <new-sha> --check` and
  `./scripts/check.sh`.
- [ ] Update the wording that says the repositories are private (README, PROJECT_CONTEXT.md,
  AGENTS.md section 2) and the Related repositories entry.
- [ ] Merge PR #2 and this PR (owner's decision), then change the repository visibility.
- [ ] Add `date-released` to `CITATION.cff`.
- [ ] Create the `v0.1.0-beta` tag and the GitHub release (pre-release) from `RELEASE_NOTES.md`.

## Next execution

The owner reviews the Navigator PRs and decides their merge. To reproduce the Phase 2 work,
use [AGENTS.md §7](AGENTS.md#7-updating-the-iut-index). For a later execution see the
[roadmap](ROADMAP.md). No LANA fork will be made (owner, 2026-12-07). Problem 8(c) steps 3 and
4 are mathematically open, and work on step 3 is on hold in the separate IUT project.
