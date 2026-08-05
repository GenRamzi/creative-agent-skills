#!/usr/bin/env python3
"""Validate Creative Agent Skills without third-party dependencies."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^Last verified: \d{4}-\d{2}-\d{2}$", re.MULTILINE)
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FORBIDDEN_CLAIM_RE = [
    re.compile(r"\b100%\s+human\b", re.IGNORECASE),
    re.compile(r"\bundetectable\s+by\s+(?:any\s+)?AI\s+detector\b", re.IGNORECASE),
    re.compile(r"\bbypass(?:es|ing)?\s+(?:an?\s+)?AI\s+detector\b", re.IGNORECASE),
    re.compile(r"\bguarantee(?:d|s)?\b.{0,50}\bdetector\s+score\b", re.IGNORECASE),
]
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|TBD)\b")

REQUIRED_ROOT_FILES = {
    "README.md",
    "README.ar.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "GOVERNANCE.md",
    "ROADMAP.md",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
}


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str, list[str]]:
    """Return simple YAML frontmatter, body, and parse errors."""
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}, text, [f"{path}: missing opening YAML frontmatter delimiter"]

    try:
        closing = lines.index("---", 1)
    except ValueError:
        return {}, text, [f"{path}: missing closing YAML frontmatter delimiter"]

    metadata: dict[str, str] = {}
    for number, line in enumerate(lines[1:closing], start=2):
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"{path}:{number}: frontmatter must use 'key: value'")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key in metadata:
            errors.append(f"{path}:{number}: duplicate frontmatter key '{key}'")
        metadata[key] = value

    body = "\n".join(lines[closing + 1 :]).lstrip("\n")
    return metadata, body, errors


def relative_markdown_links(text: str) -> set[str]:
    """Extract repository-relative Markdown link targets."""
    targets: set[str] = set()
    for raw_target in MARKDOWN_LINK_RE.findall(text):
        target = raw_target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        targets.add(target)
    return targets


def validate_skill(skill_dir: Path) -> list[str]:
    """Validate one skill directory."""
    errors: list[str] = []
    entrypoint = skill_dir / "SKILL.md"
    if not entrypoint.is_file():
        return [f"{skill_dir}: missing SKILL.md"]

    metadata, body, parse_errors = parse_frontmatter(entrypoint)
    errors.extend(parse_errors)

    required_keys = {"name", "description"}
    allowed_keys = required_keys | {"compatibility"}
    missing = required_keys - metadata.keys()
    extra = metadata.keys() - allowed_keys
    if missing:
        errors.append(f"{entrypoint}: missing frontmatter keys: {', '.join(sorted(missing))}")
    if extra:
        errors.append(f"{entrypoint}: unsupported frontmatter keys: {', '.join(sorted(extra))}")

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    compatibility = metadata.get("compatibility", "")
    if name and not NAME_RE.fullmatch(name):
        errors.append(f"{entrypoint}: name must be lowercase kebab-case")
    if name and name != skill_dir.name:
        errors.append(f"{entrypoint}: name '{name}' must match directory '{skill_dir.name}'")
    if description and not 30 <= len(description) <= 1024:
        errors.append(f"{entrypoint}: description must be between 30 and 1024 characters")
    if "compatibility" in metadata and not 1 <= len(compatibility) <= 500:
        errors.append(f"{entrypoint}: compatibility must be between 1 and 500 characters")
    if not body.strip():
        errors.append(f"{entrypoint}: instruction body is empty")
    if len(entrypoint.read_text(encoding="utf-8").splitlines()) > 500:
        errors.append(f"{entrypoint}: SKILL.md exceeds 500 lines")

    skill_files = [entrypoint, *sorted((skill_dir / "references").glob("*.md"))]
    combined = "\n".join(path.read_text(encoding="utf-8") for path in skill_files)
    for pattern in FORBIDDEN_CLAIM_RE:
        if pattern.search(combined):
            errors.append(f"{skill_dir}: contains an unsupported detector-evasion claim matching {pattern.pattern!r}")
    if PLACEHOLDER_RE.search(combined):
        errors.append(f"{skill_dir}: contains TODO, FIXME, or TBD placeholder text")

    linked_targets = relative_markdown_links(entrypoint.read_text(encoding="utf-8"))
    resolved_links: set[Path] = set()
    for target in linked_targets:
        resolved = (skill_dir / target).resolve()
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"{entrypoint}: relative link escapes the skill directory: {target}")
            continue
        resolved_links.add(resolved)
        if not resolved.is_file():
            errors.append(f"{entrypoint}: linked file does not exist: {target}")

    references_dir = skill_dir / "references"
    if references_dir.exists():
        for reference in sorted(references_dir.glob("*.md")):
            if reference.resolve() not in resolved_links:
                errors.append(f"{entrypoint}: reference is not linked directly: references/{reference.name}")
            reference_text = reference.read_text(encoding="utf-8")
            if "Official source" in reference_text and not DATE_RE.search(reference_text):
                errors.append(f"{reference}: provider reference must include 'Last verified: YYYY-MM-DD'")

    return errors


def load_json(path: Path) -> tuple[Any | None, list[str]]:
    """Load JSON and reject duplicate object keys."""
    errors: list[str] = []

    def reject_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate key '{key}'")
            result[key] = value
        return result

    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicates)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        errors.append(f"{path}: invalid JSON: {exc}")
        return None, errors
    return data, errors


def validate_evals(skill_dir: Path) -> list[str]:
    """Validate the Agent Skills eval fixture for one skill."""
    errors: list[str] = []
    evals_path = skill_dir / "evals" / "evals.json"
    if not evals_path.is_file():
        return [f"{evals_path}: every skill must include an Agent Skills eval fixture"]

    data, load_errors = load_json(evals_path)
    errors.extend(load_errors)
    if not isinstance(data, dict):
        return errors
    if data.get("skill_name") != skill_dir.name:
        errors.append(f"{evals_path}: skill_name must match '{skill_dir.name}'")
    cases = data.get("evals")
    if not isinstance(cases, list) or len(cases) < 2:
        errors.append(f"{evals_path}: expected at least two evaluation cases")
        return errors

    seen_ids: set[int] = set()
    for index, case in enumerate(cases):
        location = f"{evals_path}:evals[{index}]"
        if not isinstance(case, dict):
            errors.append(f"{location}: case must be an object")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, int) or isinstance(case_id, bool):
            errors.append(f"{location}: id must be an integer")
        elif case_id in seen_ids:
            errors.append(f"{location}: duplicate id {case_id}")
        else:
            seen_ids.add(case_id)
        for field in ("prompt", "expected_output"):
            value = case.get(field)
            if not isinstance(value, str) or len(value.strip()) < 20:
                errors.append(f"{location}: {field} must be a realistic non-empty string")
        assertions = case.get("assertions")
        if not isinstance(assertions, list) or len(assertions) < 2:
            errors.append(f"{location}: include at least two observable assertions")
        elif any(not isinstance(item, str) or len(item.strip()) < 10 for item in assertions):
            errors.append(f"{location}: assertions must be meaningful strings")
        files = case.get("files", [])
        if not isinstance(files, list) or any(not isinstance(item, str) for item in files):
            errors.append(f"{location}: files must be an array of paths when provided")
    return errors


def validate_manifests(root: Path, skill_names: set[str]) -> list[str]:
    """Validate the plugin and marketplace relationship."""
    errors: list[str] = []
    plugin_path = root / ".claude-plugin" / "plugin.json"
    marketplace_path = root / ".claude-plugin" / "marketplace.json"
    plugin, plugin_errors = load_json(plugin_path)
    marketplace, marketplace_errors = load_json(marketplace_path)
    errors.extend(plugin_errors)
    errors.extend(marketplace_errors)
    if not isinstance(plugin, dict) or not isinstance(marketplace, dict):
        return errors

    plugin_name = plugin.get("name")
    if not isinstance(plugin_name, str) or not NAME_RE.fullmatch(plugin_name):
        errors.append(f"{plugin_path}: name must be lowercase kebab-case")
    version = plugin.get("version")
    if not isinstance(version, str) or not SEMVER_RE.fullmatch(version):
        errors.append(f"{plugin_path}: version must be semantic versioning, for example 0.1.0")
    if plugin.get("license") != "Apache-2.0":
        errors.append(f"{plugin_path}: license must match the repository's Apache-2.0 license")
    if plugin.get("skills") != ["./skills/"]:
        errors.append(f"{plugin_path}: skills must explicitly scan './skills/'")

    market_name = marketplace.get("name")
    if not isinstance(market_name, str) or not NAME_RE.fullmatch(market_name):
        errors.append(f"{marketplace_path}: name must be lowercase kebab-case")
    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or len(entries) != 1:
        errors.append(f"{marketplace_path}: expected exactly one plugin entry")
    else:
        entry = entries[0]
        if not isinstance(entry, dict):
            errors.append(f"{marketplace_path}: plugin entry must be an object")
        else:
            if entry.get("name") != plugin_name:
                errors.append(f"{marketplace_path}: plugin entry name must match plugin.json")
            if entry.get("source") != ".":
                errors.append(f"{marketplace_path}: root plugin source must be '.'")
            if entry.get("strict") is not True:
                errors.append(f"{marketplace_path}: root plugin must use strict mode")

    readme = (root / "README.md").read_text(encoding="utf-8")
    for skill_name in sorted(skill_names):
        if f"`{skill_name}`" not in readme:
            errors.append(f"{root / 'README.md'}: skill catalog is missing `{skill_name}`")

    return errors


def validate_repository(root: Path) -> list[str]:
    """Validate the complete repository and return human-readable errors."""
    root = root.resolve()
    errors: list[str] = []
    for relative in sorted(REQUIRED_ROOT_FILES):
        if not (root / relative).is_file():
            errors.append(f"{root / relative}: required repository file is missing")

    skills_root = root / "skills"
    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir()) if skills_root.is_dir() else []
    if not skill_dirs:
        errors.append(f"{skills_root}: no skill directories found")
        return errors

    skill_names: set[str] = set()
    for skill_dir in skill_dirs:
        errors.extend(validate_skill(skill_dir))
        errors.extend(validate_evals(skill_dir))
        skill_names.add(skill_dir.name)

    if len(skill_names) != len(skill_dirs):
        errors.append(f"{skills_root}: duplicate skill names")
    errors.extend(validate_manifests(root, skill_names))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (defaults to the parent of scripts/)",
    )
    args = parser.parse_args(argv)
    errors = validate_repository(args.root)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    skill_count = sum(1 for path in (args.root / "skills").iterdir() if path.is_dir())
    print(f"Validated {skill_count} skills, plugin manifests, references, and repository policy files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
