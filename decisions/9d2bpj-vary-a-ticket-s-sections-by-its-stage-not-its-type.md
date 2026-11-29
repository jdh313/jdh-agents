---
id: "9d2bpj"
title: Vary a ticket's sections by its stage, not its type
status: current
decision_date: 2026-11-29
author: Jacob Hoehler
conviction: tentative
project: jdh-agents
labels:
  - process
  - scope
binds:
  - plugins/pm/references/issue-body.md
  - plugins/pm/references/issue-shape.md
  - plugins/pm/skills/groom/SKILL.md
supersedes: []
superseded_by: []
derived_from:
  - pm ticket-shape working session, 2026-11-28 to 2026-11-29
informed_by:
  - 8zarkg
---

# 9d2bpj — Vary a ticket's sections by its stage, not its type

## Decision

Every ticket type uses one set of body sections, and which sections are expected depends on the ticket's status. A Backlog ticket needs a title and an aim and may carry `## Open questions`. From Todo onward, `## Acceptance criteria` is expected and `## Open questions` must be gone. Type changes only what each section contains.

## Scope

- Binds: the ticket text spec in `plugins/pm/references/issue-body.md`, its audit in `issue-shape.md`, and the `pm:groom` Ticket drift bucket.
- Does not bind: a breakdown parent's `## Not yet specified` or a `chart:map` ticket's map sections, which their own skills define.
- Does not bind: project descriptions, which `project-description.md` governs.

## Commitments

- A new ticket type gets a row of fill guidance. It gets a new section only when no existing section can hold what it carries.
- Moving a ticket to Todo means each open question was answered into another section or split off as a ticket that blocks it.
- The grooming audit checks only the title and the aim on a Backlog ticket.

## Revisit if

- A `Spike` or `Decision` ticket's `## As found` reads wrong to a person or misleads an agent. Then split question tickets into their own section set.
- An executing agent starts picking up Backlog tickets.

## Context

- A ticket has two kinds of reader: a person who reads the title and first line, at grooming or weeks later, and an agent or person who executes it cold, reads the whole body, and cannot ask the author.
- A Backlog ticket is read only by the first kind. Execution starts at Todo.
- The tracker has seven type labels: Bug, Feature, Improvement, Docs, Chore, Decision, Spike.
- A ticket can change type in flight, such as a Decision that turns out to need a Spike first.
- On a Spike, the section that describes the system before the work holds "why the unknown blocks something", which is a loose fit for that section.
- The research gathered for this change found no comparison of per-type sections against shared ones. The agent studies it covered were almost all bug tickets.
- In those studies, agents asked about a missing detail at rates from 0% to 81% depending on the model, and asking did not track whether a question was needed.

## Why

Status is what changes who reads the ticket, so status is what should change what the ticket must contain. Before Todo there is no executor, and demanding executor-grade content there makes people write filler. At Todo the executor arrives and cannot ask, so the criteria must exist and no known gap can be left open.

Type does not change the reader. One layout gives the grooming audit one thing to check and gives an agent one thing to learn, and a ticket that changes type is refilled where a per-type layout would force a restructure.

## Alternatives

- **A second section set for Spike and Decision tickets** — deferred: it fixes the loose fit of `## As found` on a question ticket, at the cost of two layouts to audit and a rule for tickets that cross between them. Held behind the first Revisit condition.
- **A section set per type** — rejected: seven layouts, and the per-type fill table already gives each bug-report element a named section.
- **The same obligations at every status** — rejected: a Backlog ticket has no executor to serve.
