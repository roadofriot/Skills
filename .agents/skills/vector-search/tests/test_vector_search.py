"""Regression test for vector-search."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "vector-search"
    assert meta["category"] == "ai"
    assert len(meta["capabilities"]) > 0
