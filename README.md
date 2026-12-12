# ABC Proof Navigator

[日本語](README.ja.md) · [Research records](data/) · [Open tasks](data/task/) · [Contribute with an AI agent](#contribute-with-your-own-ai-agent) · [Release notes](RELEASE_NOTES.md)

**One conjecture. Many paths.** Follow a claim about the abc conjecture to its source, the hypotheses it uses, the Lean statement if one exists, and the work still open. Each record links to the evidence behind its status.

Start with the [constant-bound formulation](data/claim/abc-conjecture.yaml) and the [finite-exceptional-set formulation](data/claim/abc-finiteness.yaml). The index keeps them separate. In the IUT track, [the conditional implication](data/dependency/iut-variant-implies-abc-finiteness.yaml) assumes a variant of Corollary 3.12 and leads to the finiteness formulation. The premise remains open. This project makes no claim to have settled abc or verified IUT.

## Explore the eight tracks

**December 12 beta snapshot.** Seven tracks contain research records. Track B has a scope description pending review. H covers tools and verification across the mathematical tracks.

| Track | Read a record | Investigate |
|---|---|---|
| [A · IUT / LANA](data/track/iut.yaml) | [Two log-volume gaps](IUT.md) | [Transport the local action to each factor](data/task/iut-p8.yaml) |
| [B · Joshi / Arithmetic Teichmüller Spaces](data/track/joshi-ats.yaml) | Scope only | [Review in progress](https://github.com/hirorylabo/abc-proof-navigator/pull/2) |
| [C · Pasten / Shimura curves](data/track/pasten.yaml) | [Bounds under extra conditions](data/claim/pasten-invent-subexp-abc.yaml) | [Check effectivity in the preprint](data/task/pasten-p1.yaml) |
| [D · Transcendence theory](data/track/transcendence.yaml) | [Stewart–Yu bound](data/claim/stewart-yu-2001.yaml) | [Inspect Zhang's Lean formalization](data/task/zhang-subexp-audit.yaml) |
| [E · Analytic number theory](data/track/analytic.yaml) | [Counting exceptional triples](data/claim/bclt-exceptional-set.yaml) | [Locate the version checked in Lean](data/task/bclt-lean-check.yaml) |
| [F · Diophantine geometry](data/track/vojta.yaml) | [Vojta's conjecture](data/claim/vojta-truncated-conjecture.yaml) | [Trace the deduction on the projective line](data/task/vojta-p1.yaml) |
| [G · Function field analogues](data/track/function-field.yaml) | [Mason–Stothers for polynomials](data/claim/mason-stothers.yaml) | [Inspect Mathlib's Polynomial.abc](data/task/mathlib-polynomial-abc-audit.yaml) |
| [H · AI-assisted formal mathematics](data/track/ai-formalization.yaml) | [Formal statements](data/formalization/) | [Review a past attempt before starting](data/attempt/) |

There are **32 claims, 94 sources, 6 dependencies, 19 formalization records, 13 open tasks and 5 recorded attempts**. Of the sources, 77 await direct verification. A registry entry preserves another project's review history. Navigator records its own retrieval separately.

All formalizations are indexed at `statement-formalized`. That label covers both theorem statements and open propositions. Navigator has **zero independent audit records**. Read the [evidence policy](RESEARCH_POLICY.md) before interpreting a status. This independent project has no affiliation with LANA or the authors it indexes.

## Check the data

The [YAML records](data/) and [schemas](schemas/) work locally. No Lean installation or hosted portal is required. From the source directory, run the following with Python 3.13 and a POSIX shell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
./scripts/check.sh
```

This checks the records, evidence rules, local links and tests. External sources require separate review. For the optional offline comparison with the pinned [IUT Proof Explorer snapshot](https://github.com/hirorylabo/iut-proof-explorer/tree/e6f465051011b4cd93c0094abeaf7fa24314cc9c), see [the IUT guide](IUT.md#compare-two-checkouts). Navigator uses SHA-256 Git objects. Use Git 2.30 or later to clone it, or unpack the source archive.

## Contribute with your own AI agent

Each open task in [data/task/](data/task/) is sized for one session: it names its targets,
when it is done (`done_when`) and how to verify it (`verify`). The checks are plain Python and
run in seconds, so any agent, harness or model can take part; nothing here assumes a
particular model or a paid service.

1. Pick a task whose `state` is `open`, and read its attempts in [data/attempt/](data/attempt/)
   so that a known dead end is not repeated.
2. Reserve it: open a draft pull request or an issue that names the task id. A reservation
   lapses after 72 hours without progress.
3. Give your agent the starter prompt below, or follow [AGENTS.md](AGENTS.md) yourself.
4. Run `./scripts/check.sh` and open a pull request to `main` that says what you verified and
   what you did not. A failed attempt with its reason is a contribution too.

What is accepted, and what is not, is in [CONTRIBUTING.md](CONTRIBUTING.md). Lean work on IUT
itself goes to the IUT research repository (see [Related repositories](#related-repositories)),
which has its own claim process.

<details>
<summary>Optional starter prompt for a coding agent</summary>

```text
You are contributing to ABC Proof Navigator, a research map of the approaches to the abc
conjecture, kept as YAML records with a validator. Your goal for this session is ONE task
from data/task/, or ONE new or corrected record with its evidence.

1. Read AGENTS.md and RESEARCH_POLICY.md first and follow them. Pick one task whose state is
   open. Read the records it targets and its attempts in data/attempt/, so that you do not
   repeat a known dead end.
2. Check the open pull requests and issues for the task id. If none holds it, open (or ask
   your operator to open) a draft pull request or an issue that names it. A reservation
   lapses after 72 hours without progress.
3. Record only what you checked. A source you have not opened keeps
   retrieval.status: unverified. Every status says when, how, by whom and on what evidence.
   For Lean, the evidence is the declaration's type and #print axioms, not a docstring or a
   report. Never write that IUT, Corollary 3.12 or the abc conjecture is proved or correct,
   or that a result is the first or the only one.
4. Edit or add records as data/<type>/<slug>.yaml following schemas/. Run
   python3 -m pip install -r requirements.txt once, then ./scripts/check.sh until it
   prints OK.
5. If the task turns out to be blocked or mistaken, add data/attempt/<slug>.yaml with the
   reason and the steps to reproduce. That counts as a result.
6. Open a pull request to main. If the task's done_when is met, set its state to done in
   the same pull request. Say what you changed, what you verified and how, and what you did
   not verify. Do not edit HANDOFF.md or ROADMAP.md for a single task.
```

</details>

## Documents

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): purpose, landscape, repository architecture, and
  the project rules that override the master plan
- [RESEARCH_POLICY.md](RESEARCH_POLICY.md): evidence, wording and status rules
- [AGENTS.md](AGENTS.md): how agents, and humans, work here
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute one task, and what is accepted
- [ROADMAP.md](ROADMAP.md) and [HANDOFF.md](HANDOFF.md): phase status and the next step
- [INVENTORY.md](INVENTORY.md): existing assets, licenses and what may be published
- [ABC_PROOF_NAVIGATOR_MASTER_PLAN.md](ABC_PROOF_NAVIGATOR_MASTER_PLAN.md): the master plan, as
  written by the project owner

## Related repositories

[The IUT guide](IUT.md) links to the companion Lean repository and its [LANA baseline](https://github.com/lana-agents/iut/tree/b4a9966ffe09b5019b57e05b2497972b22799e4a). The [Navigator inventory](INVENTORY.md) records provenance.

## License

| Part | License |
|---|---|
| Code: `scripts/`, `schemas/`, `tests/`, `requirements.txt` and similar | [Apache-2.0](LICENSE) |
| Data: `data/`, and documents: `*.md` | [CC BY 4.0](LICENSE-DATA) |

Third-party works retain their own licenses. See [attribution](NOTICE). To cite this project, see
[CITATION.cff](CITATION.cff).
