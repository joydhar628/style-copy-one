#!/usr/bin/env python3
"""Dependency-free validation for the Style Copy One Agent Skill package."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
PRESET = ROOT / "templates" / "style-preset.json"

def fail(message):
    print(f"FAIL: {message}")
    raise SystemExit(1)

def main():
    if not SKILL.is_file():
        fail("SKILL.md is missing")
    text = SKILL.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        fail("YAML frontmatter closing delimiter is missing")
    fm = parts[1]
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", fm)
    desc = re.search(r"(?m)^description:\s*(.+)$", fm)
    if not name:
        fail("Valid lowercase kebab-case name is missing")
    if name.group(1) != ROOT.name:
        fail("Skill name must match folder name")
    if not desc:
        fail("description is missing")
    if len(desc.group(1)) > 1024:
        fail("description exceeds 1024 characters")
    if len(text.splitlines()) >= 500:
        fail("SKILL.md should remain under 500 lines")
    if not PRESET.is_file():
        fail("Preset JSON is missing")
    try:
        json.loads(PRESET.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"Preset JSON is invalid: {exc}")
    required = [
        ROOT / "README.md", ROOT / "LICENSE", ROOT / "CHANGELOG.md",
        ROOT / "CONTRIBUTING.md", ROOT / "SECURITY.md",
        ROOT / "references" / "style-map-schema.md",
        ROOT / "references" / "style-comparison-matrix.md",
        ROOT / "references" / "style-fusion-method.md",
        ROOT / "references" / "scene-blueprint-schema.md",
        ROOT / "references" / "visual-language-guide.md",
        ROOT / "references" / "commands.md",
        ROOT / "examples" / "sample-style-map.md",
    ]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    if missing:
        fail("Missing required files: " + ", ".join(missing))
    data = json.loads(PRESET.read_text(encoding="utf-8"))
    if data.get("preset_version") != "2.0.0":
        fail("Preset version must be 2.0.0")
    for key in ("sources", "comparison", "fusion", "brand_overrides", "content_variables"):
        if key not in data:
            fail(f"V2 preset section is missing: {key}")
    print("PASS: V2 package structure, frontmatter, preset JSON, and required sections are valid.")
    print(f"SKILL.md lines: {len(text.splitlines())}")

if __name__ == "__main__":
    main()
