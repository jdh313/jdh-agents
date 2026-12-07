# Linear MCP gotchas

Silent-failure modes observed in the Linear integration tool surface. Examples
use Claude Code's `mcp__linear-server__*` identifiers; Codex should apply the
same parameter and sequencing constraints to the corresponding connected
Linear operations. Each issue is paired with the working shape and a one-line
cause. **Read before calling Linear from any skill** — these failures return
success-shaped responses with empty or wrong data instead of erroring.

Universal — applies to the `linear` skill, the `pm` skills, or any direct Linear MCP usage.

---

## 1. `cycle: "current"` returns empty

**Broken:**

```
mcp__linear-server__list_issues({team: "TEAM", cycle: "current"})
→ {issues: [], hasNextPage: false}
```

Returns an empty array even when the current cycle is active and has tickets. No error; no warning. Looks identical to "cycle is genuinely empty."

**Working:**

```
mcp__linear-server__list_cycles({teamId: "<uuid>", type: "current"})
→ [{number: 2, id: "...", isCurrent: true}]

mcp__linear-server__list_issues({team: "TEAM", cycle: "2", ...})
→ actual issues
```

**Cause:** `cycle` parameter expects a cycle **name, number, or ID** — `"current"` is not a recognized identifier despite reading like a natural shortcut. Always resolve via `list_cycles({type: "current"})` first, then pass the numeric name or ID.

**Why it bites:** Returning an empty array (vs. an error) makes the failure invisible to downstream classification. Caught 2026-05-26 when a backlog-grooming pass reported "cycle empty, 0 push-outs" against a 16-ticket cycle.

---

## 2. Grouped-label colon strings drop silently

**Broken:**

```
mcp__linear-server__save_issue({..., labels: ["surface:pipeline", "Feature"]})
→ issue created with labels: ["Feature"]   # surface:pipeline silently dropped
```

**Working — two forms:**

```
labels: ["pipeline", "Feature"]                          # bare child name (unique workspace-wide)
labels: ["<uuid-of-pipeline-label>", "<uuid-of-Feature>"]  # label IDs
```

**Cause:** Linear stores grouped labels as `{parent: "surface", name: "pipeline"}`, not as a single colon-named label. The MCP `save_issue` tool does not resolve `group:child` strings.

**Related — `list_issue_labels` filter on group names:**

```
list_issue_labels({name: "surface"})  → empty
```

Group names aren't label names. To find children of a group, pull the full list and filter on `parent` client-side.

**Caught 2026-05-15** creating TEAM-123.

---

## 3. `estimate` is team-gated and has no null path

`save_issue` accepts `estimate: number` but has no `null` clear path. If the team requires non-zero estimates (Team settings → Features → Estimates), setting `estimate: 0` fails with:

```
Invalid issue estimate - Team doesn't allow estimates to be 0
```

Once an estimate is set via MCP, clearing it requires UI access — either disable estimates team-wide, or clear per issue (and the latter only works if team config permits null).

**Practical rule:** Don't set `estimate` by reflex when creating issues unless an estimation convention has been agreed for the team. This team currently does not use estimates.

---

## 4. `state: "Duplicate"` + `duplicateOf` in one call fails

**Broken:**

```
mcp__linear-server__save_issue({
  id: "TEAM-123",
  state: "Duplicate",
  duplicateOf: "TEAM-124"
})
→ Error: Missing duplicate relation - Issues can only be moved to a
  duplicate state when a duplicate issue relation exists.
```

The state transition validates against the duplicate relation, but the relation hasn't been committed yet within the same call.

**Working — pass only `duplicateOf`:**

```
mcp__linear-server__save_issue({id: "TEAM-123", duplicateOf: "TEAM-124"})
→ issue auto-transitions to state "Duplicate" with statusType "duplicate"
```

Setting `duplicateOf` alone is sufficient — Linear creates the relation AND transitions the state in one operation. The explicit `state` parameter is redundant and triggers the validation race.

**Practical rule:** Never pass both `state: "Duplicate"` and `duplicateOf` together. Pass only `duplicateOf` and let Linear handle the state transition.

**Caught 2026-05-29** while merging TEAM-123 into TEAM-124 during a Linear backlog grooming pass.

---

## 5. Editing a description re-anchors (corrupts) inline comments

