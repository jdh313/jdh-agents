# Project description

What a Linear project carries: its fields and the shape of its description.
`pm:intake` composes it; `pm:breakdown` slices from it; `pm:lead` reads it
first. This file is the single source of truth for that shape, and no Linear
project template duplicates it: a `description` passed to `save_project`
replaces a template's body rather than merging with it.

The description is the project's standing brief. A reader arriving cold, a
person or an agent, uses it to answer three questions: why the project exists,
what is in and out, and when it is done. It holds only what that reader cannot
find elsewhere, in about a page.

A project holds work toward a bounded outcome with an end (`ndr:81zdt0`). The
description's *Done when* section is that end.

## Fields

- **Name:** a noun phrase naming the outcome, in title case. Articles, short
  conjunctions and short prepositions stay lowercase unless they come first.
- **Summary:** the outcome, in at most 255 characters, which is Linear's cap.
  One sentence by default; a second when one cannot carry the outcome, such as
  naming the fork that is still open.
- **Target date:** only when the checklist's *Urgency* holds a real date.
- **Description:** the template below.

## Template

<project-description>

## Problem

<what goes wrong today, with one concrete instance, and who hits it and how
often. A solution the requester proposed is named in one closing line, as
their proposal.>

## Done when

- <one observable a third party could check, per bullet>

## Scope

In: <what the project covers>

Out: <non-goals: things that could plausibly have been in. Name the project or
ticket that holds one, when there is one.>

## Constraints

- <a fact that bounds the work, with its consequence: a system limit, a
  required access, a deadline and what happens on it. A decision already made
  is cited by its `ndr:` reference, never restated.>

## Open questions

- **Blocking.** <a design fork, or a gap the work cannot start without>
- **Unverified.** <an assumption the work rests on that nobody has checked>
- **Not blocking.** <a gap someone is closing while the work proceeds>

## Links

- <a pointer and when to read it: code to reuse, an adjacent project or
  ticket, a design document>

---

+++ Request

<the ask as it arrived: the asking sentences quoted, or a close paraphrase
when there is no text to quote, with the stated motive. No inferences and no
corrections.>

Source: <Slack thread | email | meeting>, from <requester>, <date>, linked
when a link exists. For an own idea: Source: own idea, <date>.

+++

</project-description>

## Rules

- **Required sections:** *Problem*, *Done when*, *Scope* and the *Request*
  block. *Constraints*, *Open questions* and *Links* are omitted when empty.
- **Inferred answers:** an answer the user confirmed from an inference ends
  with `(inferred)`, per bullet or per line.
- **Open questions:** every entry leads with **Blocking**, **Unverified** or
  **Not blocking**. A resolved entry is deleted and its answer written into
  the section it belongs to. A checklist item the user accepted as open is an
  entry here, with the reason.
- **Request is frozen:** it records the ask as it arrived, so drift from it
  stays visible. When the ask changes, add a dated line, `Revised <date>:
  <change>`, and leave the original. A project rewritten to this shape whose
  original ask was never recorded writes `Source: predates the template` and
  nothing else in the block. `+++ Request` opens a collapsed section
  and a bare `+++` closes it; Linear's API returns the pair as `>>> Request`
  and `>>>` (observed 2026-11-28).
- **Kept out:** status, progress, the plan and ticket lists. Project updates,
  tickets and milestones carry those, and a copy here goes stale.

## From the intake checklist

`intake-checklist.md`, in this directory, is what `pm:intake` scores. Each of
its items has a home here:

| Checklist item | Home |
|---|---|
| Who | *Problem*: who hits it and how often |
| Problem | *Problem* |
| Done means | *Done when* |
| Scope | *Scope* |
| Urgency | the target date field; what happens on the date is a *Constraints* line. "No deadline" writes nothing. |
| Dependencies | *Constraints* for a fact that bounds the work, *Open questions* for an unknown, *Links* for something to reuse or adjacent work |
| Open forks | *Open questions*, each marked **Blocking** |

A change to the checklist's items changes this table in the same commit.
