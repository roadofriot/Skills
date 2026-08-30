"""Regression test for postgresql."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "postgresql"
    assert meta["category"] == "databases"
    assert len(meta["capabilities"]) > 0
