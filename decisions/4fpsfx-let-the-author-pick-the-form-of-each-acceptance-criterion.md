---
id: "4fpsfx"
title: Let the author pick the form of each acceptance criterion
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
  - plugins/pm/skills/groom/SKILL.md
supersedes: []
superseded_by: []
derived_from:
  - pm ticket-shape working session, 2026-11-28 to 2026-11-29
informed_by: []
---

# 4fpsfx — Let the author pick the form of each acceptance criterion

## Decision

A ticket's `## Acceptance criteria` holds one criterion per top-level bullet, and the author picks the form of each: a plain statement, an EARS sentence, or Given / When / Then with When nested under Given and Then under When. One ticket may mix forms, and the grooming audit never checks which form was used.

## Scope

- Binds: the `## Acceptance criteria` slot in `plugins/pm/references/issue-body.md` and what the `pm:groom` Ticket drift bucket does and does not report.
- Does not bind: a project description's `## Done when`, which keeps its name and its plain bullets.
- Does not bind: a spec-flow contract's *Done when*. (spec-flow was retired on 2026-11-29, ndr:1djvnp, so no such contracts are written now.)

## Commitments

- The audit can confirm the section exists at Todo or later. It cannot confirm a criterion is well-formed.
- The heading on a ticket is `## Acceptance criteria`; `## Done when` on a ticket marks the old shape.
- Consumers that read readiness from a ticket, such as `em`, accept both headings as the same slot.
- A runnable check is added after a colon where one exists, and is never required.

## Revisit if

- A comparison of these forms is published for agent or human readers.
- Mixed forms in one ticket prove hard to read at grooming.
- Criteria written as plain statements keep leaving out the starting state that mattered.

## Context

- The previous slot was `## Done when`, plain bullets only.
- A plain bullet often omits the starting state a result depends on.
- A research pass found no head-to-head comparison of Given / When / Then, EARS and plain checklists, for people or for agents.
- For agents, one pilot found Given / When / Then 6.8% worse than prose, and one test-generation case found it much better with extra instructions mixed in. EARS has one case study of 36 safety requirements and no agent study.
- Agent guidance from several coding-agent vendors and from the tracker's own vendor uses the term "acceptance criteria".
- Applying Given / When / Then or EARS to every criterion pads unconditional facts, chores and docs.
- A single-line shape that blended the three forms was drafted and turned down by the user.
- Three bare Given / When / Then lines beside bullets read as mixed formatting, and the tracker may run bare lines together.

## Why

No form has measured support over the others, so there is nothing to justify forcing one. Each fits a different criterion: a plain statement for an unconditional result, Given / When / Then when the starting state matters, EARS when one trigger must give one response. Forcing either structured form everywhere adds length to criteria that have no precondition or trigger.

The cost is that the audit cannot check form. That was accepted knowingly: what the studies do support is that requirement-style content matters, and a form rule checks shape, not content.

Making every criterion a top-level bullet, with the Given / When / Then parts nested, keeps the section uniform to scan while leaving the forms distinct.

The heading uses the term agents and their vendors already use. The project description keeps `## Done when` because it states the end of a bounded outcome, a different job from accepting one unit of work.

## Alternatives

- **Plain bullets only** — rejected: it relies on the author remembering to write the precondition into the bullet.
- **Given / When / Then only, or EARS only** — rejected: too rigid for criteria with no precondition or trigger.
- **One blended line shape** — rejected: turned down by the user as a format of its own that is none of the three.
- **One form per ticket** — rejected: it forces a scenario onto criteria that have no precondition.
- **Keep the heading `## Done when`** — rejected: narrowly; it matched the project description, but "acceptance criteria" is the term the executing reader's own guidance uses.
