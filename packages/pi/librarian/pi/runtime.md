# Pi runtime mapping - Librarian

Librarian skill bodies and role procedures are canonical across runtimes and
name Claude routes. On Pi, use the corresponding capability from this table.
This supplies procedures, not permission enforcement or full runtime parity.
Do not edit `RUNTIME.md` for Pi; it ships to Claude and Codex.

| Capability | Claude Code | Pi |
|---|---|---|
| Load a skill | `Skill` tool | Read the advertised SKILL.md path with `read`; operator invocation is `/skill:name` |
| Named vault role | `@vault-reader` / `@note-editor` / `@vault-curator` / `@vault-inspector` | A pi-subagents agent of the same filename, only if installed (see README); otherwise run the role's procedure inline |
| Same-role follow-up | `SendMessage` | `steer_subagent` / `get_subagent_result` on the returned handle, per the active schemas |
| Ask the user | `AskUserQuestion` | Ordinary chat, recommended option first; wait for the answer |
| Obsidian MCP `mcp__obsidian-mcp__*` | Native MCP tools | `pi-mcp-adapter` `mcp` proxy tool (server `obsidian-mcp`), or the tool promoted via `directTools`; else `obsidian-cli vault=<name>` |
| Plugin references `${CLAUDE_PLUGIN_ROOT}` | Native root | Installed package root derived from the active SKILL.md path (below) |

## Plugin root resolution

`${CLAUDE_PLUGIN_ROOT}` is emitted literally. Derive the installed package
root from the active SKILL.md path (`<root>/skills/<name>/SKILL.md`): three
`dirname` calls. Do not guess a cache path or use the authoring checkout.
Pass the absolute root to roles in a `## Runtime context` section. Bundled
references live under `<root>/references/`.

## Obsidian MCP on Pi

Skill and role bodies keep canonical `mcp__obsidian-mcp__*` names. Those tool
IDs do not exist on Pi. Reach the same operations through the `mcp` proxy tool
(server `obsidian-mcp`) or a `directTools` promotion, or use `obsidian-cli`
as the same bodies already do. Child roles get `mcp` in `targets.pi.tools` only
where the Claude role used an MCP tool; verify the active session actually
exposes it. This package changes no user Pi settings.

## Declared limitations

- **Read-only roles are advisory.** vault-reader and vault-inspector need
  `bash` to run `obsidian-cli`, and `bash` can write. The Claude
  `Bash(obsidian-cli *)` pattern restriction has no Pi equivalent, so the
  read-only guarantee is procedure text, not enforced.
- **`mcp` reaches every server.** The pi-mcp-adapter `mcp` proxy is one tool
  for every configured MCP server, so a role granted `mcp` (vault-reader
  included) can call Obsidian write tools and any other server's tools. The
  Claude per-tool MCP allowlist has no Pi equivalent; the restriction is
  procedure text. An `obsidian-mcp` server must also be configured in Pi's
  MCP settings before `mcp` reaches Obsidian at all.
- **Command scoping dropped.** All four roles lose `Bash(obsidian-cli *)`
  scoping; `bash` is unrestricted in the child.
- **vault-curator memory.** The Claude `memory: project` grant is stripped;
  no per-agent memory on Pi.
- **Model and effort.** Claude `model` is stripped (AgentForge warns). Choose
  the model per dispatch; `effort` maps to thinking level.
- **maxTurns is a default.** pi-subagents lets the caller replace `max_turns`,
  so it is not a ceiling.
- **Body not rewritten.** Role bodies still mention `${CLAUDE_PLUGIN_ROOT}` and
  `mcp__obsidian-mcp__*`; AgentForge warns about it (no `targets.pi.body`
  override). Apply this table instead.
- **Skill bodies not rewritten.** Compile warns that several skills still use
  `${CLAUDE_PLUGIN_ROOT}` or `mcp__obsidian-mcp__*` and that Claude-only
  frontmatter (`allowed-tools`, `context`, `agent`) is stripped. The skills stay
  canonical; apply the table above.
- **Roles are not package-registered.** Plugin install alone registers no
  agent; unknown types silently fall back to general-purpose in core.
- **Version drift.** AgentForge pins pi-subagents 23.2.0; 26.0.1 is in use.
  Unverified against the newer release.
- **No runtime acceptance.** Static compile/check and render only.
