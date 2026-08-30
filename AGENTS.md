# Universal Vibe Coding Skill Platform Rules

This rule document is active for the workspace and guides all interactions, modifications, and extensions of the Universal Vibe Coding Skill Fusion Platform.

## 1. Core Architecture and Separation of Concerns
- The platform pipeline consists of: `USER TASK -> TASK UNDERSTANDING -> SKILL ROUTER -> CORE / PROVIDER / DOMAIN SKILLS -> SKILL FUSION -> QUALITY ENGINE -> SECURITY ENGINE -> CONTEXT BUILDER -> MODEL ROUTER -> CODE AGENT -> TEST/VERIFY -> REVIEWER -> PRODUCTION RESULT`.
- Do not bypass any pipeline stages when routing or executing skills.
- The platform is strictly additive: do not modify or delete existing core engines, configurations, or skills unless explicitly requested.

## 2. Universal Skill Standard
Every skill must adhere to the standard folder layout:
```text
skills/<category>/<skill-name>/
├── metadata.json       # Level 1: 20-field metadata schema (JSON)
├── SKILL.md            # Level 2: Core workflow, rules, and anti-patterns (Markdown)
├── README.md           # Overview and description
├── tests/              # Regression tests
├── scripts/            # Level 3: Executable scripts (bash/python)
├── examples/           # Level 3: Code examples
└── references/         # Level 3: In-depth documentation
```
- **Metadata Fields (20 required)**: `name`, `version`, `description`, `category`, `domain`, `tags`, `triggers`, `capabilities`, `dependencies`, `required_tools`, `supported_models`, `supported_agents`, `sources`, `provenance`, `license`, `security_status`, `quality_score`, `confidence_score`, `last_verified`, `last_updated`, `status`.
- **Provenance Schema**: Must record `original_source`, `original_version`, `original_license`, `upstream_commit`, `import_date`, `normalization_version`, `fusion_history`, `security_scan`, `benchmark_history`.
- **Progressive Disclosure**:
  - Level 1 (Metadata) is loaded for routing.
  - Level 2 (`SKILL.md`) is loaded upon skill activation.
  - Level 3 (`references/`, `scripts/`, `examples/`) is loaded on demand.

## 3. Provider Adapters and License Posture
- Supported 17 providers: `anthropic`, `openai`, `nvidia`, `google`, `github`, `microsoft`, `aws`, `azure`, `vercel`, `cloudflare`, `supabase`, `docker`, `kubernetes`, `terraform`, `huggingface`, `ollama`, `community`.
- All adapters must contain `adapter.yaml`, `discovery.yaml`, `parser.py`, `provenance.template.json`, and `README.md`.
- Parsers must be strictly data-driven. Do not hardcode URLs or API endpoints in code.
- License posture is conservative: use `reference-and-metadata` or `per-repo`. Never copy restricted content directly; store metadata and source URLs only. Provide runtime downloaders/installers where necessary.
- Unrecognized or parsing-failed skill files must be automatically quarantined.

## 4. CLI Usage Guide
The `vibe-skills` CLI is available at `cli/vibe_skills.py`. Execute using `python3 cli/vibe_skills.py <command>`.
- `doctor`: Verify health (skills, providers, models, quarantined count).
- `list`: Show loaded skills with optional filters (`--provider`, `--category`, `--status`).
- `search <query>`: Search skill names, descriptions, triggers, capabilities, and tags.
- `inspect <skill>`: View full JSON metadata.
- `scan <skill>`: Run the security pipeline.
- `fuse <family>`: Merge specialized provider skills into a unified universal skill.
- `benchmark <skill>`: Evaluate skills using A/B testing and model routing.
- `discover`: Discover upstream skills.
- `import <source>`: Import a new skill from Git, local directory, or ZIP.
- `normalize <skill>`: Normalize metadata and directory structure.
- `export`: Export the registry to JSON, YAML, or Markdown.
- `install <skill> --target <path>`: Deploy a skill to a target project.
- `quarantine <skill> --reason <reason>`: Manually quarantine a skill.
- `approve <skill> --reason <reason>`: Approve a quarantined skill.

## 5. Security Engine Policies
- Treat all imported skills as untrusted.
- Run the full suite of security scans: malware scan, prompt injection detection, dangerous command checks, secret detection, dependency validation, license compatibility, and script analysis.
- **Sandbox Execution**: Always run scripts inside containerized sandbox environments (Docker, bubblewrap, or restricted subprocess).
- **Resource Constraints**: Limit sandbox execution to 1 CPU core, 512 MB memory, and a 60-second timeout.
- **Secrets Management**: Never write secrets to disk or propagate them into the sandbox environment. References must be strictly by name to environment variables or local keychains. Ensure `.env` is ignored via `.gitignore`.

## 6. Evaluation and Quality Scoring
- Every skill is scored on a 100-point scale:
  - Correctness (20)
  - Completeness (15)
  - Practicality (15)
  - Official Authority (10)
  - Recency (10)
  - Security (10)
  - Test Coverage (10)
  - Documentation (5)
  - Compatibility (5)
- Skills scoring below 60 are automatically quarantined.
- Promote fused skills only if A/B testing shows they outperform or match all source providers without regression.
- Regression tests must run and pass before publishing any update; do not automatically publish updates that fail tests.

## 7. Development and Verification Workflow
- Prior to making changes, run `pytest tests/ -v` and `python3 cli/vibe_skills.py doctor` to confirm initial health.
- After any modification, run the pytest suite and CLI validation to ensure zero regressions.

## 8. Automatic Workspace Skill Integration
- **Auto-Discovery**: At the beginning of every turn or task in this workspace, the agent MUST run the auto-detect CLI command:
  `python3 cli/vibe_skills.py detect --target <path_to_project_root>`
- **Dynamic Loading**: Read the matching skills returned by the detect command. For every matched skill, locate its `SKILL.md` (either in `.agents/skills/<skill_name>/SKILL.md` or `skills/<category>/<skill_name>/SKILL.md`) and load its core rules, workflow, and anti-patterns directly into your session context.
- **Application**: Automatically apply the specific directives from these loaded skills (e.g. Flutter directives for Flutter apps, React directives for React apps, etc.) without requiring the user to explicitly prompt for skill loading.

