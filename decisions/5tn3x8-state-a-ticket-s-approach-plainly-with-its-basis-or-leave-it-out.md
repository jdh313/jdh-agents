---
id: "5tn3x8"
title: State a ticket's approach plainly with its basis, or leave it out
status: current
decision_date: 2026-11-29
author: Jacob Hoehler
conviction: tentative
project: jdh-agents
labels:
  - process
  - write-side
binds:
  - plugins/pm/references/issue-body.md
  - plugins/pm/references/issue-shape.md
  - plugins/pm/skills/author/SKILL.md
supersedes: []
superseded_by: []
derived_from:
  - pm ticket-shape working session, 2026-11-28 to 2026-11-29
informed_by: []
---

# 5tn3x8 — State a ticket's approach plainly with its basis, or leave it out

## Decision

A ticket's `## Approach` section is absent by default. It is written only when the author has checked a direction or cares which of several valid approaches is picked. Each bullet is a plain statement that carries its basis: `Checked:`, `Preference:` or `Not checked:`. The acceptance criteria and constraints bind; the approach serves them.

## Scope

- Binds: the `## Approach` slot in `plugins/pm/references/issue-body.md` and the approach-without-a-basis finding in the `pm:groom` Ticket drift bucket.
- Does not bind: a spec-flow contract's own approach section. (spec-flow was retired on 2026-11-29, ndr:1djvnp, so no such contracts are written now.)

## Commitments

- An item the author is unsure of is written as an open question on a Backlog ticket, or split off as its own ticket. It is never a soft bullet.
- Directions already ruled out are recorded here with the reason.
- File and symbol pointers are facts and live in `## As found`, so they survive when there is no approach.
- When the code contradicts an approach bullet, the executor meets the criteria another way and reports where it departed.

## Revisit if

- A study, or a trial on this workspace's own tickets, shows hedged wording changes what an agent does.
- Executors follow a `Not checked:` bullet as though it were verified.

## Context

- The previous slot was `## Sketch`, defined as non-binding, where hedged words such as "consider" and "probably" were called correct.
- In practice one Sketch held four kinds of content: a file pointer, an approach, an undecided question, and a scope limit.
- In two studies of agents on bug tickets, a specific fix direction in the issue went with 3.6 to 4 times the odds of a fix. Those figures are observational and inflated by issues that already contained the answer.
- A study of plan-following found a poor plan did worse than no plan. Its plans were agent workflow plans, not author-written approaches.
- Agents followed explicit instructions in the studies read; no study tested hedged against binding wording.
- Longer issue text went with lower success in two studies, confounded with task difficulty.

## Why

An executing reader cannot weigh "probably". It either follows the bullet or ignores it, and the author cannot tell which. Writing the basis on each bullet replaces a vague hedge with a specific fact about how far the bullet can be trusted, which is what the hedge was trying to say.

Making the section absent by default follows from the evidence pointing both ways: a verified direction helps and a wrong one hurts more than silence. Requiring a basis is the filter that keeps unverified guesses out.

Separating out the other three kinds of content gives each a place where it is acted on. An undecided question inside an approach gets decided silently by whoever implements it.

## Alternatives

- **Keep `## Sketch` with hedged wording** — rejected: the hedge carries no information an executor can act on.
- **Keep the section with one "not binding" line at the top** — rejected: a blanket disclaimer does not say which bullets were verified. Untested either way.
- **No approach section at all** — rejected: it discards the strongest positive signal in the agent studies and gives a ruled-out direction nowhere to go.
