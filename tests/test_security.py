"""Tests for security configuration and policies."""
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEC = ROOT / "security"


def test_scanner_configs_exist():
    for f in ["malware.yaml", "prompt_injection.yaml", "dangerous_commands.yaml",
              "secret_patterns.yaml", "dependency_rules.yaml", "license_rules.yaml",
              "script_rules.yaml"]:
        assert (SEC / "scanner" / f).exists(), f"missing scanner/{f}"


def test_policies_exist():
    for f in ["allowed_licenses.yaml", "allowed_providers.yaml",
              "blocked_commands.yaml", "blocked_patterns.yaml",
              "trust_thresholds.yaml"]:
        assert (SEC / "policies" / f).exists(), f"missing policies/{f}"


def test_blocked_commands_cover_dangerous_ops():
    data = yaml.safe_load((SEC / "policies" / "blocked_commands.yaml").read_text())
    blocked = " ".join(data["blocked"])
    assert "rm -rf" in blocked
    assert "curl" in blocked
    assert "shutdown" in blocked


def test_secret_patterns_cover_major_providers():
    data = yaml.safe_load((SEC / "scanner" / "secret_patterns.yaml").read_text())
    ids = [p["id"] for p in data["patterns"]]
    for expected in ["aws_access_key", "github_token", "google_api_key",
                     "openai_key", "anthropic_key", "private_key_block"]:
        assert expected in ids, f"missing secret pattern {expected}"


def test_sandbox_dockerfile_present():
    assert (SEC / "sandbox" / "Dockerfile").exists()
    assert (SEC / "sandbox" / "entrypoint.sh").exists()


def test_license_rules_classify():
    data = yaml.safe_load((SEC / "scanner" / "license_rules.yaml").read_text())
    assert "MIT" in data["allowed"]
    assert "proprietary" in data["forbidden"]
