"""Regression test for claude-mcp."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "claude-mcp"
    assert meta["category"] == "anthropic-specialization"
    assert len(meta["capabilities"]) > 0
