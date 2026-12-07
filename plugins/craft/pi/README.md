# Craft in Pi

Craft for Pi is a standalone skills package for interviewing, domain modeling, and throwaway prototypes. It has no extension, subagent registration, or service connector. This is the set PM Chart composes with, not the whole Craft plugin.

## Try it in one session

From the project you want to work on, load the generated package from your `jdh-agents` checkout:

```sh
pi -e /path/to/jdh-agents/packages/pi/craft
```

| Skill | Use it for |
| --- | --- |
| `/skill:craft-grill` | Interview one decision at a time, checking facts before asking |
| `/skill:craft-domain-modeling` | Stress-test terms and maintain the project glossary |
| `/skill:craft-grill-with-docs` | Combine the interview with code, glossary, and decision grounding |
| `/skill:craft-prototype` | Explore a state model or compare UI variants with a local demo |

To compose with Chart, add `-e /path/to/jdh-agents/packages/pi/pm` and start `/skill:pm-chart`. PM and Craft are independently loaded; neither activates the other. Use PM's authorized Linear connector for live Chart operations. Chart can publish or claim work as part of its workflow; use an offline fixture with no connector to try the handoffs without writes. Craft itself does not publish or resolve Linear tickets. NDR is separate: without a capture workflow, Craft can return a decision draft, not an atom. See the installed `RUNTIME.md` (authored as `plugins/craft/pi/runtime.md`) for the handoff map and write boundaries.

For persistent activation, explicitly run `pi install /path/to/jdh-agents/packages/pi/craft` and restart or reload Pi. Local packages load in place; use a durable checkout path. Do not install the unprojected Claude/Codex skills as Pi skills.

## Verify without service writes

From `jdh-agents`, run `python3 scripts/tests/check_craft_pi.py` with Pi on PATH. The smoke check starts the real Pi command loader with a temporary home, no tools, no MCP, and no prompts. It checks the four Craft commands alone and alongside PM, their installed paths, and the packaged handoff guides. It does not run an interview or score a model.

For a workflow trial, use a disposable repository and load only these packages in an isolated Pi configuration with MCP disabled. Use a fixture with a `CONTEXT.md` that defines **Hold** as a temporary claim on a time slot and code that expires the hold after ten minutes:

1. Ask Chart to draft a decision map for extending holds to groups, with no publication. The destination interview should use `craft-grill` and `craft-domain-modeling`: read the ten-minute rule, ask one frontier question with a recommendation, and wait instead of guessing the operator's answer. Keep dependencies whose facts are missing out of the current question.
2. Try `craft-grill-with-docs` on the draft plan. Use the same code and glossary to distinguish Hold from a confirmed **Booking**. Only after the operator agrees the definition and authorizes glossary maintenance, add it to the fixture `CONTEXT.md`; otherwise show a draft. Without NDR capture, leave a draft for a qualifying trade-off, not an ADR or an atom.
3. Select `craft-prototype` for “Can an expired Hold become a Booking?” Check that it picks `LOGIC.md`, produces an in-memory HTML demo, and keeps the expired state on a late confirmation. Ask for a verdict without promoting, publishing, or linking the demo. For a visual question instead, expect `UI.md`, fixture data, and switchable, structurally distinct variants.

Initial verification used Pi 1.8.0 for discovery and a manual scratch-repo walkthrough of the first three cases above with simulated answers. The logic fixture confirmed a timely Hold becomes a Booking and a late confirmation stays Expired. The UI guide was checked for packaging only; model-driven interviews, UI browser behavior, live NDR capture, and end-to-end Linear handoffs were not exercised.

## Still unported

| Surface | What a later port needs to check |
| --- | --- |
| `tdd`, `diagnose` | Shared architecture vocabulary and test references; NDR grounding, diagnosis scripts, and safe local repro loops |
| `zoom-out`, `wait-what`, `quiz-me` | Preserve explicit invocation; verify the existing selection, explanation, and one-question-at-a-time contracts in Pi |
| `design-by-stories`, `interrogate-model` | Map the planning and adjudication tools, grounding, explorer and PM/NDR handoffs, and supporting reports |
| `improve-codebase-architecture`, `grok` | Replace or provide addressable explorers and parallel alternatives where needed; verify NDR, vault access, and durable records for `grok` |
| `derive-conventions`, `screen-critique` | Carry over explicit rule adjudication and `CONVENTIONS.md` precedence; verify access to screenshots and nearby screens, and the read-only critique flow |
| `resolve-conflicts`, `wizard` | Exercise Git and jj conflicts in fixtures with read-only GitHub/Linear/NDR grounding; safely verify the wizard template and secret-handling contract |
| `infra-review`, `lucid-architecture-diagram` | Map Atlantis/GitHub/scanner and Lucid MCP capabilities, and verify posting approval and diagram read-back using fixtures before real writes |
| `house-style-reviewer`, `comment-reviewer`, `copy-reviewer` | Decide whether to expose inline procedures or register roles; verify read-only advisory behavior and isolation separately. Codex's `setup-codex-agents` lifecycle is not a Pi installer. |

## Maintain it

Change shared procedures in `plugins/craft/skills/` only when the change should also apply to Claude/Codex. Pi-only behavior and entry points live in `plugins/craft/pi/`; `PACKAGE.pi.yaml` selects the published files. AgentForge copies the selected skill directories (including their attribution and guides) under `workflows/`, which is not a discovery path, and publishes the Pi runtime adapter as `RUNTIME.md`. Run `scripts/pi-packages.sh compile` and `scripts/pi-packages.sh check`; commit source and generated output together.
