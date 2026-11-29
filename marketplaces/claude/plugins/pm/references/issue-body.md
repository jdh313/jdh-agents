# Issue body

What the text of a work item says, in any tracker: its title and its body.
Tracker-agnostic by construction: this file names *slots*, and each host
renders them its own way. Nothing here knows what Linear is. It is the single
source of truth for ticket text; no tracker template duplicates it.

A ticket is a work order for one unit of work. It has two readers, who read to
two depths:

- **The skim reader** is a person at grooming, or a person coming back weeks
  later having forgotten the context. They read the title and the first line,
  and decide in about ten seconds. The title and the aim must stand alone for
  them.
- **The executing reader** is an agent, or a person, picking the ticket up
  cold. They read the whole body, cannot ask the author what was meant, and act
  on what is written. Everything below the aim is for them.

Fields the tracker already models natively -- status, priority, assignee,
labels, estimate, dates, relations -- are never restated in the body. A slot
exists only where no tracker carries the content as a first-class field.

## The slots

In order. The title and the aim are expected on every ticket; acceptance
criteria are expected once work can start. Every other slot is present only
when it has something to say.

| Slot | Obligation | Carries |
|---|---|---|
| title | every ticket | one plain sentence: the problem, or the outcome |
| aim | every ticket | one line: the end state someone could observe |
| `## As found` | optional; expected on a defect | the system before this work, with one dated instance |
| `## Acceptance criteria` | expected at status >= Todo | one observable criterion per top-level bullet |
| `## Constraints` | only when one exists | what bounds the work or must stay unchanged, and why |
| `## Approach` | only when it has a basis | a checked direction, or a stated preference |
| `## Open questions` | Backlog only | what the author has not resolved yet |

### title

One plain sentence that names its own subject. No area prefix, no
conventional-commit prefix, no ticket marker.

- **A defect's title states what goes wrong.**
  `Opening a clr flight rewrites commits in other workspaces`
- **Any other ticket's title states the outcome**, what exists or holds once it
  ships. `ndr status reports a stale grounding rule`

The title never names the mechanism. A title that repeats the planned fix is
wrong the moment the fix changes, and it hides the cost from the skim reader.
Name the tool or component inside the sentence when the reader would otherwise
need a label to know what the ticket is about: labels are not always shown
where a title is.

### aim

The first non-empty line of the body. **No heading.** One sentence, present
tense, stating the end state someone could observe -- not what will be done,
and not how.

> Opening a flight leaves every other workspace's commits untouched, and the
> new workspace holds only what is on `main@origin`.

It is the only slot addressed positionally rather than by heading, because a
heading above a single sentence is heavier than the sentence. Hosts with a
one-line text field map the aim to it, where it becomes queryable.

The title and the aim are a pair. On a defect the title says what is wrong and
the aim says the same thing fixed, so two lines give the skim reader the cost
and the outcome. Write the aim even when the title seems to cover it.

### `## As found`

The system as it is before this work: what happens today, shown by **one
concrete instance** -- a date, the command or action, and the observed result.
It also says where the behavior lives, as a file and symbol, when the author
knows.

- **Facts only.** What was observed goes here. A guess about the cause is not
  an observation; see `## Approach`.
- **Two or three sentences.** A longer history serves neither reader.
- **A reproduction is runnable, or left out.** A command or script that
  reproduces the problem earns its place. A prose walk-through of steps does
  not; the dated instance already says what happened.
- **Version and environment** go here when the behavior depends on them.

"As found" means the system, not the ticket. Progress on the work belongs in
the tracker's status and comments.

Omit the section when there is nothing to observe. On a ticket that is not a
defect, an empty `## As found` is often a sign the work has no trigger yet, and
that it belongs in the backlog.

### `## Acceptance criteria`

What must be observably true for the work to be accepted. A third party can
check each criterion without asking the author what was meant.

**One criterion is one top-level bullet.** Each takes whichever of three forms
fits it, and one ticket may mix them:

- **A plain statement**, the default, for an unconditional result.

  ```
  - Re-delegating a ticket whose workspace already exists resumes it with its commits intact.
  ```

- **An EARS sentence**, when one trigger must produce one response from a
  clear system: "When <trigger>, the <system> shall <response>."

  ```
  - When the tower delegates a ticket, it shall rewrite no commit that another workspace sits on.
  ```

