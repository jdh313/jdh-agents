# Librarian in Pi - experimental standalone package

`../PACKAGE.pi.yaml` projects the canonical Librarian skills, unchanged, as the
Pi package **librarian-pi** (independent version 0.1.0). Canonical
`PACKAGE.yaml` metadata and the Claude/Codex workflows are unaffected. No
marketplace enrollment, native extension or permission guard. The four vault
agent roles are NOT in this package; see "Agent roles" below.

## Operator prerequisites

- Pi 1.1.0 and the Obsidian vault "Loose Ends" with `obsidian-cli` on PATH.
- Delegation to the vault roles needs `@gotgenes/pi-subagents`. AgentForge
  2.0.1 (this repo's compiler pin) documents 23.2.0; the version currently in use here is
  26.0.1. The pin is the version AgentForge was exercised against, so treat the
  newer release as unverified: check the active `subagent` tool schemas and
  available types rather than assuming 23.2.0 behavior.
- Optional Obsidian MCP: `pi-mcp-adapter` with an `obsidian-mcp` server. Not
  required; `obsidian-cli vault=<name>` is the portable route. See `runtime.md`.

## Compile and check (does not activate)

From this source repository. `scripts/pi-packages.sh` runs the same pinned,
hash-verified compiler as the marketplace (`scripts/agentforge.sh`):

```sh
scripts/pi-packages.sh compile
scripts/pi-packages.sh check
```

Output is the committed snapshot `packages/pi/librarian/`: generated
package.json, the skill roots, `references/`, and `pi/README.md` plus
`pi/runtime.md`. Commit regenerated output with source changes.

## Agent roles (separate install)

AgentForge's Pi package compiler refuses agent artifacts, and pi-subagents only
discovers agents in `~/.pi/agent/agents` and `<cwd>/.pi/agents`. Each
`plugins/librarian/agents/*.md` therefore carries `targets.pi.tools` (Pi tool
names) and installs as a leaf artifact. Each role needs its own `AGENT.md`
source directory; with the agent file copied there, run per role:

```sh
scripts/agentforge.sh artifact install \
  <dir-containing-AGENT.md> --target pi --scope user
```

This writes into `~/.pi/agent/agents/`. Installing is your action: nothing in
this repository runs it. To preview without installing, use
`scripts/agentforge.sh artifact render <dir> --target pi --out <scratch-dir>`.

Per-role Pi tools (the allowlist is enforced by Pi):

| Role | Pi tools |
|---|---|
| vault-reader | read, bash, mcp |
| vault-inspector | read, bash, grep, find |
| note-editor | read, edit, bash, mcp |
| vault-curator | read, edit, bash, mcp |

## Explicit invocation after separate operator activation

For a one-session trial without settings changes (set OUT to the absolute path
of this repository's `packages/pi/librarian`):

```sh
pi -e "$OUT"
# In Pi, for example:
# /skill:wiki-query <question>
# /skill:vault-inspect
```

For an explicitly chosen durable install, you may run `pi install "$OUT"`
(local packages load in place, not copied; recompile and reload after source
changes). Nothing here installs packages or changes settings automatically.
Avoid also loading the unprojected canonical skills, which carry Claude
instructions.

## Limits

Compile/check evidence is static only. No formal runtime acceptance, paid-model
trial or live vault write was performed. See `runtime.md` for the mapping and
declared limitations.
