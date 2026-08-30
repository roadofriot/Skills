"""Tests for the Universal Skill Standard."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

REQUIRED_FIELDS = [
    "name", "version", "description", "category", "domain", "tags",
    "triggers", "capabilities", "dependencies", "required_tools",
    "supported_models", "supported_agents", "sources", "provenance",
    "license", "security_status", "last_verified", "last_updated", "status",
]


def test_every_skill_has_metadata():
    metas = list(SKILLS.rglob("metadata.json"))
    assert len(metas) > 50, f"expected many skills, found {len(metas)}"


def test_every_skill_has_skill_md():
    for meta in SKILLS.rglob("metadata.json"):
        skill_md = meta.parent / "SKILL.md"
        assert skill_md.exists(), f"missing SKILL.md in {meta.parent}"


def test_metadata_has_required_fields():
    for meta in SKILLS.rglob("metadata.json"):
        data = json.loads(meta.read_text(encoding="utf-8"))
        for field in REQUIRED_FIELDS:
            assert field in data, f"{meta}: missing {field}"


def test_metadata_capabilities_nonempty():
    for meta in SKILLS.rglob("metadata.json"):
        data = json.loads(meta.read_text(encoding="utf-8"))
        assert len(data["capabilities"]) > 0, f"{meta}: empty capabilities"


def test_metadata_security_status_valid():
    valid = {"scanned", "trusted", "untrusted", "quarantined"}
    for meta in SKILLS.rglob("metadata.json"):
        data = json.loads(meta.read_text(encoding="utf-8"))
        assert data["security_status"] in valid, f"{meta}: {data['security_status']}"


def test_provenance_present():
    for meta in SKILLS.rglob("metadata.json"):
        data = json.loads(meta.read_text(encoding="utf-8"))
        prov = data["provenance"]
        for k in ["original_source", "original_version", "original_license",
                  "import_date", "normalization_version", "fusion_history",
                  "security_scan", "benchmark_history"]:
            assert k in prov, f"{meta}: missing provenance.{k}"
