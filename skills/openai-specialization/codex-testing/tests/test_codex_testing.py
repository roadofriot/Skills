"""Regression test for codex-testing."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "codex-testing"
    assert meta["category"] == "openai-specialization"
    assert len(meta["capabilities"]) > 0
