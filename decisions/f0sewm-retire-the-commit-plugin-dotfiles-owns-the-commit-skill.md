---
id: "f0sewm"
title: Retire the commit plugin; dotfiles owns the commit skill
status: current
decision_date: 2026-12-02
author: Jacob Hoehler
conviction: strong
project: jdh-agents
labels:
  - scope
  - repo-shape
binds: []
supersedes: []
superseded_by: []
derived_from: []
informed_by:
  - v0a3bm
---

# f0sewm — Retire the commit plugin; dotfiles owns the commit skill

## Decision

The `commit` plugin is deleted from this marketplace. The `commit` skill's one source is the Langfuse production label that dotfiles deploys to Claude Code, Codex and pi, and the destructive-VCS guard runs as a dotfiles hook. This repo ships neither.

## Scope

- Binds: what this marketplace publishes for Claude and Codex, and any future proposal to add a commit-workflow plugin here.
- Does not bind: how dotfiles deploys or versions the skill, or the pi package that carries pi's native guard.

## Commitments

- No package in this repo ships a `commit` skill or a destructive-VCS guard hook.
- Changes to the commit skill land through Langfuse and dotfiles, not here.
- Bringing a commit plugin back needs a new decision that supersedes this one.

## Revisit if

- The commit skill gains users outside the author's own machines who install it from this marketplace.

## Context

- JUN-649 (Done 2026-11-25) moved the commit skill into dotfiles, with Langfuse's production label as its source (JUN-658), and moved the guard to `agents/hooks/destructive-vcs-guard.sh` in dotfiles.
- After JUN-649, `commit@jdh-agents` was disabled in both Claude settings files and both Codex configs, so the plugin here loaded nowhere.
- The plugin and the dotfiles copy had already drifted once: JUN-778 counted 23 differing lines on 2026-11-26.
- `commit` was one of the three plugins enrolled for Codex with fresh-runtime acceptance under ndr:v0a3bm.
- `evals/commit` evaluated only the compiled plugin and was removed with it.

## Why

Dotfiles owns the author's agent environment and standalone repos own products. The commit skill encodes one person's commit conventions, so it belongs in dotfiles. Keeping an unenabled copy here gave the skill two sources that a runtime could load and that could drift apart.

## Alternatives

- Keep the plugin as the canonical source and delete the dotfiles copy: JUN-778's first sketch. Rejected because every runtime had already moved to the dotfiles deployment, and the plugin's Codex-pilot role no longer held once Codex disabled it.
- Keep the plugin but leave it unenabled: rejected because it is a second source that drifts, and it is publicly installable.
