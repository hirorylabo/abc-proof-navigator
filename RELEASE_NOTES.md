# Release notes: v0.1.0-beta

An early public beta of ABC Proof Navigator. It is not the v0.1.0 release of Phase 9 of the
[roadmap](ROADMAP.md); the completion criteria of that phase are not met. The planned
publication date is 2026-12-10.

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
- The IUT research pin in `data/` points at a revision of the research repository from before
  its public release. At publication it is replaced by the corresponding revision of the new
  public `iut-proof-explorer` repository, whose commit ids differ (same tree).
- The records state what the pinned sources contain. They do not assess whether IUT,
  Corollary 3.12 or the abc conjecture is proved.

## License

Code (`scripts/`, `schemas/`, `tests/`, `requirements.txt` and similar): Apache-2.0
([LICENSE](LICENSE)). Data (`data/`) and documents (`*.md`): CC BY 4.0
([LICENSE-DATA](LICENSE-DATA)). Third-party works are linked, not copied, and keep their own
licenses.
