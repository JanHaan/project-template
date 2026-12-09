# Project template

A starting point for a software product developed by one maintainer and
any number of coding agents and contributors. It carries a development
process, not a technology: the records that say what the product is and
what is left to do, the rules for who decides what, and small tools that
hold both mechanically. It is built for many sessions working at once,
none of which remembers the last.

> TEMPLATE: replace this file's text with the product's own: what it is, how to install and use it, and where to read more.

## What is in it

| path | what it is |
|---|---|
| [`AGENTS.md`](AGENTS.md) | the guide every agent reads first; `CLAUDE.md` is a symlink to it |
| [`docs/process.md`](docs/process.md) | the process: records, authority, the loop, the gate, batches, questions, the register, and when to adopt each part |
| [`docs/environments.md`](docs/environments.md) | how to get going under Claude Code, Codex, Paseo or another harness |
| [`ROADMAP.md`](ROADMAP.md) | the sole list of open work, and the forms of an item, a register row and a question |
| [`roadmap/`](roadmap/register.md) | the register rows, the maintainer's questions and the inputs decisions cite |
| [`SPEC.md`](SPEC.md) | the normative statement of what the product does |
| [`docs/decisions/`](docs/decisions.md) | every rule that was a choice, with its alternative and what pins it |
| [`docs/capabilities.md`](docs/capabilities.md) | the derived inventory of what the product does today |
| [`handoff.md`](handoff.md) | orientation for a fresh reader or session |
| `check.py` | every cheap textual invariant of those documents |
| `scripts/item.py` | carries an item from its start to main and keeps its state on disk |
| `scripts/next_id.py` | gives out decision, row and question numbers |
| `scripts/template.py` | makes a fresh clone the project's own, and merges the template's later changes |
| `scripts/sharedstate.py` | the token, the numbers and each item's state as refs on the remote, shared between clones |
| `scripts/manager.py` | the roadmap manager's generations, ledger, handoffs and wait, kept outside any session |
| `scripts/session_hook.py`, `.claude/settings.json`, `.codex/hooks.json` | tells a starting, resumed or cleared session where it stands |
| `scripts/tests/` | controls for each refusal, and the tools run through real clones |
| [`.agents/skills/change/`](.agents/skills/change/SKILL.md) | the skill that orders an item's steps, and the report form |
| [`.agents/skills/roadmap-manager/`](.agents/skills/roadmap-manager/SKILL.md) | the skill for the session that runs the roadmap, and the handoff form; both skills are aliased for Claude Code under `.claude/skills/` |
| `process.toml`, `process.local.toml.example` | the settings: the gate's commands, batches or not, the register's cap, which changes need a review, the model tier and effort of each role; the host's own models and launch commands go in the untracked local file |
| `flake.nix`, `.github/workflows/gate.yml` | the pinned environment and the gate as CI runs it |

## The process in one paragraph

`SPEC.md` decides what the product does and `ROADMAP.md` is the only list
of open work. Work is an item with exit evidence stated before it starts.
`item.py start` gives the item a worktree, a branch, reserved numbers and
a brief, and one fresh agent carries it. The agent decides everything
inside the item, records each choice as a decision with its alternative,
files what outlives the item in a capped register, and puts what only the
maintainer can decide into a question file that states the default it
carries on with. The item closes on its own branch; a gate runs once on
the candidate and is recorded against its exact tree; promotion
fast-forwards main to that tree, one candidate at a time, after a review
by another model where the settings ask for one. Every agent
ends with a report whose claims name evidence a reader can check.

## Starting a project from it

In an empty directory, give an agent this:

> Clone TEMPLATE-URL into this directory and run
> `python3 scripts/template.py init "NAME"` in it. Then read `AGENTS.md`
> and `docs/environments.md`, and start the roadmap's first item:
> `python3 scripts/item.py start R1.10`.

By hand it is the same three steps:

```sh
git clone TEMPLATE-URL . && python3 scripts/template.py init "NAME"
git remote add origin PROJECT-URL && git push -u origin main
python3 scripts/item.py start R1.10
```

`init` keeps the clone's history and renames its remote to `template`,
so the project and the template share an ancestor and
`python3 scripts/template.py update` can later merge the template's
changes into whatever the project has tuned. The tools need Python 3.11
or later and Git; `nix develop` provides both.

The roadmap's first phase is the instantiation: its two items name the
product, begin its documents and put its build and tests into the gate.
`python3 check.py` notes each part still marked `TEMPLATE:`. The first
question under `roadmap/questions/` is the maintainer's to answer:
whether to start with batches. Keep the process's own tests in the gate;
they are the controls that show each rule still refuses what it should.

## What it does not have

A gate on hosts the agents' machine lacks, selection of checks by changed
paths, and reuse of a pass by document-only commits. Each is machinery
with its own failure modes and belongs in a project only once it meets
the cost it answers. The decisions under `docs/decisions/` record where
the template chose the simpler form, and the register rows say what the
missing parts would need.
