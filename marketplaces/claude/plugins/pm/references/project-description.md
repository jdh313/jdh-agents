# Project description

What a Linear project carries: its fields and the shape of its description.
`pm:intake` composes it; `pm:breakdown` slices from it; `pm:lead` reads it
first. This file is the single source of truth for that shape, and no Linear
project template duplicates it: a `description` passed to `save_project`
replaces a template's body rather than merging with it.

A project holds work toward a bounded outcome with an end (`ndr:81zdt0`). The
description's *Done means* section is that end.

## Fields

- **Name:** a noun phrase naming the outcome.
- **Summary:** one sentence, at most 255 characters, which is Linear's cap.
- **Target date:** only when *Urgency* holds a real date.
- **Description:** the template below.

## Template

<project-description>

<one sentence: what becomes true for the requester when this is done>

## Request

<the confirmed restatement>

Source: <Slack thread | email | meeting>, from <requester>, <date>, linked
when a link exists. For an own idea: Source: own idea, <date>.

## <checklist item heading>

<the answer. One section per checklist item, in checklist order. Mark a
confirmed inference as inferred. For an item accepted open, write "Open:" and
the reason.>

</project-description>

The checklist is `intake-checklist.md`, in this directory: Who, Problem, Done
means, Scope, Urgency, Dependencies, Open forks. Its item headings are the
section headings here, so a change to the checklist's items changes this
template in the same commit.
