"""Regression test for devops-observability."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "devops-observability"
    assert meta["category"] == "devops"
    assert len(meta["capabilities"]) > 0
