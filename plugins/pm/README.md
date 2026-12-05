# pm

> **Requires an Obsidian vault.** Skills in this plugin read and write notes in an
> Obsidian vault, defaulting to `~/Loose Ends/`. That default is an example, not a
> requirement — point it at your own vault by editing the paths in the skill bodies
> (search for `Loose Ends`). Without a vault, the vault-writing skills will not work.

PM helpers for solo or small-team development on a Linear workspace. Skills for backlog grooming, charting an effort you cannot yet see the end of, plan-to-tickets breakdown, pulling a blocking decision out of someone else's head, and end-of-cycle retro notes.

## Premise

On a solo or small-team project you act as your own project manager. The PM work splits into a few recurring shapes — backlog grooming, charting, plan decomposition, end-of-cycle retro — each with its own cadence. This plugin gives each shape a skill so the routine is consistent and the proposals are auditable. Every Linear write is confirmed with you first and goes through the `linear-ops` agent.

## Scope

- **Owns:** Grooming jobs and their evidence rules, retro note structure, breakdown slicing rules, the chart map shape and its charting/working loop, the discovery-questionnaire document shape, the ticket title and body spec (acceptance criteria + optional `ndr:` refs).
- **Does NOT own:** Linear ticket creation conventions (defers to the user-level `linear` skill, when installed), decision atoms (defers to the external `ndr` plugin), vault writes (defers to the external `librarian` setup when present).
- **Currently scoped to:** a single Linear team, written as `TEAM` throughout.

## Skills

- **`intake`** — The front door. Takes a request, either one someone else made that you paste in (a Slack thread, an email, meeting notes) or an idea of your own, restates it for confirmation, scores it against `references/intake-checklist.md`, and searches Linear and ndr for prior work. Asks you the open questions; for someone else's request, drafts the ones only they can answer as a reply you send yourself. Then proposes a Linear project and hands ticketing to `breakdown` or `chart`. Reads only what you paste and sends nothing. Confirms the project write and routes it through `linear-ops`.
- **`lead`** — PM mode for a whole planning session. Reads the real state (project, open tickets, cited docs), measures before asserting, pushes back with evidence, and slices work into tickets good enough to hand off cold. Confirms every Linear write and routes it through `linear-ops`. Never codes, dispatches, or moves a ticket to In Progress — the `em` plugin's `em:lead` executes what it produces. Splits a merge-together change too big for one session into subissues, per `references/layer-policy.md`.
- **`groom`** — Backlog cleanup sweep for one team, or for one project or repo/area label within it (`/pm:groom <project or label>`). Reads every open ticket (skipping Parked) and proposes cancelling overtaken tickets with evidence, marking duplicates, moving loose tickets into the project they advance, and creating a project where 3+ loose tickets share a bounded outcome. Flags tickets stuck in review or on hold, and summarizes drift from `references/issue-body.md` and `references/project-description.md`. Applies what you approve in one batch confirm through `linear-ops`, and comments on every ticket it changes. Does not use cycles.
- **`retro`** — End-of-cycle retro note. Pulls the just-closed cycle, classifies tickets (shipped / carried / canceled / added-mid-cycle), surfaces patterns across recent cycles, and writes a retro to a Linear document by default (shared visibility), with an optional personal vault copy. Backward-looking.
- **`breakdown`** — Decompose a goal / plan / spec into independently-grabbable Linear tickets using tracer-bullet vertical slices. Grounds against current ndr heads when the ndr plugin is present, publishes in dependency order with native Linear blocks/blocked-by relations. Parent-aware. Slices land in Backlog.
- **`chart`** — Chart an effort too large to see the end of as a map ticket plus `Decision` / `Spike` / `Chore` question tickets in Linear, then resolve them one per session until the route is clear. Names the destination first, wires native blocks/blocked-by so the frontier renders in Linear's UI, and routes each resolution to an ndr atom. Charts *questions*; `breakdown` slices *work*.
- **`to-questionnaire`** — Turn a decision you cannot answer alone into a Markdown questionnaire for one person to fill in async. Interviews you only about the send — who it goes to, what you need back — then writes questions aimed at the gap, and routes the answers back to a decision atom, a ticket, or the `chart` ticket they unblocked.

### How they chain

```
intake  →  chart  →  breakdown  →  em:lead
 shapes     charts        slices          implements
```

`intake` handles a request that is not yet shaped, whether it came from someone else or from you; it routes to `chart` or `breakdown` by the same boundary test. `chart` handles a goal whose shape is still fogged; `breakdown` handles one you can already name the parts of. The boundary test is whether you can list the work, or only the questions. `to-questionnaire` sits off to the side of both: it is what you reach for when the blocker is another person's knowledge.

Planned for later versions:

