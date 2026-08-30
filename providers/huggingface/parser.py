"""
Hugging Face skill parser.

Parses provider-specific skill format (model-card) into the Universal Skill
Standard. Fails safe: any unrecognized format raises ParserError -> quarantine.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


class ParserError(Exception):
    """Raised when a huggingface skill cannot be parsed. Triggers quarantine."""


@dataclass
class UniversalSkill:
    name: str
    version: str
    description: str
    metadata: dict[str, Any]
    skill_md: str
    references: list[str]
    scripts: list[str]
    examples: list[str]
    tests: list[str]
    provenance: dict[str, Any]


def parse(raw_skill_path: str, provenance: dict[str, Any] | None = None) -> UniversalSkill:
    """
    Parse a Hugging Face skill into the Universal Skill Standard.

    Args:
        raw_skill_path: Path to the raw provider skill directory.
        provenance: Pre-built provenance record (provider, repository, source_path,
                    commit, version, license, retrieved_at, source_url).

    Returns:
        UniversalSkill ready for normalization and staging.

    Raises:
        ParserError: If the skill format is unrecognized or required fields are missing.
    """
    path = Path(raw_skill_path)
    if not path.exists():
        raise ParserError(f"skill path does not exist: {path}")

    provenance = provenance or {
        "provider": "huggingface",
        "repository": "",
        "source_path": str(path),
        "commit": None,
        "version": None,
        "license": "unknown",
        "retrieved_at": "",
        "source_url": "",
    }

    # Locate the skill manifest. Format id: model-card.
    manifest = _locate_manifest(path)
    if manifest is None:
        raise ParserError(f"no model-card manifest found in {path}")

    metadata = _parse_manifest(manifest)
    _validate_required(metadata)

    skill_md_path = path / "SKILL.md"
    skill_md = skill_md_path.read_text(encoding="utf-8") if skill_md_path.exists() else ""

    return UniversalSkill(
        name=metadata.get("name", path.name),
        version=metadata.get("version", "0.0.0"),
        description=metadata.get("description", ""),
        metadata=metadata,
        skill_md=skill_md,
        references=_list_dir(path / "references"),
        scripts=_list_dir(path / "scripts"),
        examples=_list_dir(path / "examples"),
        tests=_list_dir(path / "tests"),
        provenance=provenance,
    )


def _locate_manifest(path: Path) -> Path | None:
    candidates = ["metadata.json", "metadata.yaml", "skill.yaml", "SKILL.md", "README.md"]
    for c in candidates:
        p = path / c
        if p.exists():
            return p
    return None


def _parse_manifest(manifest: Path) -> dict[str, Any]:
    # Minimal frontmatter / JSON parser hook. Production parser extends this.
    if manifest.suffix == ".json":
        import json
        return json.loads(manifest.read_text(encoding="utf-8"))
    return {"_manifest": str(manifest)}


def _validate_required(metadata: dict[str, Any]) -> None:
    required = ["name", "version", "description"]
    missing = [k for k in required if k not in metadata]
    if missing:
        raise ParserError(f"missing required metadata fields: {missing}")


def _list_dir(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [str(p.relative_to(path.parent)) for p in path.rglob("*") if p.is_file()]
