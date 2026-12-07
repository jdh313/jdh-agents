# Craft runtime adapter for Pi

Follow this adapter before the shared bodies in `workflows/`. Their Claude frontmatter is not Pi configuration. Resolve bundled dependencies from the discovered `SKILL.md` or the package root here, not from the working repository or a Claude cache. Read and edit the **working project's** glossary, code and fixtures, never the package snapshot.

## Resolve tools and handoffs

- `Read` → `read`; `Grep` and `Glob` → available Pi `grep`/`find` tools or read-only `rg`/`find` via `bash`; `Write` and `Edit` → `write` and `edit`. Claude's `allowed-tools` grants no permissions in Pi. Use authorized connectors if a fact lives in a private app; if unavailable, say what you could not verify. Do not use public search as a substitute.
- `Agent` and explorer follow-ups → do bounded, read-only research inline. These skills do not spawn or register roles. A fact you cannot establish leaves its dependent question off the frontier; continue on an independent branch if one is ready. State the blocker if none is ready. Ask the user for decisions in chat, one question with a recommendation per turn, and wait. Track settled and open branches in the conversation; don't manufacture answers or start implementation before the user's confirmation.
- `Skill(craft:...)` and namespaced Craft handoffs from PM Chart → read the matching installed entry point, then its workflow, in the same conversation. Carry over the design question, answers, and constraints; don't start a second interview or issue a slash command on the user's behalf.

| Shared handoff | Pi skill |
| --- | --- |
| `craft:grill` | `craft-grill` |
| `craft:domain-modeling` | `craft-domain-modeling` |
| `craft:grill-with-docs` | `craft-grill-with-docs` |
| `craft:prototype` | `craft-prototype` |

For `craft-grill-with-docs`, read the packaged `grill` and `domain-modeling` procedures when you start. The first owns the questions, the second owns glossary updates, and this pairing keeps one question sequence. Read the project's `CONTEXT.md` (or `CONTEXT-MAP.md` when applicable), check the code, and ground against relevant current NDR heads before asking questions that depend on them. For a PM Chart decision ticket, prefer this pairing where glossary or NDR coverage exists; plain grilling plus domain modeling is the other route and is how Chart names a new map's destination. Craft returns agreed terms, answers, or the prototype path to Chart. Chart owns claims, Linear writes, and decision-ticket resolution; a Craft handoff by itself does none of those.

## Glossary and NDR

- When the session authorizes glossary maintenance, apply only agreed definitions inline via `craft-domain-modeling` and its `CONTEXT-FORMAT.md`, creating the glossary lazily. That scoped edit is not permission to enact the plan. In a read-only or draft-only session, return proposed entries instead. No rationale or implementation details in `CONTEXT.md`.
- For grounding, use an installed NDR procedure or, in an NDR-tracked repo with `ndr` available, read the current heads through `ndr current`, `ndr search`, or `ndr resolve`. Don't treat a seed atom as current. If the repo is untracked or NDR is unavailable, say what was skipped; keep questions that depend on missing evidence open.
- `/capture-decision` means find and follow an available NDR capture skill only for an agreed, capture-worthy decision and within the user's write scope. If absent, return a draft with the decision, rationale and alternatives; don't create an ADR, write atom files directly, or invent an `ndr:` reference. `/drift-check` is an optional separate handoff, not automatic. If PM Chart owns decision capture, hand it the draft rather than filing twice.

## Prototype boundaries

- Read the selected packaged guide. Build locally around the question: one self-contained in-memory HTML logic demo, or a throwaway UI with deliberately distinct variants. For a UI, use the repo's conventions but keep the experiment local-only and use fixture data or stubs instead of connecting variants to live mutations. Check that the artifact runs when feasible; give the user its path or local URL and wait for their verdict.
- The shared cleanup/branch/ticket steps describe what to do **after** validation. Do not promote code, commit or push a branch, publish an asset, or mutate a tracking ticket just because the prototype was requested. If the user authorizes preservation separately, keep the prototype off main, give the caller the artifact pointer, and leave external linking to the authorized tracking workflow. If no capture route is available or the answer isn't known, return a draft or propose local notes rather than claiming capture.
