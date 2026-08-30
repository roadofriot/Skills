"""Tests for the skill fusion and duplicate detection contracts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def test_provider_specializations_exist():
    for cat in ["nvidia-specialization", "anthropic-specialization",
                "openai-specialization", "google-specialization"]:
        assert (SKILLS / cat).is_dir(), f"missing {cat}"


def test_debugging_capability_present_in_core():
    meta = json.loads((SKILLS / "core" / "debugging" / "metadata.json").read_text())
    assert "bug.diagnose" in meta["capabilities"]


def test_specialization_debugging_present():
    for prov in ["anthropic-specialization", "openai-specialization"]:
        # Claude debugging / Codex debugging
        path = SKILLS / prov
        names = [p.parent.name for p in path.rglob("metadata.json")]
        assert any("debug" in n for n in names), f"no debugging skill in {prov}"


def test_conflict_resolution_documented():
    # Fusion guide must mention conflict resolution + authority ranking.
    fusion_doc = (ROOT / "docs" / "FUSION_GUIDE.md").read_text(encoding="utf-8")
    assert "Conflict" in fusion_doc
    assert "Authority" in fusion_doc
