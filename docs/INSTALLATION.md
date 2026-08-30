# Installation

> Full installation guide for the Universal Vibe Coding Skill Platform.

## 1. System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Linux / macOS / Windows (WSL2) | Linux |
| Python | 3.10 | 3.12 |
| Node.js | 20 | 22 |
| RAM | 2 GB | 8 GB |
| Disk | 500 MB | 5 GB (with cached sources) |
| Docker | optional | recommended (for sandbox) |

## 2. Clone

```bash
git clone <your-repo-url> vibe-coding-skill-platform
cd vibe-coding-skill-platform
```

## 3. Python Environment

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

## 4. CLI Install

```bash
cd cli
pip install -e .
cd ..
```

Verify:

```bash
vibe-skills --version
```

## 5. Configuration

Copy templates and edit:

```bash
cp config/providers.yaml.example config/providers.yaml
cp config/models.yaml.example     config/models.yaml
cp config/skills.yaml.example     config/skills.yaml
cp config/security.yaml.example   config/security.yaml
cp config/routing.yaml.example    config/routing.yaml
cp config/evaluation.yaml.example config/evaluation.yaml
```

## 6. Secrets

Create `.env` (NEVER commit):

```bash
cp .env.example .env
# edit .env with your API keys
```

Supported secret sources:
- `.env` file
- Environment variables
- OS keychain (via `keyring`)

## 7. Initialize Registry

```bash
vibe-skills doctor
vibe-skills discover
```

## 8. Optional: Docker Sandbox

```bash
docker build -t vibe-sandbox security/sandbox/
```

Enable in `config/security.yaml`:

```yaml
sandbox:
  backend: docker
  image: vibe-sandbox
```

## 9. Verify

```bash
vibe-skills list
vibe-skills inspect core/architecture
```

## 10. Run Tests

```bash
pytest tests/
```

## 11. Troubleshooting

See [`docs/TROUBLESHOOTING.md`](TROUBLESHOOTING.md).
