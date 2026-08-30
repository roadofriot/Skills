# Universal Vibe Coding Skill Fusion Platform

> A model-agnostic, provider-agnostic, secure, continuously updatable **Skill Intelligence Layer** for Vibe Coding Agents.

[![Status](https://img.shields.io/badge/status-active-green)]()
[![License](https://img.shields.io/badge/license-MIT-blue)]()
[![Version](https://img.shields.io/badge/version-1.0.0--alpha-orange)]()

---

## 1. Overview

The **Universal Vibe Coding Skill Fusion Platform** is a production-ready framework that discovers, imports, normalizes, deduplicates, fuses, evaluates, ranks, routes, and executes high-quality **Agent Skills** drawn from leading AI and developer ecosystems.

Unlike a simple prompt collection, this platform is a fully fledged **Skill Intelligence Layer** that becomes the foundation of a world-class Vibe Coding Agent. It is provider-independent: skills from Anthropic, OpenAI, NVIDIA, Google, GitHub, and the wider open-source community are normalized into a single Universal Skill Standard, fused into conflict-resolved universal skills, and routed to the most appropriate model.

Key properties:

- **Model-agnostic** — works with Claude, GPT/Codex, Gemini, Qwen, DeepSeek, GLM, Llama, Mistral, local models, OpenRouter, Ollama, and any OpenAI-compatible API.
- **Provider-agnostic** — every provider is reached through a configurable data-driven adapter.
- **Secure by default** — every external skill is treated as untrusted until scanned, sandboxed, and approved.
- **Offline-first** — the registry, metadata, and documentation cache operate without network access.
- **Continuously updatable** — source discovery, update detection, and regression testing keep the catalog current.

---

## 2. Architecture Summary

```
USER TASK → TASK UNDERSTANDING → SKILL ROUTER
        → CORE / PROVIDER / DOMAIN SKILLS → SKILL FUSION
        → QUALITY ENGINE → SECURITY ENGINE → CONTEXT BUILDER
        → MODEL ROUTER → CODE AGENT → TEST/VERIFY → REVIEWER → PRODUCTION RESULT
```

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the full pipeline and component contract.

---

## 3. Repository Layout

```
vibe-coding-skill-platform/
├── README.md
├── LICENSE.md
├── IMPLEMENTATION_REPORT.md
├── docs/                     # Architecture, standards, guides
├── providers/                # One folder per provider adapter
│   ├── anthropic/  openai/  nvidia/  google/  github/
│   ├── microsoft/  aws/  azure/  vercel/  cloudflare/
│   ├── supabase/  docker/  kubernetes/  terraform/
│   ├── huggingface/  ollama/  community/
├── skills/                   # Normalized universal skills
│   ├── core/        ai/        frameworks/
│   ├── databases/   devops/
│   ├── nvidia-specialization/   anthropic-specialization/
│   ├── openai-specialization/   google-specialization/
├── registry/                 # Machine-readable catalogs (JSON)
├── config/                   # YAML configuration templates
├── security/                 # Scanner, policies, sandbox, reports
├── cli/                      # vibe-skills CLI
├── tests/                    # Unit, integration, regression suites
├── benchmarks/               # Evaluation datasets
└── memory/                   # Project / skill / task / agent memory
```

---

## 4. Quickstart

```bash
# 1. Inspect the platform
vibe-skills doctor

# 2. Discover official skill sources
vibe-skills discover

# 3. Search for a skill
vibe-skills search "flutter saas supabase"

# 4. Inspect a normalized skill
vibe-skills inspect core/architecture

# 5. Run a security scan on an imported skill
vibe-skills scan nvidia-specialization/tensorrt-llm

# 6. Fuse a skill family
vibe-skills fuse debugging

# 7. Benchmark a fused skill
vibe-skills benchmark debugging
```

See [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for the full walkthrough.

---

## 5. Universal Skill Standard

Every normalized skill follows the same layout:

```
<skill>/
├── SKILL.md          # Progressive disclosure, Level 2
├── metadata.json     # Schema-compliant metadata, Level 1
├── README.md         # Human-readable overview
├── references/       # Level 3 — external references
├── scripts/          # Level 3 — executable helpers (sandboxed)
├── examples/         # Level 3 — usage examples
└── tests/            # Regression + benchmark tests
```

Metadata schema and progressive disclosure rules are defined in [`docs/SKILL_STANDARD.md`](docs/SKILL_STANDARD.md).

---

## 6. Provider Coverage

| Provider    | Adapter | Official Source | Status |
|-------------|---------|-----------------|--------|
| Anthropic   | yes     | Claude Code docs / GitHub | reference + metadata |
| OpenAI      | yes     | Codex docs / GitHub | reference + metadata |
| NVIDIA      | yes     | NVIDIA Agent Skills / NeMo / NIM | reference + metadata |
| Google      | yes     | Gemini API / Vertex AI docs | reference + metadata |
| GitHub      | yes     | github.com/topics/agent-skills | discovery + metadata |
| Microsoft   | yes     | learn.microsoft.com | reference |
| AWS         | yes     | aws.amazon.com/docs | reference |
| Azure       | yes     | learn.microsoft.com/azure | reference |
| Vercel      | yes     | vercel.com/docs | reference |
| Cloudflare  | yes     | developers.cloudflare.com | reference |
| Supabase    | yes     | supabase.com/docs | reference |
| Docker      | yes     | docs.docker.com | reference |
| Kubernetes  | yes     | kubernetes.io/docs | reference |
| Terraform   | yes     | developer.hashicorp.com | reference |
| Hugging Face| yes     | huggingface.co/docs | reference |
| Ollama      | yes     | ollama.com/library | reference |
| Community   | yes     | curated GitHub repos | opt-in |

Full matrix: [`docs/PROVIDER_MATRIX.md`](docs/PROVIDER_MATRIX.md).

---

## 7. Safety Stance

- Every external skill is treated as **untrusted** until scanned.
- Scripts are **never** executed directly on the host; sandboxed execution is mandatory.
- Restricted-content skills store **metadata and source URL only**; contents are never copied.
- Provenance, license, commit SHA, and retrieval timestamp are preserved for every skill.
- No secrets are ever stored in source code (see [`docs/SECURITY_MODEL.md`](docs/SECURITY_MODEL.md)).

---

## 8. Documentation Index

| Document | Purpose |
|----------|---------|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | End-to-end pipeline and component contracts |
| [`docs/IMPLEMENTATION_PLAN.md`](docs/IMPLEMENTATION_PLAN.md) | 19-phase delivery plan |
| [`docs/SKILL_STANDARD.md`](docs/SKILL_STANDARD.md) | Universal skill format and metadata schema |
| [`docs/PROVIDER_MATRIX.md`](docs/PROVIDER_MATRIX.md) | Provider adapter status and source priority |
| [`docs/SECURITY_MODEL.md`](docs/SECURITY_MODEL.md) | Trust model, sandbox, and quarantine |
| [`docs/EVALUATION_STRATEGY.md`](docs/EVALUATION_STRATEGY.md) | 100-point quality system and benchmarks |
| [`docs/QUICKSTART.md`](docs/QUICKSTART.md) | 5-minute onboarding |
| [`docs/INSTALLATION.md`](docs/INSTALLATION.md) | Full installation guide |
| [`docs/PROVIDER_GUIDE.md`](docs/PROVIDER_GUIDE.md) | How to add a new provider adapter |
| [`docs/CREATING_SKILLS.md`](docs/CREATING_SKILLS.md) | Author a Universal Skill |
| [`docs/FUSION_GUIDE.md`](docs/FUSION_GUIDE.md) | Skill fusion and conflict resolution |
| [`docs/SECURITY.md`](docs/SECURITY.md) | Operator security handbook |
| [`docs/BENCHMARKING.md`](docs/BENCHMARKING.md) | Benchmark authoring and A/B testing |
| [`docs/MODEL_ROUTING.md`](docs/MODEL_ROUTING.md) | Model router and ranking |
| [`docs/CLI_REFERENCE.md`](docs/CLI_REFERENCE.md) | Full `vibe-skills` CLI reference |
| [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md) | Common issues and fixes |
| [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) | Contribution process |
| [`IMPLEMENTATION_REPORT.md`](IMPLEMENTATION_REPORT.md) | Phase-by-phase delivery report |

---

## 9. License

MIT for the platform code and original documentation. Third-party skills retain their **upstream licenses**, recorded in each skill's `metadata.json` and never re-licensed. See [`LICENSE.md`](LICENSE.md).

---

## 10. Status

See [`IMPLEMENTATION_REPORT.md`](IMPLEMENTATION_REPORT.md) for the full delivery report, known limitations, and the recommended next phase.
