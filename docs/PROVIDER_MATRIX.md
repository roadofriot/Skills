# Provider Matrix

> Adapter status, source priority, and license posture for every supported provider.

## 1. Source Priority

The discovery engine ranks candidate sources as follows:

```
Official documentation
>
Official GitHub repository
>
Official verified skill
>
Trusted ecosystem repository
>
High-quality community repository
```

Unknown repositories are never trusted automatically.

## 2. Provider Matrix

| Provider    | Adapter Path | Official Source | Format Detected | License Posture | Status |
|-------------|--------------|-----------------|-----------------|-----------------|--------|
| Anthropic   | `providers/anthropic/`   | Claude Code docs, anthropic.com/news, github.com/anthropics | SKILL.md equivalent, prompt files | Reference + metadata | active |
| OpenAI      | `providers/openai/`      | platform.openai.com, github.com/openai | Codex prompts, agent configs | Reference + metadata | active |
| NVIDIA      | `providers/nvidia/`      | developer.nvidia.com, github.com/NVIDIA | NeMo / NIM skills, AI Blueprints | Reference + metadata | active |
| Google      | `providers/google/`      | ai.google.dev, cloud.google.com/vertex-ai | Gemini agent skills | Reference + metadata | active |
| GitHub      | `providers/github/`      | github.com/topics/agent-skills, docs.github.com | Various SKILL.md repos | Per-repo | active |
| Microsoft   | `providers/microsoft/`   | learn.microsoft.com | Docs + samples | Reference | active |
| AWS         | `providers/aws/`         | aws.amazon.com/docs, github.com/aws | Samples + docs | Reference | active |
| Azure       | `providers/azure/`       | learn.microsoft.com/azure | Docs + samples | Reference | active |
| Vercel      | `providers/vercel/`      | vercel.com/docs | Docs | Reference | active |
| Cloudflare  | `providers/cloudflare/`  | developers.cloudflare.com | Docs + workers examples | Reference | active |
| Supabase    | `providers/supabase/`    | supabase.com/docs | Docs | Reference | active |
| Docker      | `providers/docker/`      | docs.docker.com, github.com/docker | Docs + compose examples | Reference | active |
| Kubernetes  | `providers/kubernetes/`  | kubernetes.io/docs, github.com/kubernetes | Docs + manifests | Reference | active |
| Terraform   | `providers/terraform/`   | developer.hashicorp.com, github.com/hashicorp | Docs + modules | Reference | active |
| Hugging Face| `providers/huggingface/` | huggingface.co/docs, github.com/huggingface | Model cards + spaces | Per-model | active |
| Ollama      | `providers/ollama/`      | ollama.com/library, github.com/ollama | Modelfiles | Reference | active |
| Community   | `providers/community/`   | curated GitHub repos | Various | Per-repo | opt-in |

## 3. Adapter Contract

Every provider adapter folder MUST contain:

| File | Purpose |
|------|---------|
| `adapter.yaml` | Data-driven config: source URLs, parsers, license defaults |
| `discovery.yaml` | Repository / directory / file patterns to discover |
| `parser.py` | Parses provider-specific skill format into Universal Skill Standard |
| `README.md` | Adapter overview, license posture, known limitations |
| `provenance.template.json` | Template for provenance records |

## 4. License Posture

| Posture | Behavior |
|---------|----------|
| **Reference + metadata** | Skill content is NOT copied; only metadata + source URL stored |
| **Per-repo / per-model** | License checked per source; copied only when redistributable |
| **Reference** | Documentation referenced; adapter exposes install mechanism |
| **Opt-in** | Disabled by default; user must explicitly enable |

## 5. Resilience

Adapters must be resilient to upstream changes:
- All URLs and patterns are data-driven (in `adapter.yaml` / `discovery.yaml`).
- Parsers fail safe: an unrecognized format quarantines the skill rather than crashing.
- Version detection records commit SHA / tag / version when available.
- Update detection compares recorded upstream version against current upstream.

## 6. Adding a New Provider

1. Create `providers/<name>/` with the five required files.
2. Add an entry to `registry/providers.json`.
3. Add a license-posture entry to `config/providers.yaml`.
4. Run `vibe-skills discover --provider <name>` to validate discovery.
5. Run `vibe-skills scan <name>` to validate security.

See [`docs/PROVIDER_GUIDE.md`](PROVIDER_GUIDE.md) for the full walkthrough.