- **Given / When / Then**, when the result depends on a starting state. Given
  is the top-level bullet, When nests under it, and Then nests under When.

  ```
  - Given the main checkout has commits that are not on `main@origin`
    - When the tower opens a new flight workspace
      - Then the workspace's parent is `main@origin`
  ```

Which form to use is the author's call. Nothing audits the form.

- **Requirements, not tasks.** A criterion states behavior, never a step to
  perform.
- **Add the check where one exists.** A command, a test name or a URL, after a
  colon at the end of the criterion. Never invent one to fill the space.
- **Two to five criteria.** More usually means more than one ticket.

Bad:

- ~~Auth works correctly.~~ (no observable signal)
- ~~Tests pass.~~ (which tests?)
- ~~Update the handler.~~ (a task, not a result)

Backlog items may omit the section. Promotion past Backlog is where it is
expected -- enforced as a review prompt at grooming, never as a hard gate on
creation. A ticket that cannot state its acceptance criteria is usually one
whose scope is not yet settled, and that is the finding, not a lint failure.

### `## Constraints`

What limits how the work can be done. One bullet per constraint. It is the
same section a project description has (`project-description.md`), at the
grain of one ticket, and it holds two kinds of bullet:

- **Something the work must leave unchanged or keep true**, with the reason.
- **A fact that bounds the work**, with its consequence: a system limit, a
  required access, a deadline and what happens on it.

```
- Leave the rework replacement path unchanged: it already resumes without rebasing.
- The upstream API issues no refresh tokens on the current plan, so a session cannot outlive its access token.
```

A decision already made is cited by its `ndr:` reference, never restated. A
constraint the whole project carries stays in the project description; the
ticket repeats it only when this ticket is where it bites.

Write only the constraint an implementer would otherwise get wrong. Nothing
obvious, nothing the repo's own instruction files already say, and nothing an
acceptance criterion already states. Omit the section when there is none.

### `## Approach`

The direction the author wants taken. Absent by default. It is present only
when the author has **checked** a direction, or **cares which** of several
valid approaches gets picked.

```
- Open a new workspace with `jjx open <slug> --from main@origin`. Checked: `--from` starts from the revset, not the working copy (`jjx open --help`).
```

- **State it plainly.** No "consider", "probably" or "one option". Something
  the author is unsure of is an open question, not a soft bullet.
- **Every bullet carries its basis**: `Checked: <how>`, `Preference: <why>`, or
  `Not checked: <what is unknown>`. The basis tells the reader how far to
  trust the bullet.
- **Ruled-out directions** go here too, with the reason, so the next person
  does not re-walk them.
- **Two or three bullets.** This is a direction, not a plan.

The acceptance criteria and the constraints bind; the approach serves them.
When the code contradicts an approach bullet, the executor meets the criteria
another way and says in its report where it departed and why.

### `## Open questions`

What the author knows is unresolved and has not answered. **Allowed only in
Backlog.** It is where a half-formed ticket is honest about being half-formed,
and it tells the skim reader why the ticket cannot be pulled in yet.

Moving a ticket to Todo means every question was answered into another slot,
or split off as its own ticket that blocks this one. A ticket at Todo or later
that still carries the section is not ready, and grooming flags it.

Questions the implementer raises while working are not this section; they are
comments.

## Fill guidance by type

The slot set never changes. What changes is what each slot should contain,
keyed off the ticket's type label. A ticket that changes type mid-flight --
a decision that turns out to need evidence first -- is refilled, never
restructured.

| Type | title | aim | `## As found` | `## Acceptance criteria` |
|---|---|---|---|---|
| Feature / Improvement | the outcome | what holds once it ships | what cannot be done today, and what that cost | the shipped, observable behavior |
| Bug | what goes wrong | the same thing, fixed | one dated instance: action, expected, actual, how far it reaches | the fixed behavior, plus a regression criterion |
| Spike | the question | the question, stated as a question | why the unknown blocks something | the finding is written up -- never merged code |
| Decision | the fork | the fork being closed | what stays blocked while it is open | the decision is captured in the durable record and linked here |
| Docs / Chore | the end state | what becomes true | often omitted; the aim usually carries it | the observable end state |

### Defects

A defect is the type whose content diverges most, and it is still the same
slots. The canonical bug-report elements are not extra sections; each one
already has a slot that wants it.

