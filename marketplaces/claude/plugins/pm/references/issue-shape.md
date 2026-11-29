# Issue shape

What a well-formed ticket carries **around** its body: the fields that must be
set for it to be workable. Source of truth for the Missing-fields bucket in
`pm:groom`.

The title and the body are `issue-body.md`. Defers to the user-level `linear` skill, when installed, for
label values, priority semantics, and status flow.

## Required fields

A ticket is "well-formed" when it has all six, with #2 met by a repo or area label when the ticket has no project:

1. **Title** — one plain sentence with no prefix, per `issue-body.md`: the problem on a `Bug`, the outcome otherwise
2. **Project** — set only when the project picker in `layer-policy.md` returns one; otherwise the ticket carries a repo or area label instead (`ndr:81zdt0`)
3. **Priority** — set to one of `urgent` / `high` / `medium` / `low`; not `None`
4. **Surface label** — exactly one of `pipeline`, `backend`, `frontend`, `infra`, `database`
5. **Type label** — exactly one of `Bug`, `Feature`, `Improvement`, `Docs`, `Chore`, `Decision`, `Spike`
6. **Body** — conforming to `issue-body.md`

A ticket missing any of #3–5 lands in `pm:groom`'s Missing-fields bucket. A
missing project is not a missing field; a ticket with neither a project nor a
repo or area label is **unhomed** and lands there too. A ticket whose title or
body departs from `issue-body.md` (#1, #6) lands in the Ticket-drift bucket.

## What the text check covers

`issue-body.md` defines the slots. Most are present only when they have
something to say, so the audit covers what a reader can check without judging
the content. Any finding puts the ticket in `pm:groom`'s **Ticket drift**
bucket, and the row names each one.

Checked on every open ticket, Backlog included:

- **Title prefix** — the title starts with an `Area:` prefix, a
  conventional-commit prefix, or a `D#` marker.
- **No aim** — the body's first non-empty line is a heading, or the body is
  empty.

Checked only at status `Todo` or beyond:

- **Retired heading** — the body carries `## Why now`, `## Sketch`,
  `## Done when` or `## Context`. The ticket is in the old shape; the row says
  so, and nothing else is reported as missing on it.
- **Unknown heading** — a `##` heading `issue-body.md` does not define. A
  breakdown parent's `## Not yet specified` and a `chart:map` ticket's map
  sections are defined by their own skills and are exempt.
- **No acceptance criteria** — no `## Acceptance criteria` section. The
  heading spelling is literal. A ticket in the old shape that has
  `## Done when` is reported as old shape, not as missing criteria.
- **Open questions** — an `## Open questions` section is still present. Each
  question should have been answered into another slot or split off as a
  blocking ticket before the ticket left Backlog.
- **Approach without a basis** — an `## Approach` bullet that carries none of
  `Checked:`, `Preference:` or `Not checked:`.

Not checked: which of the three forms an acceptance criterion takes, whether a
criterion is observable, and whether `## As found`, `## Constraints` or
`## Approach` should have been written. Those are judgment. A Backlog ticket
needs only a title and an aim, so nothing else about it is checked.

**This is a review prompt, not a gate.** `pm:groom` proposes; a human applies.
A ticket that cannot state its acceptance criteria is usually one whose scope
is not yet settled — that is a finding worth surfacing, not a lint failure to
block on.

## Anti-conventions

- **No PR or branch links in titles or labels.** Solo direct-to-main workflow —
  tracking happens in the tracker, not in branch names.
- **No prefix on a title**, of any kind. The rule and its reasons are in
  `issue-body.md`.
- **No tracker issue IDs inside source code, comments, docstrings, ADRs, or
  NDRs.** References go ticket → code, not code → ticket.

## How the PM skills use this file

| Skill | Use |
|---|---|
| `pm:groom` | Missing-fields bucket checks #3–5 and flags unhomed tickets (no project and no repo or area label). Ticket-drift bucket checks #1 and #6 per *What the text check covers* above. |
| `pm:breakdown` | Sets #1–5 on each published slice (#2 per the `layer-policy.md` picker, else a repo or area label); composes the body per `issue-body.md`. |

## See also

- **`issue-body.md`** — the title and what goes inside the body. Tracker-agnostic.
- **`layer-policy.md`** — the layers above a ticket (milestones, projects).
- **`linear`** (the user-level skill, when installed) — Linear-specific mechanics: label values,
  status flow, priority semantics, MCP call patterns.
