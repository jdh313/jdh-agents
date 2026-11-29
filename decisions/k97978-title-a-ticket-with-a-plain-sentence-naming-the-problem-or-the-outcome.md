---
id: "k97978"
title: Title a ticket with a plain sentence naming the problem or the outcome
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

# k97978 — Title a ticket with a plain sentence naming the problem or the outcome

## Decision

A ticket's title is one plain sentence with no prefix. On a defect it states what goes wrong; on any other ticket it states the outcome. It never names the mechanism of the fix, and it names the tool or component inside the sentence when a reader would otherwise need a label to place it.

## Scope

- Binds: titles composed by `pm:author`, `pm:breakdown`, `pm:chart` and `pm:lead`, and the title-prefix finding in the `pm:groom` Ticket drift bucket.
- Does not bind: project names, which stay noun phrases in title case per `project-description.md`.
- Does not bind: the user-level `linear` skill, which still describes noun-phrase titles and is outside this repo's `pm` plugin. (`spec-flow:capture` was also excluded until spec-flow was retired on 2026-11-29, ndr:1djvnp.)

## Commitments

- The title and the aim form a pair: on a defect the title is what is wrong and the aim is the same thing fixed.
- Renaming a ticket changes the branch name the tracker suggests for it.

## Revisit if

- Titles without a prefix prove hard to scan or filter in a list of mixed areas.
- The tracker starts showing labels everywhere a title is shown.

## Context

- The previous rule was `Area: noun-phrase` or a bare noun phrase, deferring to the user-level `linear` skill.
- Titles in the workspace had already drifted to an area prefix followed by an imperative naming the planned change.
- A title that named the planned change repeated the first line of the ticket's approach, and the aim then said the same thing again.
- A person at grooming reads the title and the first line and decides in about ten seconds.
- Labels are not always shown in search results or in the prompt an agent receives.
- No study measured title form. In one study of agent-authored pull requests, titles of up to 20 words did better; in an ablation whose baseline was 100% solved by construction, removing the title cost 10 to 27 points.

## Why

The title is half of what the skim reader sees. When it restated the planned change, the skim reader got the mechanism twice and the cost not at all. A title that states the problem, paired with an aim that states the fixed state, gives cost and outcome in two lines.

A title that names the mechanism also has to be rewritten when the approach changes, and nothing prompts anyone to do that. A title that states the problem stays true until the ticket closes.

The prefix did a label's job. Dropping it and naming the subject inside the sentence keeps the title readable where the label is not shown.

## Alternatives

- **Keep `Area: noun-phrase`** — rejected: the rule was not being followed, and a noun phrase cannot state what goes wrong.
- **Plain sentence with an optional area prefix** — rejected: the subject can be named inside the sentence, and an optional prefix leaves the audit nothing to check.
- **Title names the change to make** — rejected: it duplicates the approach and goes stale when the approach changes.
