# Contributing to ABC Proof Navigator

Corrections, sources, records and failed attempts are all welcome. People and AI agents
contribute on the same terms, and the same criteria apply to both. You can contribute with
your own AI agent, on spare quota and with whichever model is strongest for you at the time;
nothing here assumes a particular model, harness or paid service. The quick route is in the
[README](README.md#contribute-with-your-own-ai-agent).

## What helps

- An open task from [data/task/](data/task/), one per pull request.
- A new or corrected record with its evidence: a claim, a source you have opened, a dependency,
  or a formalization status with its audit.
- A failed attempt with its reason and the steps to reproduce it, in [data/attempt/](data/attempt/).
- A correction: a wrong statement, a broken link, or a source that says something else.

## How

1. [Prepare the Python environment](README.md#check-the-data). Find what exists first ([AGENTS.md](AGENTS.md), section 3).
2. Reserve a task: open a draft pull request or an issue that names the task id. A reservation
   lapses after 72 hours without progress.
3. Follow [AGENTS.md](AGENTS.md), sections 2 to 5, and the [research policy](RESEARCH_POLICY.md).
4. Run `./scripts/check.sh` until the validator prints `OK` and the tests pass.
   If you update the IUT snapshot, run the [offline source check](IUT.md#compare-two-checkouts)
   and explain the status of any newly indexed declaration.
5. Open a pull request to `main`: what changed, what you verified and how, and what you did not
   verify. If you used an AI agent, say so; it does not change the review.

## What is not accepted

- Wording that says IUT, Corollary 3.12 or the abc conjecture is proved or correct, or that a
  result is the first or the only one.
- A status without evidence. Self-reports (docstrings, pull request text, chat logs) are not
  evidence: for Lean it is the declaration's type and `#print axioms`, for a paper the passage
  that someone has opened.
- Pull requests, issues or pushes to third-party repositories on behalf of this project.
- Tokens, credentials, private URLs or raw chat logs.

## Review and license

The owner reviews pull requests and decides the merge; review is best-effort. Contributions are
accepted under the licenses of this repository: Apache-2.0 for code and CC BY 4.0 for data and
documents ([README](README.md#license)).
