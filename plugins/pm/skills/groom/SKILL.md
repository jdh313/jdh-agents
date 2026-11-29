---
name: groom
description: >-
  Weekly backlog grooming sweep for a team Linear workspace. This skill should
  be used when the user invokes `/pm:groom`, says "groom the backlog", "weekly
  groom", "let's groom", or signals the start of the weekly cycle grooming
  ritual. Scans active cycle + backlog, optionally cross-refs ndr atoms and
  recent vault session notes, and outputs a punch list grouped by action bucket
  (pull-in, push-out, stale, missing-fields, NDR-moot, vault-unfiled, ticket
  drift, project drift). Writes
  the same punch list to this cycle's recurring grooming child issue as the
  cycle log. Proposes actions only — never applies state transitions, never
  closes tickets, never edits the bodies of groomed tickets. The user reviews
  and applies any changes manually via the user-level `linear` skill,
  when installed.
argument-hint: "[grooming log issue ID, e.g. TEAM-128]"
allowed-tools:
  # Linear — cycle + backlog scan + write the cycle log
  - mcp__linear-server__list_issues
  - mcp__linear-server__list_cycles
  - mcp__linear-server__get_issue
  - mcp__linear-server__list_comments
  - mcp__linear-server__list_issue_statuses
  - mcp__linear-server__list_issue_labels
  - mcp__linear-server__save_issue
  # Linear — project description scan (read-only)
  - mcp__linear-server__list_projects
  - mcp__linear-server__get_project
  # Obsidian — vault session-note scan
  - mcp__obsidian-mcp__search_notes
  - mcp__obsidian-mcp__read_multiple_notes
  # ndr atom files
  - Read
  - Grep
  - Bash(ndr *)
  # Compose with ndr:decisions and other skills
  - Skill
---

# groom

## Overview

Run the weekly grooming sweep for a team Linear workspace (team `TEAM`, two collaborators). Read-mostly: scan the active cycle and backlog, optionally cross-reference ndr atoms and recent vault session notes, produce a punch list grouped by action bucket. Write the punch list to this cycle's recurring grooming child issue as the cycle log (the shared team artifact). The user reviews and applies any approved transitions manually via the `linear` skill.

The bet: classification is mechanical (rule-based) and tedious, so the skill does it. Prioritization is judgment, so the user does it.

## Inputs (load-bearing constants)

