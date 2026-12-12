# Inventory of existing assets (Phase 1)

For the current source revision see [the December 12 update](#8-december-12-distribution).

Historical snapshot of 2026-12-06, taken by the Phase 1 session. Each row says how it was checked. It
describes the repositories as they were then, when both were private; this repository was
published on 2026-12-08 ([release notes](RELEASE_NOTES.md)).
Nothing in the inventoried repositories was changed, and nothing was pushed upstream.

## 1. Method and limits

- `hirorylabo/iut-proof-explorer`: a fresh clone in a cloud session (shallow history), the
  research branch fetched by name, branch heads from `git ls-remote`, and repository metadata
  from the GitHub API.
- Project notes: the owner's private status page and the project's notes, for decisions and
  constraints only. Nothing from them is copied here.
- Not inspected: the owner's local working copy on the Mac (only its directory names were
  visible, so its `git status` and any uncommitted changes are unknown), an older private
  mirror outside GitHub, and the current state of every external repository, `lana-agents/iut`
  included. This session's GitHub access covers the owner's repositories only.

## 2. `hirorylabo/iut-proof-explorer`

| Item | Value | How checked |
|---|---|---|
| Visibility | private | GitHub API |
| GitHub fork | no: `fork: false`, no parent. Its history contains the upstream history, but it is an independent repository, not part of the fork network of `lana-agents/iut` | GitHub API |
| Default branch | `main` at `0226c62`, the initial merge of upstream, before any research | `git ls-remote` |
| Research branch | `cursor/iut-unexplored-paths-1a7c` at `879a7365af262adb3b18d03a5b3dfe1528625d17` (merge of PR #15, 2026-12-06 11:41 JST) | fetch and `git rev-parse` |
| Other branches | `cursor/iut-lean-research-1a7c` (`2b7eae6`, first checkpoint), seven `claude/project-thread-*` PR heads, two `codex/*` branches | `git ls-remote` |
| Tags and releases | none | `git ls-remote` |
| License | Apache-2.0. `LICENSE` is unchanged from the upstream base `b4a9966` | GitHub API and `git diff` |
| Toolchain | `leanprover/lean4:v4.32.0`, Mathlib `v4.32.0`, 15 pinned `lana-agents` packages | `lean-toolchain`, `lake-manifest.json` |
| Upstream base | `lana-agents/iut` `b4a9966ffe09b5019b57e05b2497972b22799e4a` (2026-11-22) | `RESEARCH.md` section 1 |
| Lean added since the base | 8 modules under `Iut/WallEquiv/`: `Unexplored`, `Ind2Orbit`, `Ind2Tiers`, `ContainerAndWall`, `Synthesis`, `Ind2Fidelity`, `IsmNorm`, `IsmLog`; `Iut.lean` imports them | `git diff --name-status b4a9966 879a736` |
| Documents added | `AGENTS.md`, `CONTRIBUTING.md`, `OPEN_PROBLEMS.md` (8 problems), `PRIOR_ART.md`, `RESEARCH.md`, `ROADMAP.md`, four `Plans/` notes; `README.md` changed | same diff |
| Scripts added | `cloud_ci.sh`, `local_check.sh`, `prior_art_check.sh` and `.py` with tests; `audit_axioms.sh` changed. The OCI cache script `lake_cache.sh` is on the PR #5 branch, not on the research branch | same diff, `ls scripts` |
| Inherited from upstream, unchanged | `formalization.yaml` (format v0.4 of mathlib-initiative/formalization.yaml), `Comparator/`, `references/` | same diff |
| Verification state | Not re-run in Phase 1. Earlier sessions recorded `scripts/cloud_ci.sh` passing at `44ef39a` (head of PR #15) and at `2ff2efd` (head of PR #14); the merge `879a736` itself has no recorded run | project records |

### Publication constraints

- The repository is private. The owner's decision on a public release was No-Go as of
  2026-12-04; the remaining blockers are tracked in the project notes.
- History: the commit metadata (author fields and `Co-authored-by` trailers) needs the owner's
  review before anything is published with its history; the item is tracked in the project
  notes. Rewriting it would need a new repository, because force-pushing is prohibited.
- The headers of the eight added Lean modules carry the name the owner chose and confirmed on
  2026-12-05.
- `references/iut4.pdf`, `iut4.txt` and `iut4-section1.txt` are copies of a third-party paper that
  upstream distributes. The Navigator links to the paper and does not copy these files.

## 3. Assets the Navigator can reuse

| Asset | Location (at `879a736`) | Provenance and license | Use in the Navigator | Public later? |
|---|---|---|---|---|
| Eight Lean research modules | `Iut/WallEquiv/*.lean` | the fork's own work on `lana-agents/iut`; Apache-2.0 | Formalization records of the IUT track, by repository, commit and declaration (Phase 2); audit records in Phase 7. Code is referenced, not copied | When the owner publishes `iut-proof-explorer` |
| Research log, open problems, roadmap | `RESEARCH.md`, `OPEN_PROBLEMS.md`, `ROADMAP.md` | the fork; Apache-2.0 | Claims, tasks and failed attempts of the IUT track (Phase 2 and 3), as records that link back | Same |
| Prior-art registry | `prior-art/registry.tsv` (67 data rows plus the header), `PRIOR_ART.md`, `prior-art/reviews.md`, `scripts/prior_art_check.*` | the fork; rows describe third-party repositories under their own licenses | Source records for all tracks (Phase 2 to 4), imported by script; the registry stays canonical for IUT prior art | Row metadata is public information; review before release |
| Audit scripts | `scripts/audit_axioms.sh`, `audit_trust.sh`, `cloud_ci.sh` | upstream and the fork; Apache-2.0 | Procedure for Phase 7 audits; referenced, or ported with attribution | Yes, with attribution |
| Comparator | `Comparator/Challenge.lean`, `Solution.lean`, `config.json` | upstream; Apache-2.0; contains `ABC.abc` and `ABC.radical` copied verbatim from formal-conjectures `1646ca1` (Apache-2.0) | Second formulation in `data/claim/abc-conjecture.yaml`; common definitions in Phase 7 | Already public upstream |
| `formalization.yaml` | repository root | upstream; Apache-2.0 | An existing metadata format with `relationship`, `author_endorsement`, `sorry_count` and `axioms`. Phase 2 and 7 should import such files from other repositories rather than retype them | Already public upstream |
| Status page and project notes | outside Git | private | Status index only | No |
| CI cache reports | the project's shared folder | private measurements | None | No |
| Local working copy on the Mac | owner's computer | unknown state | Run `git status` there before migrating anything (Phase 2) | n/a |

## 4. Upstream and forks

- `lana-agents/iut` is public. At `b4a9966` its `LICENSE` is Apache-2.0 (read from the local
  history of `iut-proof-explorer`). Its current head was not re-checked.
- Known GitHub forks, from the 2026-12-02 survey in `RESEARCH.md` section 3: `tdupu/iut` only,
  with no commits of its own. `iut-proof-explorer` is not a fork in GitHub's sense.
- GitHub documentation, read on 2026-12-06: "Public repository forks are public, and private
  repository forks are private" and "You cannot change the visibility of a fork by itself."
  Creating the LANA fork of master plan section 2.1 would therefore publish a public repository
  under the owner's account. It has not been created (section 6).
  [About permissions and visibility of forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks)

## 5. Master plan candidates against existing prior art

The candidates of master plan section 3.1 were looked up in the registry, `PRIOR_ART.md`,
`prior-art/reviews.md` and `prior-art/focus.tsv` at `879a736`. Each is now a source record with
`retrieval.status: unverified`; none was opened in Phase 1.

| Candidate | Already known in `iut-proof-explorer`? | Record |
|---|---|---|
| `lana-agents/iut` | registry row, `reuse: base`, `b4a9966`, checked 2026-12-02 | `source/lana-agents-iut` |
| arXiv 2403.10430 (ATS IV) | no (the registry lists repositories, not papers) | `source/arxiv-2403.10430` |
| arXiv 2401.13508 (ATS III) | no | `source/arxiv-2401.13508` |
| `sfingali/joshi-abc-formalization` | registry row, `reuse: watch`, `645d91d`, checked 2026-12-04, license recorded as none, `v4.28.0` | `source/sfingali-joshi-abc-formalization` |
| arXiv 2612.02284 (Pasten) | no | `source/arxiv-2612.02284` |
| `ryzfsu/abc-log-bound-subexponential` | named in `PRIOR_ART.md` section 6 as screened (not a registry row) | `source/ryzfsu-abc-log-bound-subexponential` |
| arXiv 2410.12234 (exceptional set) | not the paper; `b-mehta/ABC-Exceptions` is screened in `PRIOR_ART.md` section 6, link to the paper unchecked | `source/arxiv-2410.12234` |
| `Miyamoto-Renya/ABC-RESEARCH` | no | `source/miyamoto-renya-abc-research` |
| proofxiv.org abc page | no | `source/proofxiv-abc-conjecture` |

Already recorded there and relevant beyond IUT, for Phases 3 and 4 (not imported yet, not
re-checked): `Ember-Institute/KirtiJoshi-abc` (track B, `watch`, no license);
`TauCetiProject/TauCeti` (an abc statement, its equivalence with formal-conjectures' `ABC.abc`,
and Szpiro implying abc, as described in `PRIOR_ART.md`; tracks C, F, H); `seewoo5/lean-poly-abc`
(track G); `b-mehta/ABC-Exceptions` and `Aky-lab/abc-exceptional-set-11-20` (track E);
`ryzfsu/abc-log-bound-two-ninths` (track D); `yygotm/expest-section5-lean` (track A);
formal-conjectures (track H).

## 6. Decisions for the owner

None of these blocks Phase 1.

1. **LANA fork (Phase 2).** Decided (2026-12-07): no formal fork is made. The IUT research is
   published as a new independent repository, `hirorylabo/iut-proof-explorer` (not a GitHub
   fork), which refers to `lana-agents/iut` by pinned commits. This settles the hold of
   2026-12-06.
2. **Upstream contributions (master plan section 2.1).** Pull requests, issues and pushes to
   upstream are prohibited by the project rules. Any change is the owner's decision.
3. **License of this repository.** Decided (2026-12-07): Apache-2.0 for code (`scripts/`,
   `schemas/`, `tests/`, `requirements.txt` and similar), CC BY 4.0 for data (`data/`) and
   documents (`*.md`). See `LICENSE` and `LICENSE-DATA`.
4. **Hosting of the web portal (Phase 5).** Not decided. On a free personal account, GitHub
   Pages serves public repositories only, so it is available once this repository is public.
   [GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)
5. **Commit metadata in the history of `iut-proof-explorer`.** The December 7 plan used
   noreply addresses. The December 12 distribution also separates the public source history
   from the development history. See section 8.

## 7. Phase 2 inheritance

On 2026-12-06 the public upstream `main` was `b4a9966ffe09b5019b57e05b2497972b22799e4a`.
The research repository's `./scripts/prior_art_check.sh --topic ALL --review` compared the
two ALL-tagged repositories and found both unchanged. GitHub's forks endpoint listed
`tdupu/iut`. GitHub reported `fork=false` for the owner's private research repository.
`git merge-base --is-ancestor` found the upstream base in research commit
`879a7365af262adb3b18d03a5b3dfe1528625d17`, and `git diff` found no changes to LICENSE
or Comparator between those commits. Navigator's own Phase 1 merged at `4ded0031`.

The owner's Mac research checkout was clean at `dfe74b7`, 12 commits behind the research
pin. The migration read a separate clone at the pin. The [IUT track](data/track/iut.yaml)
references the eight added modules below. The original trees retain their authorship and
Apache-2.0 notices. The table gives the commits where the files first appeared in that history.

| Research module under `Iut/WallEquiv/` | First commit | Navigator entry |
|---|---|---|
| Unexplored | `b83443d` | [Label-union inequality](data/formalization/iut-literal-labels.yaml) |
| Ind2Orbit | `a3df8ab` | [Local term](data/formalization/iut-ind2-formula.yaml) and [positive tensor gap](data/formalization/iut-tensor-gap.yaml) |
| Ind2Tiers | `2c2243b` | [Field/unit family](data/formalization/iut-field-unit-gap.yaml) |
| ContainerAndWall | `e2e9940` | [Bounds and counterexamples in Thm311Package](data/formalization/iut-bounded-package.yaml) |
| Synthesis | `fad25d5` | [Single-container existence with the variant as condition](data/formalization/iut-single-container-variant.yaml) |
| Ind2Fidelity | `aca2eb7` | [Open-stable family](data/formalization/iut-open-stable-gap.yaml) |
| IsmNorm | `7ea89dc` | [Finite-index subgroups](data/formalization/iut-ism-finite-index.yaml) |
| IsmLog | `41c7179` | [Comparison of Ism definitions](data/formalization/iut-ism-to-reconstruction.yaml) and [log-shell subgroup bound](data/formalization/iut-ism-log-shell.yaml) |

The IUT registry credits Urahigashi's `ind2-gap` paper (DOI 10.5281/zenodo.24039377)
for the closed form and positivity on LANA's definitions. Its mixed licensing is recorded
in the [registry row](data/source/turahigashi-iut-explicit-initial-theta.yaml).
The four other formalization records index upstream material in the private research tree:
[the comparator](data/formalization/iut-variant-to-abc.yaml), [ThetaShift and the wall](data/formalization/iut-wall-theta-shift.yaml),
[the packet sum](data/formalization/iut-packet-wall.yaml) and [Theorem 1.10](data/formalization/iut-theorem110.yaml).

All 67 rows of the canonical registry are represented, including `skip` rows. Two matched
existing source IDs. The import covers metadata only. Each row carries the source snapshot
and line as well as the external project's previously reviewed SHA, date, license and reuse
decision. No external code or paper text was imported. The original eight problems and five
rejected hypotheses are indexed in source order or linked to the relevant task. Instructions
for refreshing the data are in [AGENTS.md](AGENTS.md#7-updating-the-iut-index).

The IUT project's December 6 report for the merged research pin records a cached gate pass,
with IsmNorm, IsmLog and Iut recompiled. Navigator read the declarations and did not rerun
that gate. Its records use `statement-formalized`. There is no Navigator audit record for
this revision.

**Historical fork handoff (December 6).** Until the owner approves publication, the source coordinate and research
pin above are the integration point. If a formal fork is later authorized, create it from
the upstream repository, check its GitHub parent and visibility, and clone it separately
with the owner's fork as `origin` and LANA as `upstream`. Check the new base against the
recorded research pin before proposing any migration of patches. A reverse link from the
private research repository requires its own approved PR.

## 8. December 12 distribution

The [current IUT source record](data/source/hirorylabo-iut-proof-explorer.yaml) identifies
`e6f465051011b4cd93c0094abeaf7fa24314cc9c`. The initial distribution commit preserves
the LANA baseline `b4a9966ffe09b5019b57e05b2497972b22799e4a` without the IUT IV paper
and two extracts. The next commit contains the independent research tree. The original
LANA commit is a provenance reference outside this two-commit history.

The eight research modules above are now joined by `PadicSmul`, `IsmLinear` and
`IsmStatements`. The [step 3 theorem](data/formalization/iut-ism-linearity.yaml) uses
the scalar multiplication result from `PadicSmul`. The other new records index the
[local transport target](data/formalization/iut-ism-factor-transport.yaml) and the
[gap target](data/formalization/iut-ism-gap.yaml). The underlying source of `IsmLog`
changed in its introductory comments. The fourteen earlier declarations remain available.

The registry now has 68 rows. The [additional source](data/source/adrianvalentim-mochizuki-abc-formalization.yaml)
keeps the registry's revision and license notes. Its Navigator retrieval is unverified.
The stored rows are adapted into the Navigator schema. See [NOTICE](NOTICE) for attribution.
The licenses of third-party repositories remain specific to each source.
