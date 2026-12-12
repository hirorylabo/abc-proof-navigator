# ABC Proof Navigator release notes

## v0.1.0-beta.2 · December 12 source snapshot

[English](README.md) · [日本語](README.md#日本語) · [Explore the IUT example](IUT.md)

This candidate pairs the updated research map with the [IUT Proof Explorer distribution](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c). The December 12 date identifies the source snapshot. Publication is a separate step.

- Browse eight tracks from the English or Japanese section of the README. A and C–H have records. The Joshi / Arithmetic Teichmüller Spaces track still has a scope description pending review.
- Compare the two gap theorems with the open target for the image of `Ism`. The map now distinguishes the step 3 linearity theorem from the step 4 transport question and the open gap statement.
- Follow 17 IUT formalization records and 5 historical attempts to the standalone distribution. The IUT prior-art registry contributes 68 rows. Its source revisions, license annotations and reuse decisions are preserved.
- Use the [offline cross-check](IUT.md#compare-two-checkouts) to compare the index with the IUT Git objects. The two projects have different Git object formats.

### Scope and checks

The snapshot has 32 claims, 94 sources, 6 dependencies, 19 formalization records, 13 open tasks and 5 attempts. Direct retrieval remains unverified for 77 sources. The index has no audit records. All formalization statuses stay at `statement-formalized`, including the two open targets. The implication from a variant of Corollary 3.12 to the finiteness formulation of abc requires its premise.

[Run the checks](README.md#check-the-data) for YAML, schema constraints, evidence rules, local links and tests. No web portal or Lean build is part of Navigator. The [roadmap](ROADMAP.md) tracks the later v0.1.0 release separately.

## v0.1.0-beta · December 8, 2026

The [original public prerelease](https://github.com/hirorylabo/abc-proof-navigator/releases/tag/v0.1.0-beta) introduced the schemas, validator, registry importer and IUT index with 14 formalizations, 8 tasks, 5 attempts and 67 imported rows. Seven tracks were stubs at that tag. Tracks C–H were seeded in [PR #3](https://github.com/hirorylabo/abc-proof-navigator/pull/3) after the tag. [PR #5](https://github.com/hirorylabo/abc-proof-navigator/pull/5) added contribution instructions for AI agents.

Historical pull request numbers through commit `66aef95` refer to an earlier repository. The original release and its citation date remain in that tag.

## License and attribution

[Apache-2.0](LICENSE) covers code, including schemas and tests. [CC BY 4.0](LICENSE-DATA) covers research records and documents. External works retain their own licenses. See [NOTICE](NOTICE), [citation metadata](CITATION.cff) and the [inventory](INVENTORY.md).