- **Linear team:** `TEAM` — substitute your team key. Single-team workspace.
- **Grooming log anchor:** a recurring issue serves as the template; each cycle spawns a child issue (e.g. `TEAM-128`). The punch list is written to that child as the cycle log. This skill does NOT read the recurring template's body — the grooming procedure is encoded in this skill, not in Linear.
- **Vault project root:** `~/Loose Ends/Projects/<project>/` — adjust to your vault layout. Skip the vault-unfiled bucket if you don't keep a vault.
- **ndr atoms root:** `~/Loose Ends/Decisions/` — filter to atoms whose `project:` frontmatter names the repo being groomed (from the tickets' repo label). Skip the NDR-moot bucket if you don't use the external `ndr` plugin.
- **Cycle cadence:** weekly, per your Linear workspace settings. Examples in this skill assume Thu→Wed — cycle closes Wed EOD, the new cycle starts Thursday, and grooming runs Thursday morning.
- **Issue shape spec:** `../../references/issue-shape.md` (plugin reference). Defines what counts as a well-formed ticket; `../../references/issue-body.md` defines the body it points at. Load both when classifying for the Missing-fields, Ticket-drift or NDR-moot buckets.
- **Project description spec:** `../../references/project-description.md` (plugin reference). Defines the name rule and the description's sections. Load when classifying for the Project-drift bucket.
- **Layer policy:** `../../references/layer-policy.md` (plugin reference). Defines the active layers (project / milestone / issue / cycle), the one-level subissue rule, the default-off ones (epic, initiative), and the legal states for a ticket. Load when flagging orphans (project, no milestone, in cycle) or unhomed tickets (no project, no repo or area label) or evaluating whether a proposed parent ticket earns its keep.

## Procedure

1. **Locate the log issue.** If an argument was passed (e.g. `TEAM-128`), use that. Otherwise, query Linear for the most recently updated open issue in team `TEAM` matching the grooming-recurrence pattern (title contains "groom" OR label `grooming`). Confirm with the user before writing — one-line prompt, e.g. "Write log to TEAM-128?".
2. Pull active cycle issues via `mcp__linear-server__list_cycles` + `list_issues` filtered by the current cycle. **Resolve the current cycle's numeric name (e.g. `"2"`) via `list_cycles({type: "current"})` first, then pass that to `list_issues({cycle: "2"})` — `cycle: "current"` silently returns `[]`.** See `references/mcp-gotchas.md` § 1 for the failure mode and other Linear MCP gotchas. Capture state, priority, `updatedAt`, blocker links, and `assignee`.
3. Pull backlog issues by team (`TEAM`), with or without a project (`ndr:81zdt0`). Sort by `updatedAt` descending. Capture `assignee` on each.
3a. **Build a per-person WIP map.** From the cycle issues pulled in step 2, group by assignee: how many tickets per person are in progress / todo / unassigned. Keep it lightweight — count, not capacity math. Use this to inform pull-in recommendations: flag pull-in candidates as "ready for anyone" (unassigned, no blockers) vs "blocked on @person" (blocked by a ticket assigned to a specific person). Surface the WIP map in the output (see Output format below).
4. Classify each ticket into exactly ONE bucket per the taxonomy below. Precedence when multiple criteria match: **NDR-moot > Missing fields > Stale > Push-out > Pull-in**.
5. For tickets whose body or title references `ndr:<atom-id>`, `ndr:#<slug>`, or `ndr:<area/topic>`, dispatch the `ndr:decisions` skill to resolve the supersession head. Flag any whose referenced atom has been superseded as `NDR-moot`. (Skip this step without the external `ndr` plugin.)
6. Search the vault project root for working-session notes touched in the last 7 days. Surface any work items mentioned in those notes but not represented by a Linear ticket as `Vault-unfiled` candidates. (Skip this step without a vault.)
4a. **Check ticket text.** Compare each open ticket's title and body against *What the text check covers* in `../../references/issue-shape.md`: the title and the aim on every ticket, the rest only at status `Todo` or beyond. `list_issues` can truncate a description, so `get_issue` any ticket at `Todo` or beyond before judging its body. A ticket with any finding also goes in `Ticket drift`, whatever action bucket step 4 gave it.
6a. **Check project descriptions.** `list_projects` for the team, keep the projects whose status type is `planned` or `started`, and `get_project` each one: `list_projects` truncates the description. Compare each against `../../references/project-description.md` and put a project with any finding in `Project drift`. Backlog, completed and canceled projects are not checked; a backlog project is checked once it is promoted.
7. Format the punch list per the output format below. Emit to chat.
8. **Write the cycle log.** Replace the log issue's body with the formatted punch list (cycle header + buckets). Skip this step if step 1 found no candidate — warn the user instead.

## Buckets (load-bearing taxonomy)

A ticket lands in exactly one bucket per session. Precedence when multiple match: **NDR-moot > Missing fields > Stale > Push-out > Pull-in**.

| Bucket | Criteria |
|---|---|
| **Pull-in** | Not in active cycle, no blockers, has acceptance criteria in description (`## Acceptance criteria`, or `## Done when` on a ticket still in the old shape), priority ∈ {urgent, high} |
| **Push-out** | In active cycle, blocked OR needs spec OR missing acceptance criteria |
| **Stale** | Backlog, no updates in >14 days, priority ∈ {low, none} |
| **Missing fields** | Per `references/issue-shape.md` #3–5, plus unhomed: any required field absent (no priority, unhomed — no project and no repo or area label, no surface label, no type label) |
| **NDR-moot** | References a superseded ndr atom (confirmed via the `ndr:decisions` skill) |
| **Vault-unfiled** | Work named in vault session notes (last 7 days) with no corresponding ticket |
| **Ticket drift** | A ticket whose title or body departs from `references/issue-body.md`, per the audit in `references/issue-shape.md` |
| **Project drift** | A Planned or In Progress project (not a ticket) whose description departs from `references/project-description.md` |

`Ticket drift` sits outside the precedence: it is about how a ticket is written, not what to do with it, so a ticket can be in one action bucket and in `Ticket drift` too. The findings, each named in the row:

- **Title prefix:** the title starts with an `Area:` prefix, a conventional-commit prefix, or a `D#` marker. Any status.
- **No aim:** the body's first non-empty line is a heading, or the body is empty. Any status.
- **Old shape:** at `Todo` or beyond, the body carries a retired heading: `## Why now`, `## Sketch`, `## Done when` or `## Context`. Report this one finding and nothing else about the body; the fix is a rewrite.
- **Unknown heading:** at `Todo` or beyond, a `##` heading the spec does not define. A breakdown parent's `## Not yet specified` and a `chart:map` ticket's map sections are exempt.
- **No acceptance criteria:** at `Todo` or beyond, no `## Acceptance criteria` section.
- **Open questions:** at `Todo` or beyond, an `## Open questions` section is still present.
- **Approach without a basis:** at `Todo` or beyond, an `## Approach` bullet with none of `Checked:`, `Preference:` or `Not checked:`.

The form an acceptance criterion takes (plain statement, EARS sentence, Given / When / Then) is the author's call and is never a finding.

`Project drift` holds projects, so it sits outside the ticket precedence. A project lands there on any of these findings, and the row names each one:

- **Missing:** a required part is absent: `## Problem`, `## Done when`, `## Scope`, or the Request block. The API returns that block as `>>> Request`.
- **Unknown heading:** a `##` heading the spec does not define, such as `## Outcome` or `## Timing`.
- **Unlabeled open question:** an *Open questions* entry that does not lead with **Blocking**, **Unverified** or **Not blocking**.
- **Name:** the name is not in title case as the spec defines it.

## Output format

Emit one markdown section per bucket. Skip empty buckets. Each row:

```
- **TEAM-N** — <title>
  - Proposed: <action>
  - Why: <one-line rationale>
```

For `Vault-unfiled`, substitute the note name for `TEAM-N`:

```
- **<vault-note-name>** — <work item phrase>
  - Proposed: open ticket via `linear` with acceptance criteria
  - Why: <one-line rationale>
```

For `Ticket drift`, one row per ticket:

```
- **TEAM-N** — <title>
  - Drift: <each finding, e.g. old shape (Why now, Done when); title prefix>
  - Proposed: rewrite to `references/issue-body.md`
```

For `Project drift`, one row per project:

```
- **<project name>** (P-TEAM-N)
  - Drift: <each finding, e.g. missing Problem, Request; unknown: Outcome>
  - Proposed: rewrite to `references/project-description.md`
```

End with a WIP summary by person:

```
Current cycle: N tickets total.
  @you: X in progress, Y todo
  @other: X in progress, Y todo
  Unassigned: Z (ready for anyone)
```

## Cycle log body (written to Linear in step 8)

The log body written to the recurring grooming child issue mirrors the chat output, prefixed with a cycle header:

```markdown
# Grooming — cycle YYYY-MM-DD → YYYY-MM-DD

Reviewed N tickets (C in cycle, B in backlog).

WIP: @you X/Y (in progress/todo) · @other X/Y · Unassigned Z

## Pull-in candidates

- ...

## Push-out candidates

- ...

(empty buckets omitted)
```

Replace-on-write each run. Rerunning the same week overwrites with the latest sweep.

## Rules

- **Never apply state transitions, never close tickets.**
- **Never edit a project.** `Project drift` reports; the rewrite is the user's call.
- **Never edit groomed ticket bodies.** The grooming log issue (located in step 1) is the one exception — its body IS this skill's output destination.
- **Skip urgent-priority tickets** — those are handled live, not in weekly grooming.
- **Skip projects not assigned to the team.**
- **Always flag the current cycle load** before proposing pull-ins.
- **Do not re-classify a ticket the user moved during the session** — assume the move was deliberate.
- **Confirm the log issue ID with the user** before writing in step 8.

## Composes with

- **`linear`** (the user-level skill, when installed) — the user applies any approved transitions via this skill after reviewing the punch list. Do not call it from within `groom`.
- **`ndr:decisions`** (external ndr plugin — ships from its own separate marketplace) — supersession-aware lookup. Dispatch when a ticket body or title contains an `ndr:` reference, to decide if the ticket belongs in the NDR-moot bucket. Optional: without it, skip the NDR-moot bucket.
- **`vault-reader`** (external librarian setup) — optional for the vault-unfiled pass. Inline vault search is sufficient.
