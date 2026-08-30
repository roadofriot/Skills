"""Regression test for gemini-structured-output."""
import json
from pathlib import Path

def test_metadata_valid():
    meta = json.loads((Path(__file__).resolve().parents[1] / "metadata.json").read_text())
    assert meta["name"] == "gemini-structured-output"
    assert meta["category"] == "google-specialization"
    assert len(meta["capabilities"]) > 0
