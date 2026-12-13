# ABC Proof Navigator — Handoff

## Current state

**13 December 2026 JST · Phase 4 in progress.** [Integer abc comparison](ABC.md#integer-abc) · [日本語](ABC.md#整数-abc)

Branch `codex/phase4-h-abc-evidence-20261213` in the public Navigator repository.
Comparison commit `131a33ebb50e1fb60fd1ee8684931180af7fda24f0687a7a6ef95071de64b9a9`
starts at public main `c6543c15c6abba08a58df3177376c460e20f6db50cb2982e0bad09fb66d96c99`.
The GitHub API showed [#2](https://github.com/hirorylabo/abc-proof-navigator/pull/2) as the
sole open Navigator PR before submission. Its changes are excluded. Public Explorer main was
`c3a087a137b9af719608b4cd48e5643085a8b272` with no open PRs. The three documentation
changes since the [registered revision](data/source/hirorylabo-iut-proof-explorer.yaml)
leave the sources used here unchanged.

### Scope and evidence

- [Track H](data/track/ai-formalization.yaml) compares checks across approaches.
  This update covers one comparison and leaves the eight-track review open.
- [OpenAI](data/claim/openai-abc.yaml) and [Alpöge and collaborator](data/claim/alpoge-abc-rationals.yaml)
  are author claims. The [external report](data/source/sutherland-abc-verification.yaml)
  concerns challenge files. The [archive](data/source/alpoge-statements-only.yaml) has
  placeholders in the three inspected files. MLQ returned 403 on recheck.
- The [local equivalence](data/claim/iut-classical-abc-iff-finiteness.yaml) and
  [implication](data/claim/iut-variant-to-abc.yaml) have distinct types.
  `Iut.Cor312VariantHolds`, step 4 of P8(c) and the gap target remain open.
  Navigator read third-party logs and ran no Lean build, local axiom check or semantic audit.

### Verification on the comparison branch

Python 3.13.1, jsonschema 4.26.0 and PyYAML 6.0.4. Use the [README setup](README.md#check-the-data).
Set `REV=e6f465051011b4cd93c0094abeaf7fa24314cc9c` for the sibling checkout.

| Command or method | Result |
|---|---|
| `./scripts/check.sh` | 8 tracks, 35 claims, 99 sources, 6 dependencies, 23 formalizations, 0 audits, 16 tasks, 5 attempts. 50 tests passed, up from 41. |
| `python3 scripts/import_iut_registry.py ../iut-proof-explorer "$REV" --check` | 68 registry rows, 0 differences |
| `python3 scripts/check_iut_snapshot.py ../iut-proof-explorer` | 68 rows, 18 declaration spellings, 5 attempt references. No elaboration or type check. |
| `git diff --check` and staged whitespace check | Clean |
| Mermaid 11.12.2 `parse` in a separate Node environment | 8 diagrams per README, 16 parses passed |
| Rendered Markdown tables | All 16 comparison rows per language link to external sources |

### Next bounded task

Review [the threshold and search interval](data/task/openai-abc-correspondence.yaml) using the
pinned paper, specification and implementation. Run `python3 scripts/update_readme.py`
after data edits, then `./scripts/check.sh`. Keep the Explorer pin and its priorities separate.

---

## December 12 release handoff (historical)

The visibility and release steps below describe the earlier candidate. Both repositories were
public at the December 13 check.

Updated 2026-12-12 JST, branch `codex/abc-joint-beta-20261212`, candidate version
`0.1.0-beta.2`. This repository has been public since 2026-12-08 (`v0.1.0-beta`). The
candidate refreshes the IUT index for a joint release with IUT Proof Explorer.

- **IUT pin.** The IUT track, its formalization records, attempts and the research-repository
  source point to `e6f465051011b4cd93c0094abeaf7fa24314cc9c` of
  `https://github.com/hirorylabo/iut-proof-explorer`. That repository is the two-commit
  standalone distribution of the IUT research (the LANA baseline without the IUT IV paper
  copies, then the fork's changes). It is still private; its publication waits for the
  owner's confirmation. Until then, outside readers cannot open the links that pin it.
- **Imported registry.** 68 rows of the IUT prior-art registry at that revision, with each
  row's recorded external revision, license annotation and reuse decision.
- **IUT formalizations.** 17 declarations, among them the step 3 theorem
  `Iut.WallEquiv.IsmLinear.ismLogEquiv_smul` and the two open targets
  `IsmFactorStatement` and `GapIsmStatement` (definitions of propositions, not theorems).
  5 historical attempts point to the same revision.
- **Tracks.** A and C–H have research records. Track B (Joshi / Arithmetic Teichmüller
  Spaces) keeps its scope description while [PR #2](https://github.com/hirorylabo/abc-proof-navigator/pull/2)
  awaits the owner's review; this candidate does not include it.
- **New files.** [IUT.md](IUT.md) (guide from a record to the Lean declaration),
  [NOTICE](NOTICE), `scripts/check_iut_snapshot.py` with its tests, an issue template and a
  pull request template.

All formalization statuses stay at `statement-formalized`. Navigator has no audit records.
Nothing here says that IUT, Corollary 3.12 or abc is proved.

### Verification

Run on macOS arm64 with Python 3.13.1, jsonschema 4.26.0 and PyYAML 6.0.4, from the
Navigator root with an IUT checkout containing the pinned commit beside it.

| Check | Command | Result |
|---|---|---|
| Records, evidence rules, links, tests | `./scripts/check.sh` | `OK: records: 8 track, 32 claim, 94 source, 6 dependency, 19 formalization, 0 audit, 13 task, 5 attempt`; 41 tests passed |
| IUT source cross-check | `python3 scripts/check_iut_snapshot.py ../iut-proof-explorer` | 68 registry rows, 17 declaration spellings, 5 attempt references |
| Registry replay | `python3 scripts/import_iut_registry.py ../iut-proof-explorer e6f465051011b4cd93c0094abeaf7fa24314cc9c --check` | 68 registry rows, 0 source records differ |

Not verified: anonymous access to the IUT repository (impossible while it is private); a
Lean build or axiom audit by Navigator (the cross-check compares source spellings only); the
external sources that keep `retrieval.status: unverified`.

### Remaining release steps

Each step that changes visibility, tags or releases needs the owner's confirmation at the time.

1. IUT Proof Explorer: turn off the Wiki of `hirorylabo/iut-proof-explorer`.
2. Make `hirorylabo/iut-proof-explorer` public (owner's confirmation).
3. Check it without signing in: clone, release assets, `python3 scripts/lake_cache_fetch.py info`
   and the issue forms.
4. Merge the pull request of this branch into `main` (owner's decision).
5. Create the annotated tag `v0.1.0-beta.2` and a pre-release from
   [RELEASE_NOTES.md](RELEASE_NOTES.md) (owner's confirmation).
6. Close PR #4 and PR #6. They pin revisions of an earlier unpublished copy of the IUT
   repository that do not exist in the public distribution; this branch replaces them.
7. Check the links in both directions without signing in: Navigator to IUT at `e6f4650`,
   and IUT to Navigator.

### History

- 2026-12-06: Phase 2 indexed the IUT research at a private revision. See
  [INVENTORY.md](INVENTORY.md#7-phase-2-inheritance) for that survey.
- 2026-12-08: this repository was recreated with SHA-256 object ids and made public;
  `v0.1.0-beta` was released as a pre-release (merge commit of PR #1). Pull request numbers
  in merge commits up to `66aef95` refer to an earlier repository.
- 2026-12-08: records for tracks C to H were merged in PR #3.
- 2026-12-09: contribution instructions for AI agents were merged in PR #5.
- 2026-12-12: this candidate moves the IUT index to the standalone distribution.

### Next execution

After the release steps above: review track B in PR #2 (the owner reads it first), the five
open tasks of tracks C–H, and the eight-track comparison of Phase 4. Problem 8(c) step 4 and
`GapIsmStatement` remain open in IUT Proof Explorer, which sets its own research priorities.
For an IUT index update use [AGENTS.md §7](AGENTS.md#7-updating-the-iut-index).
