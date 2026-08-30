"""Tests for the vibe-skills CLI."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "cli" / "vibe_skills.py"


def _run(args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True, text=True, cwd=str(ROOT),
    )


def test_doctor():
    r = _run(["doctor"])
    assert r.returncode in (0, 1)  # 1 if quarantined, still valid
    assert "skills loaded" in r.stdout


def test_list():
    r = _run(["list"])
    assert r.returncode == 0
    assert "architecture" in r.stdout
    assert "scanned" in r.stdout


def test_search():
    r = _run(["search", "debugging"])
    assert r.returncode == 0
    assert "debugging" in r.stdout.lower()


def test_inspect():
    r = _run(["inspect", "architecture"])
    assert r.returncode == 0
    assert "architecture" in r.stdout


def test_export_json(tmp_path):
    out = tmp_path / "export.json"
    r = _run(["export", "--format", "json", "--output", str(out)])
    assert r.returncode == 0
    import json
    data = json.loads(out.read_text())
    assert "skills" in data


def test_discover():
    r = _run(["discover"])
    assert r.returncode == 0
    assert "anthropic" in r.stdout


def test_install_and_uninstall(tmp_path):
    target = tmp_path / "my_project"
    target.mkdir()

    # Test install
    r = _run(["install", "architecture", "--target", str(target)])
    assert r.returncode == 0
    assert "[install]" in r.stdout
    installed_dir = target / ".agents" / "skills" / "architecture"
    assert installed_dir.exists()
    assert (installed_dir / "SKILL.md").exists()
    assert (installed_dir / "metadata.json").exists()

    # Test uninstall
    r = _run(["uninstall", "architecture", "--target", str(target)])
    assert r.returncode == 0
    assert "[uninstall]" in r.stdout
    assert not installed_dir.exists()
