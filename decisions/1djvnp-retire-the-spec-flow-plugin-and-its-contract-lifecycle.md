---
id: "1djvnp"
title: Retire the spec-flow plugin and its contract lifecycle
status: current
decision_date: 2026-11-29
author: Jacob Hoehler
conviction: strong
project: jdh-agents
labels:
  - scope
  - process
binds:
  - plugins/pm/references/fog-of-war.md
  - plugins/pm/skills/breakdown/SKILL.md
  - plugins/pm/skills/author/SKILL.md
supersedes:
  - 1nfp9c
  - 233ar3
  - 39j5qb
  - 7br5yf
  - 957bqa
  - k7vepz
  - kq7za5
superseded_by: []
derived_from: []
informed_by:
  - 8zarkg
---

# 1djvnp — Retire the spec-flow plugin and its contract lifecycle

## Decision

The `spec-flow` plugin and its contract lifecycle (capture, draft, implement, close, and the contract template) are deleted from the marketplace outright. No plugin in this repo produces or consumes a spec-flow contract any more.

## Scope

- Binds: every plugin in this marketplace that used to hand work to `spec-flow:*` or read its contract template.
- Does not bind: Linear tickets or `.docs/` contract files written before 2026-11-29; they stay as historical records and nothing reads them.

## Commitments

- Unshaped work that used to go to `spec-flow:capture` goes to `pm:intake`.
- The fog-of-war model has one definition, `plugins/pm/references/fog-of-war.md`, which `pm:chart` and `pm:breakdown` cite instead of restating it.
- `pm:breakdown` publishes child tickets under a parent ticket and no longer grows a nested contract tree.
- Bringing back a contract-shaped lifecycle artifact needs a new decision that supersedes this one.

## Revisit if

- Work handed off through `em:lead` or a clr flight repeatedly fails because a ticket body cannot hold the negotiated scope that a contract carried.

## Context

- `em:lead` gates execution on observable ticket readiness and has no lifecycle artifact (ndr:8zarkg). That decision rejected keeping a spec-flow-style contract as an optional shape.
- `pm` (intake, author, breakdown, chart) and the clr flight cover capture, scoping, execution and verification.
- The spec-flow contract lifecycle was not being used in practice.
- `pm:chart` and `pm:breakdown` cited spec-flow's contract template as the only definition of the fog-of-war model.
- The marketplace is public and spec-flow was enrolled for both Claude and Codex.

## Why

Two things together decided it. Every job spec-flow did now has a home elsewhere, and the contract lifecycle had stopped being used, so keeping it meant maintaining a second, competing path for each piece of work. That path also kept its own decision atoms alive as current heads and pulled `pm:breakdown` into contract interop that nothing exercised. Once those two facts held, the only remaining question was how to remove it. A hard delete beats a deprecation release: no known consumer depends on the plugin, and a staged removal would ship one more release of text pointing at skills that are going away.

## Alternatives

- **Ship a deprecation release first, delete later** — rejected: no known consumer needs the notice, and it doubles the work.
- **Keep the contract-only atoms as current heads with a dated retirement note** — rejected: a head that governs nothing still surfaces in `/ground` and reads as live guidance.
- **Keep spec-flow as one optional shape beside em** — rejected: it duplicates the em/pm path, which is the reason it went unused.
