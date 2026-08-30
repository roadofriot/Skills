"""Regression test for performance-optimization skill."""
import json
from pathlib import Path


def test_metadata_valid():
    meta_path = Path(__file__).resolve().parents[1] / "metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    assert meta["name"] == "performance-optimization"
    assert meta["version"]
    assert meta["description"]
    assert meta["category"] == "core"
    assert isinstance(meta["capabilities"], list) and len(meta["capabilities"]) > 0
    assert meta["security_status"] in ("scanned", "trusted", "untrusted", "quarantined")
    # Verifies skill metadata is valid.
