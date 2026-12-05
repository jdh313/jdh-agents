---
name: groom
description: >-
  Backlog cleanup sweep for one Linear team, or for one project or one repo or
  area label within it. This skill should be used when
  the user invokes `/pm:groom`, says "groom the backlog", "clean up the
  backlog", "let's groom", "prune Linear", or wants stale and duplicate tickets
  closed and loose tickets sorted into projects, for the whole team or for "just
  the <project>" / "just <label>". Reads every open ticket on the team (skipping
  Parked), judges those in scope, and proposes cancelling overtaken tickets, marking
  duplicates, moving loose tickets into the project they advance, and creating
  a project where enough loose tickets share a bounded outcome; flags tickets
  stuck in review or on hold; and reports drift from the ticket and project
  format specs. Applies only what the user approves in one batch confirm,
  through this plugin's `linear-ops` agent, and comments on every ticket it
  changes. Does not use cycles.
argument-hint: "[team key, project name, or repo/area label; empty for the whole team]"
allowed-tools:
  # Read the team's open tickets, projects, and states
  - mcp__linear-server__list_teams
  - mcp__linear-server__list_issues
  - mcp__linear-server__get_issue
  - mcp__linear-server__list_comments
  - mcp__linear-server__list_issue_statuses
  - mcp__linear-server__list_issue_labels
  - mcp__linear-server__list_projects
  - mcp__linear-server__get_project
  # The specs, and the linear-ops fallback procedure
  - Read
  # The reading pass, and every write via linear-ops
  - Agent
---

# groom

## Overview

One sweep over a team's open tickets, ending in one batch confirm. Groom
reads, judges and proposes. The user approves. `linear-ops` writes.

Six jobs, in the order they are reported:

| Job | Proposes | Applied on approval |
|---|---|---|
| **Overtaken** | Cancel a ticket whose work is done elsewhere or no longer matters | yes |
| **Duplicates** | Mark a ticket a duplicate of the one that survives | yes |
| **Re-home** | Move a loose ticket into the project it advances | yes |
| **New project** | Create a project for 3+ loose tickets sharing a bounded outcome | yes, after a short confirm |
| **Stuck** | Nothing: list `In Review` / `On Hold` tickets untouched 14+ days | no, flag only |
| **Format drift** | Nothing yet: counts and examples against the specs | only after discussion |

## Inputs

- **Team:** a team key in the argument. With none, use the only team
  `list_teams` returns, or ask when there are several. One team per run.
- **Scope** (optional): a project name or a repo or area label in the
  argument. Resolve it with `list_projects` or `list_issue_labels`; when it
  matches both or neither, ask. The team is the scope's team. No scope means
  the whole team.
- **Specs** (plugin references, read when the job needs them):
  - `../../references/layer-policy.md`: the project picker (`ndr:81zdt0`).
    Re-home and New project follow it.
  - `../../references/project-description.md`: the name rule and description
    shape for a new project, and the project half of Format drift.
  - `../../references/issue-shape.md` and `../../references/issue-body.md`:
    the ticket half of Format drift, per *What the text check covers*.
  - `../../references/mcp-gotchas.md`: passed to every `linear-ops` dispatch.

## Procedure

### 1. Pull

`list_issue_statuses` for the team, then `list_issues` for every open ticket:
state type `backlog`, `unstarted` or `started`, paging until `hasNextPage` is
false. Drop `Parked` unless the user asked to include it. Also pull Done and
Canceled tickets updated in the last 90 days as evidence for Overtaken, and
`list_projects` with each project's status.

Pull the whole team even with a scope: the scope limits which tickets are
judged, not what is read, so evidence and duplicate matches outside it still
count.

Request only the fields the pass needs: id, title, status, project, labels,
`updatedAt`, `createdAt`. `list_issues` can truncate a description, so the
reading pass fetches a body with `get_issue` only when a judgment needs it.

### 2. Read and classify

Dispatch one read-only subagent (`model: sonnet`) with the ticket list, the
project list, the evidence tickets and the spec paths. Brief it to write its
candidates to a file in the session scratchpad and reply with the path. On a
runtime without subagents, do this pass inline.

Rules for each job:

- **Overtaken:** a proposal names its evidence: a Done or Canceled ticket
  covering the same work, or a named tool, service or plan that the
  repository, a newer ticket or a decision shows was dropped. No evidence, no
  proposal. Age alone is never evidence.
- **Duplicates:** two open tickets asking for the same outcome. The survivor
  is the one with more detail, or the older one when equal. A near-duplicate
  that differs in scope is not a duplicate; mention it under the pair only if
  useful.
- **Re-home:** a ticket with no project, where picker rule 2 names a project:
  the ticket advances that project's bounded outcome, or it is a bug in that
  project's own work. A chore or unrelated bug with a repo or area label is
  already homed (`ndr:81zdt0`); leave it. A ticket with neither a project nor
  a repo or area label is **unhomed**: propose a project if the picker names
  one, otherwise propose the label.
