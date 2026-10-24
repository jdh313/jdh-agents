# Software selection

A portable procedural skill for choosing software worth adopting, rather than
returning the first project whose feature list matches. Defaults favor suitable
modern solutions with credible evidence of use, testing, or staying power—not
established incumbents or fashionable newcomers automatically.

## When it applies

- Explicit research, comparisons, adoption reviews, and replacements.
- Independent selection of a new dependency or tool during implementation, with
  effort proportional to risk.
- Not merely using a tool the user or project has already selected.

The skill verifies fit, maintenance, adoption, testing/maturity, continuity, and
material adoption risks. It uses no universal star-count or release-age cutoff.
Thin adoption needs investigation and explanation; promising newcomers can win
when their advantage and remaining uncertainty are explicit.

Responses lead with a recommendation, use a small shortlist where useful, cite
decision-driving evidence, and distinguish facts, project claims, and judgment.
For each shortlisted option, comparisons show popularity/adoption signals
(including GitHub stars where applicable), release or meaningful activity dates,
a concise health assessment, and when the evidence was checked. Unavailable or
unhelpful metrics are explained rather than silently omitted.
Routine implementation choices get a brief explanation, not a full research report.

## Requirements and use

Needs host-provided access to current search and primary sources for verified
current recommendations. No particular search vendor, model provider, account,
MCP server, runtime dependency, or executable extension is required by the skill.
When evidence is inaccessible, the result must be qualified as provisional.

Author source is `skills/software-selection/SKILL.md`. AgentForge compiles the
standalone Pi definition `PACKAGE.pi.yaml` into
`packages/pi/software-selection/` from the repository root:

```sh
scripts/pi-packages.sh compile
scripts/pi-packages.sh check
```

Activation is separate and explicit. From the repository root:

```sh
pi install "$PWD/packages/pi/software-selection"
```

After activation and reload/restart, invoke `/skill:software-selection` or let
the agent select it from its description. Loading instructions explicitly for a
one-off trial does not verify automatic discovery or activation.

No Claude/Codex marketplace enrollment is introduced in this first version.
The source uses portable skill frontmatter; packaging for another runtime and
its acceptance remain separate work.

## Verification boundary

AgentForge checks packaging, frontmatter, and generated-output consistency—not
recommendation quality or automatic invocation. Behavioral evaluation is pending.
The first manual use will research how to evaluate the skill; that is a smoke
trial, not a measured improvement over a baseline.

Future behavioral checks should cover fit mismatch, abandonment despite fit,
credible modern newcomers, mature quiet libraries, low-adoption niches, missing
evidence, useful clarification, concise implementation-time choices, and tasks
where the skill should not activate. Reporting quality must be assessed
separately from research/decision quality. No eval framework is selected here.
