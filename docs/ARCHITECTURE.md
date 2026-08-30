# Architecture

> End-to-end pipeline and component contracts for the Universal Vibe Coding Skill Platform.

## 1. Pipeline Overview

```
USER TASK
   |
   v
TASK UNDERSTANDING
   |
   v
SKILL ROUTER
   |
   +---------+---------+
   |         |         |
   v         v         v
CORE      PROVIDER   DOMAIN
SKILLS    SKILLS     SKILLS
   |         |         |
   +---------+---------+
             |
             v
       SKILL FUSION
             |
             v
      QUALITY ENGINE
             |
             v
     SECURITY ENGINE
             |
             v
     CONTEXT BUILDER
             |
             v
      MODEL ROUTER
             |
   +---------+---------+
   |         |         |
   v         v         v
Claude    Codex     Gemini
   |         |         |
   +---------+---------+
             |
             v
        CODE AGENT
             |
             v
       TEST / VERIFY
             |
             v
         REVIEWER
             |
             v
    PRODUCTION RESULT
```

## 2. Component Contracts

### 2.1 Task Understanding
Parses the user request into a structured intent: language, framework, domain, constraints, deliverable type, and required capabilities. Output is a `TaskSpec` object consumed by the Skill Router.

### 2.2 Skill Router
Selects relevant skills from three pools:
- **Core skills** — provider-independent engineering capabilities (architecture, coding, testing, etc.).
- **Provider skills** — provider-specific knowledge normalized into Universal Skill Standard.
- **Domain skills** — framework, database, cloud, and AI specialization.

The router returns an ordered list of skills, required tools, required model capabilities, and an execution order. It uses a dependency graph to expand required transitive skills.

### 2.3 Skill Fusion
Combines multiple provider skills for the same capability (e.g., debugging from Anthropic + OpenAI + Google) into a single Universal Skill. Fusion performs capability extraction, workflow extraction, rule extraction, conflict detection, authority ranking, and deduplication. Conflicts are recorded, not silently hidden.

### 2.4 Quality Engine
Scores each skill on a 100-point scale across nine dimensions: Correctness, Completeness, Practicality, Official Authority, Recency, Security, Test Coverage, Documentation, Compatibility. Grades range from S+ to quarantine.

### 2.5 Security Engine
Runs every imported skill through malware scan, prompt-injection detection, dangerous-command detection, secret detection, dependency scan, license scan, and script analysis. Skills that fail are quarantined. Scripts are only ever executed inside the sandbox.

### 2.6 Context Builder
Decides what files to read, which skills to load at which progressive-disclosure level, what prior results to retain, and what to summarize or discard. Prevents context-window waste.

### 2.7 Model Router
Independent of skill selection. Ranks configured models on coding quality, reasoning, context, latency, cost, availability, tool support, vision, structured output, and local/offline capability. Returns an ordered model list.

### 2.8 Agent Orchestrator
Decides which agents to spawn: Planner, Researcher, Coder, Reviewer, Tester, Debugger, Security Agent, Documentation Agent, Deployment Agent. Not every agent runs for every request.

### 2.9 Reviewer
Performs final verification against the TaskSpec, runs tests, checks security, and either promotes the result to production or returns to the relevant agent.

## 3. Data Flow

```
[External sources]
   |
   v
Source Discovery ──> Skill Importer ──> Normalization
   |                                        |
   |                                        v
   |                                  Staging Registry
   |                                        |
   v                                        v
Provider Adapters ──────────────────> Duplicate Detection
                                          |
                                          v
                                    Skill Family
                                          |
                                          v
                                    Skill Fusion
                                          |
                                          v
                              Quality + Security Engine
                                          |
                                          v
                                  Published Registry
                                          |
                                          v
                            Skill Router / Model Router
                                          |
                                          v
                                  Agent Orchestrator
```

## 4. Separation of Concerns

| Concern | Owner |
|---------|-------|
| Source discovery | `providers/<name>/discovery.yaml` |
| Skill parsing | `providers/<name>/parser.py` |
| Normalization | `engine/normalizer` |
| Fusion | `engine/fusion` |
| Quality scoring | `engine/quality` |
| Security scanning | `security/scanner` |
| Routing | `engine/router` |
| Model selection | `engine/model_router` |
| Orchestration | `engine/orchestrator` |
| Storage | `registry/` + `memory/` |

## 5. Non-Functional Requirements

- **Lazy loading** — only metadata is loaded into model context by default.
- **Offline-first** — registry, metadata, and docs cache operate without network.
- **Resource-conscious** — works on modest hardware; embeddings and vector DB are optional.
- **Fail-safe** — any component error quarantines the skill rather than blocking the pipeline.
- **Auditable** — every fusion, conflict, score, and security decision is recorded.

## 6. Backward Compatibility

The platform is additive: it never overwrites existing project files. Existing skill systems can coexist; the Universal Skill Standard is exposed as an additional normalized layer on top of any existing provider-specific skills.