| Canonical element | Slot | Why there |
|---|---|---|
| A runnable reproduction | `## As found` | the primary evidence that something is wrong |
| Expected vs actual | `## As found` | the same evidence, stated as a gap |
| Blast radius, frequency, duration undetected | `## As found` | part of what was found |
| Environment, version, build | `## As found` | only when the behavior depends on it |
| Suspected cause | `## Approach` | a direction, marked `Not checked` |
| What was already ruled out or hand-patched | `## Approach` | stops the next person re-walking it |
| The fix plus a regression check | `## Acceptance criteria` | a defect is not done when it stops reproducing by hand |

**Separate fact from speculation.** "The rule file was two versions behind" is
an observation and belongs in `## As found`. "The cause is probably the init
path" is a guess; it belongs in `## Approach`, marked `Not checked`. Mixing
them costs the reader the ability to tell which is which.

A defect found in work that has not yet shipped is usually not a ticket at
all: it is part of finishing the work that produced it. Open a defect ticket
when the broken behavior has already been accepted as done.

### Spikes and decisions

A **spike** states its timebox in the tracker's own estimate or duration
field, in hours -- not in the body, and never as story points. Its acceptance
criterion says what finding ends it.

A **decision** ticket tracks the work of making the call. The reasoning does
not live in the ticket: it goes to the durable decision record, and the ticket
links to it. A ticket is a unit of work and gets closed; a decision outlives
the work that produced it.

### Adding a type later

A new type earns **fill guidance** -- a row in the table above. It earns a
**new slot** only when it must carry something no existing slot can hold.

## Cross-references

Reference other tickets and durable decision records **inline, where the claim
is made**, not in a dedicated section. A references section collects links
away from the sentences that needed them.

## Rendering

The slots are the contract. How a host stores them is the host's business.

**Markdown-blob hosts** (any tracker whose body is one rich-text field):
render the aim as the first line, and each remaining slot as an `##` heading
with the exact spellings above. Heading text is load-bearing -- tooling that
audits a ticket matches on `## Acceptance criteria` literally.

**Typed-field hosts** (any tracker modeling fields separately): map each slot
to its own field where one exists, since content inside a rich-text blob is
usually invisible to that tracker's query and cross-reference layer. Map the
aim to a one-line text field. Where no field exists for a slot, fall back to
the heading rendering inside the description.

## Retired headings

Tickets written before this shape use four headings that no longer exist. A
ticket carrying any of them is in the old shape and is due a rewrite; it is not
malformed in any other sense.

| Retired heading | Where its content goes now |
|---|---|
| `## Why now` | `## As found` |
| `## Sketch` | `## Approach`, each bullet given a basis; an undecided item becomes an open question or its own ticket; a scope limit becomes a constraint |
| `## Done when` | `## Acceptance criteria` |
| `## Context` | no single home: version and environment to `## As found`; what was checked or ruled out to `## Approach` |

`## Done when` is retired on **tickets only**. A project description keeps its
own `## Done when` (`project-description.md`): it states the end of a bounded
outcome, where a ticket's criteria state what makes one unit of work
acceptable.

## Anti-conventions

- **No section restating a native field.** No status, priority, assignee, or
  blockers in prose. They go stale the moment someone edits the real field.
- **No free-form notes or context section.** It serves no reader, and it is
  where stale text collects.
- **No prefix on a title.** No `Area:`, no `feat:` / `fix:` / `chore:`, no
  `D# --`. The type label says which kind of ticket it is.
- **No tracker issue IDs in source code, comments, or decision records.**
  References run ticket to code, not code to ticket.
- **No empty slot left as a heading.** Omit the section.
- **No hedged approach.** State it with its basis, or leave it out.

## See also

- **`issue-shape.md`** — the required-field checklist for a well-formed ticket
  (project, priority, labels) and the audit grooming runs against this file.
  That file covers the fields *around* a ticket; this one covers its text.
- **`project-description.md`** — the same job one layer up: a project's
  standing brief.
- **`layer-policy.md`** — the layers above a ticket (milestones, projects).
- **`linear`** (the user-level skill, when installed) — Linear-specific mechanics: label values, status
  flow, MCP call patterns, priority semantics. It defers to this file for the
  title and the body and carries no template of its own.
