# Fog of war

The model for work whose far side you cannot see yet. It is defined once, here, and `pm:chart` and `pm:breakdown` each apply it rather than restating it. The two must not drift apart.

The model adapts the **fog of war** idea from the `wayfinder` skill in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, © 2026 Matt Pocock): the dim view ahead, the phrase-it-now sharpness test, and graduation as the frontier advances. This marketplace adopted the idea before it ported the skill itself; `pm:chart` is that port (see `skills/chart/UPSTREAM.md`).

## The model

Planning an effort shows you a **frontier**: the work and questions you can state now. Past it lies the **fog**: forks you can tell are coming but cannot yet state as a question, because they hang on answers the frontier has not produced. The effort is written down as two things:

- **What you can see**, as tickets (slices, or decision tickets on a map).
- **What you cannot**, as **fog patches**: one line each, in a `## Not yet specified` section on the effort's parent, as loose as the view allows.

Do not chart the fog. A ticket written for something you cannot yet phrase is a guess with a title, and it hides the real question from the person who later sharpens it.

## The phrase-it-now test

The test for fog is whether you can **phrase** the item now, not whether you can **answer** it now.

- Can you state it as a question or as a piece of work? **Yes:** it is not fog. A sharp item you cannot start yet is a ticket, blocked.
- Can you only say "something about X is coming"? **No:** it is fog.

Run the test **before** any other routing. Sharpness decides fog versus ticket; only then do the other tests (is it a decision, is it a spike) pick the ticket's kind.

## Patches are coarser than tickets

A patch is a suspected area, not a ticket-in-waiting. One patch may graduate into several tickets, or into none.

## Graduation

Patches **graduate** as the frontier advances. When a ticket resolves and the answer sharpens a patch, re-run the phrase-it-now test on that patch:

- **It now passes:** turn it into tickets, and clear the patch from `## Not yet specified` in the same pass, so it lives in exactly one place.
- **It still fails:** leave it. A pass that moves nothing is a normal outcome.
- **The answer dissolved it:** clear it, with a one-line note on why.
- **The answer revealed new fog:** append it in the same pass.

## What is not fog

- **What is already decided.** That belongs in the decision record, not the fog.
- **What is already a ticket.** A patch and its ticket never coexist.
- **What lies past the destination.** Work beyond where the effort ends is **out of scope**, a scope call and not a sharpness call. It goes in an `## Out of scope` section, never in the fog, and it never graduates.
- **A sharp question nobody can answer yet.** That is an open decision or a blocked ticket, not fog.

## Before the effort closes

Fog written down because you expected it to matter must not evaporate when its parent closes. Before the parent closes, give each remaining patch one disposition (the user's call per patch):

- **Graduated:** it already became tickets. Nothing to do.
- **Out of scope:** the destination moved past it. Add one line to the `## Out of scope` section, citing the patch.
- **Still real:** it needs to outlive the parent. File it as its own item (`pm:intake` shapes a loose one-liner into a ticket or project), then clear the patch.

## Where the fog lives

A patch lives in exactly one place at a time:

- **While a `pm:chart` map is live:** the map ticket's `## Not yet specified`.
- **When the map closes and hands off:** any patch still fogged moves to the `## Not yet specified` of the `pm:breakdown` parent ticket that takes over, and is cleared from the map.
- **On a breakdown parent:** the parent's `## Not yet specified`. Slices inherit no fog. `pm:breakdown` writes the section while slicing and owns graduation on re-entry.
