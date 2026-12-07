# Standalone Pi packages

This directory holds committed generated Pi packages, not a Pi marketplace.
Author source under `plugins/<name>/`; its adjacent `PACKAGE.pi.yaml` declares
what ships. Never hand-edit the generated package subdirectories.

| Package | Source definition | Invocation |
| --- | --- | --- |
| Craft | `plugins/craft/PACKAGE.pi.yaml` | `/skill:craft-grill`, `/skill:craft-domain-modeling`, `/skill:craft-grill-with-docs`, `/skill:craft-prototype`; see [Craft in Pi](craft/pi/README.md) |
| EM | `plugins/em/PACKAGE.pi.yaml` | `/skill:em-scope`, `/skill:em-lead` |
| Librarian | `plugins/librarian/PACKAGE.pi.yaml` | `/skill:wiki-query`, `/skill:vault-inspect`, and the other vault skills; roles install separately (see its `pi/README.md`) |
| PM | `plugins/pm/PACKAGE.pi.yaml` | `/skill:pm-author`, `/skill:pm-groom`, and five other [Linear planning skills](pm/pi/README.md) |
| Workspaces | `plugins/workspaces/PACKAGE.pi.yaml` | `/skill:workspaces`; opt-in native jjx provider |
| Software selection | `plugins/software-selection/PACKAGE.pi.yaml` | `/skill:software-selection`; current-source research, no vendor-specific tools required |

## Rebuild and check

From the repository root:

```sh
scripts/pi-packages.sh compile
scripts/pi-packages.sh check
```

The script runs the same pinned, hash-verified AgentForge release
(`scripts/agentforge.sh`, currently v2.0.1) as the marketplace compiler; no
source checkout or Bun is needed. `AGENTFORGE_BIN` and `AGENTFORGE_PROJECT` are
unverified escape hatches for working on AgentForge, never the merge gate.

Every `plugins/*/PACKAGE.pi.yaml` builds into its corresponding
`packages/pi/<name>/`. Each package subdirectory is an owned snapshot replaced
on compilation; keep dependencies, settings, and other consumer data elsewhere.
`check` does not write or execute extensions. Removing/renaming a definition
requires explicitly reviewing and removing its old publication; the script does
not silently prune orphan package directories.

Pi outputs live outside `marketplaces/` because the marketplace compiler owns
and replaces that separate snapshot. Commit source changes and regenerated Pi
output together. This README is maintained documentation outside the generated
package roots.

## Activation is separate

Dotfiles/Pi settings should reference these packages, not duplicate their code.
From this repository, explicit local installation is:

```sh
pi install "$PWD/packages/pi/workspaces"
pi install "$PWD/packages/pi/em"
pi install "$PWD/packages/pi/pm"
pi install "$PWD/packages/pi/craft"
pi install "$PWD/packages/pi/software-selection"
```

These commands are examples, not run by compilation/checking. Local packages
load in place: rebuilding affects the next load. Keep the checkout at a stable
path and restart/reload Pi after rebuilding. Do not load both authoring source
and generated packages; that can duplicate extensions or collide skill names.

Load the separately installed `@gotgenes/pi-subagents` before Workspaces.
Workspaces defaults to **no isolated agent types**; review its
[`pi/README.md`](workspaces/pi/README.md) before supplying `--jjx-workspaces`.
EM's prerequisites, invocation, and working-time runtime trial expectations are
in its [`pi/README.md`](em/pi/README.md). Packaging alone does not prove runtime
behavior. No automatic installation, trust change, or dedicated E2E gate is
introduced here.
