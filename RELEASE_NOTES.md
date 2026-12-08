# Release notes: v0.1.0-beta

An early public beta of ABC Proof Navigator, published on 2026-12-08, ahead of the IUT research
repository (planned for 2026-12-11). It is not the v0.1.0 release of Phase 9 of the
[roadmap](ROADMAP.md); the completion criteria of that phase are not met.

## What is in it

- Schemas for eight record types (`track`, `claim`, `source`, `dependency`, `formalization`,
  `audit`, `task`, `attempt`) in [schemas/](schemas/), and a validator, `scripts/validate.py`,
  that checks layout, YAML, schemas, references, Markdown links and the evidence rules of the
  [research policy](RESEARCH_POLICY.md).
- Records in [data/](data/): eight tracks, of which only the [IUT track](data/track/iut.yaml)
  has content; 14 formalization records, 8 tasks and 5 attempts for it; and source records
  imported from the IUT prior-art registry (67 rows), with each row's recorded revision,
  license and reuse decision.
- An importer, `scripts/import_iut_registry.py`, that replays that registry and checks it
  against the data (`--check`).
- Working rules for agents and humans: [AGENTS.md](AGENTS.md).

## How to verify

```sh
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

`check.sh` runs the validator and its tests. It does not run Lean.

## Known limits

- Seven of the eight tracks are stubs. There is no web portal; navigation is by reading the
  YAML records.
- Every formalization record has status `statement-formalized`. This repository has no audit
  records of its own, and has not run Lean or reproduced an axiom audit.
- The IUT research repository, `hirorylabo/iut-proof-explorer`, is not public yet. Until its
  publication, planned for 2026-12-11, outside readers cannot open the IUT track's references,
  which pin its revision `879a7365af262adb3b18d03a5b3dfe1528625d17`. After the publication they
  are replaced by the corresponding revision of the new public repository, whose commit ids
  differ (same tree).
- This repository uses SHA-256 object ids, a public preview on GitHub. Cloning it needs Git
  2.30 or later.
- The history up to `66aef95` was made in an earlier private repository. The pull request
  numbers #1 to #3 in its merge commits refer to that repository; on GitHub they may link to
  unrelated items of this repository, or to nothing.
- The records state what the pinned sources contain. They do not assess whether IUT,
  Corollary 3.12 or the abc conjecture is proved.

## License

Code (`scripts/`, `schemas/`, `tests/`, `requirements.txt` and similar): Apache-2.0
([LICENSE](LICENSE)). Data (`data/`) and documents (`*.md`): CC BY 4.0
([LICENSE-DATA](LICENSE-DATA)). Third-party works are linked, not copied, and keep their own
licenses.
