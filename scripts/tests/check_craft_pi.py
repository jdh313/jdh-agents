#!/usr/bin/env python3
"""Smoke-check generated Craft discovery and bundled handoffs without a model."""

import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[2]
CRAFT = ROOT / "packages/pi/craft"
PM = ROOT / "packages/pi/pm"
SKILLS = {"grill", "domain-modeling", "grill-with-docs", "prototype"}


def discover(*packages):
    with TemporaryDirectory() as tmp:
        home = Path(tmp) / "home"
        home.mkdir()
        result = subprocess.run(
            ["pi", "--mode", "rpc", "--agent-dir", str(Path(tmp) / "agent"),
             "--offline", "--no-approve", "--no-mcp", "--no-tools",
             "--no-session", "--no-extensions",
             *(arg for package in packages for arg in ("-e", str(package)))],
            cwd=tmp,
            # Do not inherit provider credentials or resource paths.
            env={"HOME": str(home), "PATH": os.environ["PATH"]},
            input=b'{"id":"discover","type":"get_commands"}\n',
            capture_output=True,
            check=True,
            timeout=30,
        )
        assert b"collision" not in result.stderr.lower(), result.stderr.decode()
        for line in result.stdout.split(b"\n"):
            if not line:
                continue
            response = json.loads(line)
            if response.get("id") == "discover":
                assert response["success"], response
                return response["data"]["commands"]
        raise AssertionError(f"Pi did not return commands: {result.stderr.decode()}")


def main():
    craft_paths = {
        f"skill:craft-{name}": CRAFT / "skills" / f"craft-{name}" / "SKILL.md"
        for name in SKILLS
    }
    for packages in [(CRAFT,), (CRAFT, PM)]:
        commands = discover(*packages)
        paths = {
            command["name"]: Path(command["sourceInfo"]["path"]).resolve()
            for command in commands if command["source"] == "skill"
        }
        assert {k: v for k, v in paths.items() if v.is_relative_to(CRAFT)} == craft_paths, paths
        if PM in packages:
            assert paths["skill:pm-chart"] == PM / "skills/pm-chart/SKILL.md"
        else:
            assert paths == craft_paths, paths
        assert all(command["source"] == "skill" for command in commands), commands

    chart = (PM / "workflows/chart/SKILL.md").read_text()
    for name in SKILLS:
        assert f"`craft:{name}`" in chart
        wrapper = craft_paths[f"skill:craft-{name}"]
        workflow = (wrapper.parent / f"../../workflows/{name}/SKILL.md").resolve()
        runtime = (wrapper.parent / "../../RUNTIME.md").resolve()
        assert f"`../../workflows/{name}/SKILL.md`" in wrapper.read_text()
        assert "`../../RUNTIME.md`" in wrapper.read_text()
        assert workflow.read_bytes() == (ROOT / "plugins/craft/skills" / name / "SKILL.md").read_bytes()
        assert runtime.read_bytes() == (ROOT / "plugins/craft/pi/runtime.md").read_bytes()
        assert f"`craft:{name}` | `craft-{name}`" in runtime.read_text()

    for guide in ["domain-modeling/CONTEXT-FORMAT.md", "prototype/LOGIC.md", "prototype/UI.md"]:
        assert (CRAFT / "workflows" / guide).read_bytes() == (ROOT / "plugins/craft/skills" / guide).read_bytes()
    print("Craft Pi smoke passed: standalone and alongside PM; four skills, handoffs, and guides.")


if __name__ == "__main__":
    main()
