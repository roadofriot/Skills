"""Tests for provider adapters."""
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = ROOT / "providers"

EXPECTED_PROVIDERS = [
    "anthropic", "openai", "nvidia", "google", "github",
    "microsoft", "aws", "azure", "vercel", "cloudflare",
    "supabase", "docker", "kubernetes", "terraform",
    "huggingface", "ollama", "community",
]


def test_all_providers_present():
    for name in EXPECTED_PROVIDERS:
        assert (PROVIDERS / name).is_dir(), f"missing provider {name}"


def test_every_adapter_has_required_files():
    for name in EXPECTED_PROVIDERS:
        p = PROVIDERS / name
        assert (p / "adapter.yaml").exists(), f"{name}: missing adapter.yaml"
        assert (p / "discovery.yaml").exists(), f"{name}: missing discovery.yaml"
        assert (p / "parser.py").exists(), f"{name}: missing parser.py"
        assert (p / "README.md").exists(), f"{name}: missing README.md"
        assert (p / "provenance.template.json").exists(), f"{name}: missing provenance template"


def test_adapter_yaml_parses():
    for name in EXPECTED_PROVIDERS:
        adapter_path = PROVIDERS / name / "adapter.yaml"
        data = yaml.safe_load(adapter_path.read_text(encoding="utf-8"))
        assert data["name"] == name
        assert "license_posture" in data
        assert "resilience" in data


def test_discovery_yaml_parses():
    for name in EXPECTED_PROVIDERS:
        path = PROVIDERS / name / "discovery.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert "skill_files" in data
        assert "update_detection" in data