**Broken:** `save_issue({id, description})` does a *full-body replace*. Any **inline** comment (a `list_comments` entry with non-null `quotedText`) anchored to text you change gets re-anchored to the nearest surviving text — Linear serializes the anchor as a `<linear-comment id=... resolved=...>` range inside the markdown, so the tags reappear, often splattered word-by-word, on every subsequent save:

```
save_issue({id: "TEAM-123", description: "<rewrite that deletes the anchored text>"})
→ stored body now contains:
  * Full-app<linear-comment id="..." resolved="true"> </linear-comment>host port is 4280 ...
```

Re-saving clean markdown does **not** remove them — the comment entity owns the range and re-injects it each time. Stripping the tags from the body string is unreliable for the same reason.

**Working — two halves:**

- **Prevention:** keep the *exact* anchored substring intact. Fetch the raw body (tags included), edit *around* the `<linear-comment>` ranges, never delete or reword the text a live comment points at.
- **Cure:** the only way to remove the tags is to **delete the inline comment itself** (resolving it is not enough — resolved comments still serialize their anchor). The MCP surface has **no delete-comment tool**, so deletion requires the Linear UI (or a raw GraphQL `commentDelete` mutation outside MCP). Plan around this: if a description rewrite must drop anchored text, expect to clean up the orphaned tags by hand in the UI.

**Cause:** same class as Atlassian's Confluence MCP `updateConfluencePage` (atlassian-mcp-server#54) — the programmatic API replaces whole content instead of structurally diffing the way the web editor does, so inline-comment anchors don't survive. Cross-platform MCP limitation, not Linear-specific.

**Practical rule:** treat text under a live inline comment as immutable. To capture a resolved decision that started as an inline comment, write the resolution into a *new* section and delete the inline comment in the UI — don't rely on editing the anchored text away.

**Caught 2026-06-03** during `spec-flow:draft` (a since-retired skill) on TEAM-123, replacing an Open-questions section that two resolved inline comments were anchored to.

---

## 6. `project: ""` is a silent no-op; clear with `project: null`

**Broken:**

```
mcp__linear-server__save_issue({id: "TEAM-123", project: ""})
→ success-shaped response; issue still assigned to its project
```

Passing an empty string for `project` is a **silent no-op** — no error, no change.

**Working:**

```
mcp__linear-server__save_issue({id: "TEAM-123", project: null})
→ project cleared
```

Pass JSON `null`, not the string `"null"`. The hosted MCP's `save_issue` schema types `project` as `string | null`, documented as "Null to remove".

**Cause:** The tool treats an empty/falsy string as "not provided"; only JSON `null` means "remove".

**Practical rule:** Clear a project with `null`, never `""`. Verify with a re-query, since the save response may show the pre-write issue (§7).

**Caught 2026-06-05** during the weekly grooming pass, while unfiling a ticket at a time when the plugins expected a standing Parking Lot project; `ndr:81zdt0` later retired that rule.

**Corrected 2026-11-12:** `project: null` cleared the project on 9 tickets during the clr project re-split, confirmed by a `list_issues` by project.

---

## 7. `save_issue` can return the pre-write issue

**Broken:**

```
mcp__linear-server__save_issue({id: "TEAM-123", project: "New Project"})
→ response shows the old project and an updatedAt from before the call
```

An update (moving a project, adding a label) can return the old project or labels and a pre-call `updatedAt`, although the write landed.

**Working:** Re-query with `get_issue` (or `list_issues` filtered by the field, e.g. by project) and compare the field you wrote. An unchanged `updatedAt` alone proves nothing.

**Cause:** Unknown; observed on the hosted `linear-server` MCP.

**Why it bites:** A caller that trusts the response retries writes that already succeeded, or reports a failure that didn't happen.

**Practical rule:** Treat an unchanged field in the save response as "unverified", not "failed". Never retry before re-querying.

**Caught 2026-11-12**, about 17:05-17:15 UTC, during the clr project re-split: nine `save_issue` calls (eight project moves and one label add) returned stale data; re-querying showed every write had landed.

---

## Reporting new gotchas

When a new silent-failure mode surfaces:

1. Reproduce it (capture the broken call shape + the actual response).
2. Identify the working shape and the underlying cause.
3. Add a numbered section here following the same template (broken / working / cause / context).
4. Note the discovery date and the calling skill so future readers can cross-reference.
