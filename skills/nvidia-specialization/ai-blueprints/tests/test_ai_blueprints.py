"""Regression test for ai-blueprints."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "ai-blueprints"
    assert meta["category"] == "nvidia-specialization"
    assert len(meta["capabilities"]) > 0