- `triage` — single-issue analysis with proposed state / priority / labels / acceptance criteria
- `author` — single-ticket drafting (one-shot complement to `breakdown`'s multi-ticket case)

## References

- **`references/issue-body.md`** — what a ticket's text says, for a reader who skims and a reader who executes it cold: a plain-sentence title, a one-line aim, then `## As found`, `## Acceptance criteria`, `## Constraints`, `## Approach` and (Backlog only) `## Open questions`, with per-type fill guidance. Tracker-agnostic by construction — the same slots apply in Linear, Fibery, or anywhere else — and it is the single source of truth for ticket bodies across this marketplace. The user-level `linear` skill carries no template of its own.
- **`references/intake-checklist.md`** — the seven things an incoming request must settle before it becomes a project (who, problem, done means, scope, urgency, dependencies, open forks), each scored answered / inferable / missing. `intake` scores against it, and `project-description.md` maps each item to its home in the project description.
- **`references/project-description.md`** — what a Linear project carries: name, summary, target date, and the description template, a standing brief for a cold reader (Problem, Done when, Scope, Constraints, Open questions, Links, then the original request in a collapsed block). `intake` composes it, `breakdown` slices from it, `lead` reads it first. No Linear project template duplicates it, because a `description` passed on create replaces a template's body.
- **`references/mcp-gotchas.md`** — silent-failure modes in the Linear MCP tool surface (cycle filters, grouped labels, full-body description replace). `agents/linear-ops.md` reads it before every write.
- **`references/fog-of-war.md`** — the fog-of-war model (the dim view ahead, the phrase-it-now sharpness test, graduation, what is not fog, and the dispositions before a parent closes), defined once. `chart` applies it to a map; `breakdown` applies it to a parent ticket's `## Not yet specified`.
- **`references/issue-shape.md`** — what a well-formed ticket carries *around* the body (required fields + anti-conventions). `groom` uses it for the Missing-fields, Ticket-drift and NDR-moot buckets. Defers to `linear` for label/priority/status mechanics.
- **`references/layer-policy.md`** — what organizational layers the workspace uses (project / milestone / issue / cycle), when to split a ticket into one level of subissues, what layers are deliberately off by default (epic / parent ticket, initiative), and the decision criteria for promoting work between layers. Used by `groom` to flag orphan tickets, by `breakdown` to decide milestone assignment, and by `retro` to surface layer-policy adherence.

## Composes with

- **`linear`** (the user-level skill, when installed; not published in this marketplace) — `pm` skills propose; `linear` applies any approved transitions. `linear` also owns the Spike-vs-Decision boundary test that `chart` uses to type its map tickets.
- **`linear-ops`** (`agents/linear-ops.md`, shipped here) — executes every decided Linear write, tickets and `intake`'s project create: identifier resolution, the MCP silent-failure workarounds, and post-write verification. Claude-only: Codex has no registered `linear-ops` role and follows the skills' structural fallback (read the agent file and follow it literally).
- **craft** (`../craft/`) — `pm:chart` resolves its tickets through `craft:grill`, `craft:domain-modeling`, `craft:grill-with-docs`, and `craft:prototype`. Without craft, `chart` still charts and publishes, but each ticket is resolved by plain conversation.
- **`em:lead`** (the `em` plugin) — executes the tickets `breakdown` produces and receives the handoff once a map's route is clear and sliced.
- **ndr** (external — ships from its own separate marketplace) — `pm:groom` calls `ndr:decisions` for supersession checks on tickets that reference ndr atoms. Optional: without it, the NDR-moot bucket and grounding passes are skipped.
- **librarian** (external — personal setup, not published) — `pm:retro`'s primary output is a Linear document; when librarian is present, an optional personal vault copy is written via its `note-editor` agent. Without librarian, that optional copy stays in chat for you to file manually.

## Assumptions

This plugin assumes a particular environment and degrades gracefully without it:

- A single Linear team, written as `TEAM` in examples — substitute your team key.
- Weekly Linear cycles. Examples assume a Thu→Wed cycle with a Thursday-morning review; adjust to your workspace's cycle settings.
- An Obsidian vault (default `~/Loose Ends/`) holding per-project session notes and, if you use ndr, decision atoms under `Decisions/`. Without a vault, the vault-unfiled bucket in `groom` and the session-note passes in `retro` are skipped.

## Credits

- **`breakdown`** — Adapted from the `to-issues` skill in [`mattpocock/skills`](https://github.com/mattpocock/skills); upstream has since merged `to-issues` with `to-plan` into `to-tickets`. Adaptations applied during port: ndr grounding pre-pass, body template conforming to `references/issue-shape.md`, native Linear blocks/blocked-by relations, the parent-ticket-linking mechanic (Linear `parent` relation + confirm-before-publish), and `Decision`-type slice handling with a capture-decision follow-up. The HITL/AFK label split from the source skill was considered and deferred. Reconciled against `to-tickets` on 2026-07-09 (see `skills/breakdown/UPSTREAM.md`): adopted wide-refactor (expand-contract) sequencing and re-added a dropped prefactoring line.
- **`wayfinder`** — Adapted from the `wayfinder` skill in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT, © 2026 Matt Pocock), first intake 2026-08-29. Adaptations applied: Linear as the fixed tracker (upstream is tracker-agnostic), the map as the parent of its tickets via native subissues, as upstream has it, upstream's four ticket types mapped onto the existing `Spike` / `Decision` / `Chore` label set instead of bespoke `wayfinder:*` labels, resolutions routed to ndr atoms, a confirm-before-publish gate, and an explicit map-close step that hands remaining fog to the successor breakdown parent. The fog-of-war model is **cited, not re-imported** — this marketplace already adopted it ahead of the skill itself, and it now lives in `references/fog-of-war.md`. See `skills/chart/UPSTREAM.md`.
- **`to-questionnaire`** — Adapted from the `to-questionnaire` skill in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT, © 2026 Matt Pocock), first intake 2026-08-29. The send interview and document template are kept as upstream wrote them; adaptations are the `.docs/` output path, an optional shared Linear/vault copy, and routing of returned answers to `ndr:capture-decision`, `pm:intake`, `pm:breakdown`, or the `wayfinder` ticket they unblocked. See `skills/to-questionnaire/UPSTREAM.md`.

Both new skills are **model-invocable here**, where upstream marks them explicit-invocation-only — pm skills in this marketplace are reachable by sibling skills by convention, and the restraint is carried by explicit confirm gates instead. Recorded in each skill's ledger.
