#!/usr/bin/env python3
"""Regression checks for modular Chat and Plugin resource packaging."""
from collections import Counter
import json
import re
from pathlib import Path
from zipfile import ZipFile
import sys
import yaml

root = Path(__file__).resolve().parents[1]
version = sys.argv[1] if len(sys.argv) > 1 else (root / "VERSION").read_text().strip()
cfg = yaml.safe_load((root / "gpt-project.yaml").read_text(encoding="utf-8"))
assert cfg["skills"]["resource_policy"] == "explicit"
skills = {s["id"]: s for s in cfg["skills"]["definitions"]}
assert len(skills) == 8
for name, definition in skills.items():
    for kind in ("references", "assets", "scripts"):
        assert isinstance(definition.get(kind), list), (name, kind)
plugin = root / "dist" / f"system-builder-plugin-{version}.zip"
chat = root / "dist" / f"system-builder-chat-{version}.zip"
for package in (plugin, root / "dist" / f"system-builder-claude-plugin-{version}.zip"):
    with ZipFile(package) as archive:
        members = set(archive.namelist())
        manifest = ".claude-plugin/plugin.json" if package != plugin else "plugin.json"
        assert manifest in members
        assert len(members) == len(archive.namelist())
        expected_skills = set(skills)
        if package != plugin:
            expected_skills.add("start")
            router = archive.read("skills/start/SKILL.md").decode("utf-8")
            metadata = yaml.safe_load(router.split("---", 2)[1])
            assert metadata["name"] == "start"
            assert metadata["disable-model-invocation"] is True
            assert metadata["metadata"]["source"] == "generated-claude-plugin-router"
            routes = re.findall(r"(?m)^- `/system-builder:([^`]+)`:", router)
            assert len(routes) == len(skills) and set(routes) == set(skills), routes
            assert "$ARGUMENTS" in router
            assert "native Skill mechanism" in router
            assert "Do not invoke this start skill again" in router
            assert "/system-builder:start" in archive.read("README.md").decode("utf-8")
            assert {n for n in members if n.startswith("skills/start/") and not n.endswith("/")} == {"skills/start/SKILL.md"}
            manifest_skills = json.loads(archive.read("MANIFEST.json"))["skills"]
            contract_skills = json.loads(archive.read("runtime-contract.json"))["adapter"]["skills"]
            assert manifest_skills == contract_skills
            assert manifest_skills[0] == "start"
            assert len(manifest_skills) == len(expected_skills) and set(manifest_skills) == expected_skills
        actual_skills = {n.split("/")[1] for n in members if n.startswith("skills/") and n.endswith("/SKILL.md")}
        assert actual_skills == expected_skills, (package, actual_skills, expected_skills)
        scripts = Counter()
        for name, definition in skills.items():
            base = f"skills/{name}/"
            skill_md = base + "SKILL.md"
            assert skill_md in members, skill_md
            skill_text = archive.read(skill_md).decode("utf-8")
            assert "## Canonical behavior" in skill_text, name
            if package != plugin:
                with ZipFile(plugin) as baseline:
                    baseline_text = baseline.read(skill_md).decode("utf-8")
                assert skill_text.split("\n## Claude Plugin execution", 1)[0].rstrip() == baseline_text.rstrip(), name
            for kind in ("references", "assets", "scripts"):
                declared = {Path(p).name for p in definition[kind]}
                actual = {
                    Path(p).name for p in members
                    if p.startswith(base + kind + "/")
                    and "/" not in p[len(base + kind + "/"):]
                    and not p.endswith("/")
                }
                assert actual == declared, (name, kind, actual, declared)
            scripts[name] = len(definition["scripts"])
        assert sum(scripts.values()) == 6, scripts
        assert sum(bool(n) for n in scripts.values()) == 3, scripts
with ZipFile(chat) as archive:
    members = set(archive.namelist())
    for name in skills:
        path = f"assistant/skills/{name}/SKILL.md"
        assert path in members, path
        text = archive.read(path).decode("utf-8")
        assert "## Canonical behavior" in text, name
        assert len(text) > 200, name
    assert "assistant/instructions.md" in members
for runtime in ("chat", "claude-project", "claude-skills", "opencode"):
    with ZipFile(root / "dist" / f"system-builder-{runtime}-{version}.zip") as archive:
        assert not any(n.endswith("skills/start/SKILL.md") for n in archive.namelist()), runtime
print("PASS: modular Chat, scoped Plugin resources and Claude-only start router")
