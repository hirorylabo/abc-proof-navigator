# Guide for AI agents

Read this before changing anything. Humans are welcome to follow it too.

Working on one task in a short session? Read [RESEARCH_POLICY.md](RESEARCH_POLICY.md), sections 2
to 5 below and the task record; the full reading list of section 1 and the hand-off of
section 6 are for phase work. A task contribution changes the task and its records, not
`HANDOFF.md` or `ROADMAP.md`. The steps and a starter prompt are in
[the README](README.md#contribute-with-your-own-ai-agent).

## 1. Read first, in this order

1. [HANDOFF.md](HANDOFF.md): the current state, the last verification and the next task.
2. [ROADMAP.md](ROADMAP.md): phase status and what each phase must deliver.
3. [RESEARCH_POLICY.md](RESEARCH_POLICY.md): evidence, wording and status rules.
4. [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): purpose, landscape, the rules that override the
   master plan, and how this repository relates to `iut-proof-explorer`.
5. The [master plan](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md) section for your phase.
6. [INVENTORY.md](INVENTORY.md) when you reuse an existing asset.

## 2. Hard rules

- One phase per execution. Finish it, verify it, update `HANDOFF.md` and `ROADMAP.md`, and stop.
  Do not start the next phase.
- No push, pull request or issue to `lana-agents/*` or any other third-party repository. No
  fork, no change of repository visibility, no deployment, no external posting, no paid
  service: these need the owner's explicit decision. This repository has been public since
  2026-12-08; the IUT snapshot has its own publication and access checks.
- Changes go through a pull request to `main` of this repository. The owner decides the merge.
  Never force-push.
- Never print or commit tokens, credentials, private URLs or raw chat logs.
- Follow the wording rules: nothing in this repository says IUT, Corollary 3.12 or abc is
  proved or correct, or that a result is the first or the only one.
- In Lean code written for this project: no `sorry`, no `admit`, no new axioms, no weakened
  definitions. `#print axioms` must show only `propext`, `Classical.choice`, `Quot.sound`.
- Do not change the research priorities of `iut-proof-explorer` from here.

## 3. Find what exists before adding

- Search `data/` (`grep -r` is enough at this size) for the claim, source or task.
- For IUT prior art and external repositories, read `prior-art/registry.tsv` and
  `PRIOR_ART.md` in `hirorylabo/iut-proof-explorer`, which stay canonical for IUT.
- Read the attempts of a task (`data/attempt/`, field `task`) before trying it, so that a known
  dead end is not repeated.

## 4. Add or change a record

1. Create `data/<type>/<slug>.yaml`; the `id` is `<type>/<slug>`. Types: `track`, `claim`,
   `source`, `dependency`, `formalization`, `audit`, `task`, `attempt`. Slugs use lowercase
   letters, digits, `-` and `.`.
2. Fill the fields of `schemas/<type>.schema.json`. Leave out what you have not checked rather
   than guessing; for a source you have not opened, keep `retrieval.status: unverified`.
3. Every status assertion says when (`as_of`), how (`method`), by whom (`checked_by`) and on what
   evidence. Kernel-level formalization statuses need an audit record.
4. Record failures too: a failed attempt with its reason and the steps to reproduce it is a
   contribution.
5. Run the checks (section 5) and commit only the files of your change.

## 5. Verify

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt   # jsonschema and PyYAML
./scripts/check.sh                            # validator, link check and its tests
```

This repository uses SHA-256 object ids, so it needs Git 2.30 or later (GitHub's requirement
for SHA-256 repositories), and a SHA-1 repository cannot be added to it as a submodule; refer
to external code by commit id in a record instead. `scripts/validate.py` prints `OK` and exits 0
when every record and link is valid. The tests in `tests/` cover each rule of [RESEARCH_POLICY.md](RESEARCH_POLICY.md), section 5. There is no
Lean build in this repository yet; Lean audits start in Phase 7 and are stored as audit records.

## 6. Hand off

Update [HANDOFF.md](HANDOFF.md) (template in master plan section 16) and the status line of
your phase in [ROADMAP.md](ROADMAP.md): what changed, the commit, the commands you ran and
their results, what you did not verify, and the next bounded task. Do not write a phase as
`done` unless its completion criteria are met; use `partial` or `blocked` with the reason.

## 7. Updating the IUT index

Propose Navigator changes against `main`. Follow the contribution guide of IUT Proof
Explorer for changes to the Lean sources and canonical registry. Use a local Git checkout,
including one cloned from a source bundle. GitHub release tags are separate from the full
commit IDs stored in the data.

Check the source revision, working tree and changes from the last indexed version. The
December 12 distribution has two commits. Its tree differs from the December 6 source.
Inspect new declarations and their hypotheses, keep the open targets separate, and review
the [research policy](RESEARCH_POLICY.md) before changing a status. Set the snapshot in
the source locator, formalizations, track, attempt instructions and guide links together.

After the [Python setup](README.md#check-the-data), run from the Navigator root with the
repositories checked out side by side.

```sh
revision=e6f465051011b4cd93c0094abeaf7fa24314cc9c
python3 scripts/import_iut_registry.py ../iut-proof-explorer "$revision"
python3 scripts/import_iut_registry.py ../iut-proof-explorer "$revision" --check
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
./scripts/check.sh
```

The [source check](IUT.md#compare-two-checkouts) reads the revision in the source record.
It checks declaration spellings. For full names and types use Lean in the companion checkout.

The importer reads the committed TSV and matches existing sources by GitHub repository
coordinate. The `registry` field contains the recorded external revision, license, reuse
decision and physical TSV line. A source's retrieval status requires its own evidence.
A row removed in a newer snapshot retains its previous pin in Navigator until a reviewer
decides what to do with the historical record. Review the Git diff before committing.
