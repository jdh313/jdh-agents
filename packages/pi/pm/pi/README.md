# PM in Pi

PM for Pi is a standalone skills package. It projects seven `pm-` entry points and ships the shared workflows, references, and inline `linear-ops` procedure. It doesn't install a Linear connector, a subagent, or an extension, and it doesn't change the Claude or Codex publications.

## Try it in one session

From your working repo, point Pi at the generated package in your `jdh-agents` checkout:

```sh
pi -e /path/to/jdh-agents/packages/pi/pm
```

| Skill | Use it for |
| --- | --- |
| `/skill:pm-author` | Shape and file one ticket |
| `/skill:pm-intake` | Triage and route an incoming request or idea |
| `/skill:pm-lead` | Plan or prioritize a body of work |
| `/skill:pm-breakdown` | Slice a known plan into tickets |
| `/skill:pm-chart` | Map decisions and blockers when the route is unknown |
| `/skill:pm-groom` | Review backlog drift and apply an approved batch |
| `/skill:pm-to-questionnaire` | Draft a questionnaire for someone else to answer |

Use your authorized Linear MCP connection for Linear workflows. NDR, the user-level `linear` skill, and librarian/vault access are separate capabilities. See [the runtime adapter](runtime.md) for capability gaps, write verification, and approval behavior. The inline procedure is not a tool sandbox.

If you want to keep the package active, run `pi install /path/to/jdh-agents/packages/pi/pm`, then restart or reload Pi. A local package is loaded in place; keep the generated directory at a durable path. Don't load the unprojected PM sources as Pi skills.

## What was tested

Pi 1.8.0 discovered all seven entry points. With a local Linear MCP fixture, `pm-author` created and re-read a ticket, and `pm-groom` made no writes before approval, then verified only the approved duplicate and its comment. The live connector was checked read-only. Project creation, chart and breakdown handoffs, and optional integrations were not exercised end to end.

## Maintain it

Edit the shared procedures in `plugins/pm/skills/`, and make Pi-only changes in `plugins/pm/pi/`. The published `workflows/` files are byte-for-byte copies of the shared procedures; Pi discovers only the `pm-` wrappers under `skills/`. Regenerate with `scripts/pi-packages.sh compile` and verify with `scripts/pi-packages.sh check`. Commit the source and generated package together.