- **New project:** 3 or more loose tickets that share a bounded outcome with
  an end. A pile of chores in one area is not a project; it stays label-homed.
  Only `planned` and `started` projects count as existing homes.
- **Stuck:** state `In Review` or `On Hold`, `updatedAt` older than 14 days.
  Record what it seems to wait on: a linked PR, a blocking ticket, or
  "unclear".
- **Format drift:** two halves. **Ticket drift** checks open tickets per
  *What the text check covers* in `issue-shape.md`. **Project drift** checks
  `planned` / `started` projects against `project-description.md`. Count tickets and projects per finding, and keep
  2–3 examples per finding.

**With a scope**, only in-scope tickets (in the project, or carrying the
label) get proposals and flags, with these adjustments:

- **Duplicates:** an in-scope ticket can pair with one outside the scope. The
  row says so, since approving it may change the outside ticket.
- **Re-home:** a project scope looks team-wide for loose tickets that advance
  that project. A label scope proposes a project only for its own loose
  tickets.
- **New project:** a label scope only, from its own loose tickets. A project
  scope already has its home.
- **Project drift:** a project scope checks that project only. A label scope
  skips it.

A ticket gets at most one of Overtaken, Duplicates, Re-home, New project, in
that precedence. Stuck and Format drift are independent of those.

### 3. Propose

Read the candidates file. Open with the scope (the team, or the project or
label), then present one numbered list per job, skipping empty
jobs. Each row:

```
1. **TEAM-N** — <title>
   → <proposed change>  ·  <evidence or reason, one line>
```

A New project row names the proposed project (per the name rule in
`project-description.md`), its outcome in one sentence, and its tickets.
Stuck rows carry what the ticket waits on. Format drift is a short summary:

```
Format drift: 41 tickets in the old shape (Why now, Done when), 6 with a title
prefix; 3 projects missing Problem. Examples: TEAM-N, TEAM-N, P-TEAM-N.
```

Then ask once for the batch decision. Accept "all", job-level answers ("drop
Re-home"), and item exclusions ("all except 4 and 9"). Ask about Format drift
separately: update now, only `Todo` and beyond, as each is touched, or leave.

### 4. Confirm new projects

For each approved New project, draft the description to
`project-description.md` from its tickets. The Request block reads
`Source: grouped from existing tickets by pm:groom on <date>` and lists them.
Mark anything inferred `(inferred)`. Show *Problem* and *Done when* and ask
the user to confirm or correct them before the create.

### 5. Apply

Dispatch `linear-ops` once per write, with this plugin's
`references/mcp-gotchas.md` path or content. Pass only what the user
approved.

| Job | `linear-ops` operation |
|---|---|
| Overtaken | `transition` to `Canceled` |
| Duplicates | `link` with `duplicateOf` only, never with `state` (`mcp-gotchas.md` §4) |
| Re-home | `update` with `project`, or with the repo or area label for an unhomed ticket |
| New project | `create-project`, then one `update` per ticket |
| Format drift | `update` with a rewritten body the user approved, per ticket |

After each change, dispatch a `comment` on that ticket, one line in the form
`groom: <change> — <reason>`, e.g. `groom: canceled — overtaken by TEAM-N,
which shipped the same retry`. A new project gets no comment; its tickets'
re-home comments name it.

**Structural fallback:** where no `linear-ops` agent is registered (Codex),
read this plugin's `agents/linear-ops.md` and follow it literally, inline. If
that file is unreadable, stop and hand the approved list to the user to apply.

### 6. Report

A short summary in chat: the scope, counts applied per job, anything `linear-ops`
returned under `## Discrepancies` or `blocked`, the Stuck list, and the Format
drift decision. The ticket comments are the durable record; groom writes no
log issue or document.

## Rules

- **Nothing changes without the batch confirm.** Apply exactly what was
  approved, and stop on a `blocked` result rather than retrying with a guess.
- **Never set `Parked`, and skip `Parked` tickets** unless the user asks to
  include them. Parked is the user's own "not now".
- **Never close on age alone.** Overtaken needs evidence; Stuck is flag-only.
- **Never re-classify a ticket the user changed during the session.**
- **Never edit a project's existing description.** Project drift is reported;
  a rewrite happens only when the user asks for one.
- **Skip urgent-priority tickets** for Overtaken and Duplicates: they are
  handled live.

## Composes with

- **`linear-ops`** (this plugin's agent): performs every write.
- **`pm:intake`**: for a new project that needs a real gap check rather than a
  grouping of tickets, stop and hand the cluster to intake instead.
- **`pm:author`**: when a Format drift rewrite needs more than restructuring,
  author re-shapes the ticket.
