"""Regression test for github-actions."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "github-actions"
    assert meta["category"] == "devops"
    assert len(meta["capabilities"]) > 0
