"""Regression test for codex-subagents."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "codex-subagents"
    assert meta["category"] == "openai-specialization"
    assert len(meta["capabilities"]) > 0
