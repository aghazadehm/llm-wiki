---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Spotify Honk
  - Minions
---

# Spotify Honk (Minions)

**Spotify Honk** (internally called **Minions**) is Spotify's one-shot, end-to-end coding agent system. It is a production case study in context engineering at scale: thousands of repositories, millions of lines of code, and agents that complete entire features without human-in-the-loop.

## System Overview

| Property | Detail |
|----------|--------|
| **Name** | Minions (Honk is the CLI) |
| **Scope** | Full feature development: design → code → test → PR |
| **Repositories** | 4,000+ services, 20M+ lines of code (Java, Scala, Python) |
| **Agent model** | One-shot: single invocation completes the task |
| **Context strategy** | Hybrid: deterministic code intelligence + selective retrieval |
| **Verification** | Build + test + static analysis + LLM judge before PR |
| **Migration scale** | 1,800+ downstream data pipelines in 6 months (Part 4) |

## Context Engineering Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    HONK CLI (User Entry)                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  TASK FORMULATION                                            │
│  • Parse user intent → structured task spec                  │
│  • Infer affected domains, required tools                    │
│  • Generate success criteria (tests pass, lint clean)        │
│  • Preconditions: when NOT to act (e.g., language version)   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  CONTEXT ASSEMBLY (Static Rules + JIT Retrieval)            │
│  ┌─────────────────┐  ┌─────────────────────────────────┐  │
│  │ STATIC (Cached) │  │ DYNAMIC (JIT via MCP)           │  │
│  │ • System prompt │  │ • Code intelligence (SCIP index)│  │
│  │ • Style guides  │  │   - go_to_definition            │  │
│  │ • Tool schemas  │  │   - find_references             │  │
│  │ • Invariant ex. │  │   - keyword_search (bounded)    │  │
│  │ • Migration map │  │ • Repository metadata           │  │
│  │   tables (Part 4)│  │ • Test patterns (retrieved)     │  │
│  └─────────────────┘  └─────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  AGENT LOOP (Single Context Window)                         │
│  1. Plan → write spec (saved to scratchpad)                 │
│  2. For each component:                                     │
│     a. JIT retrieve: definition + call sites + tests        │
│     b. Implement                                            │
│     c. Verify: build + test (via MCP tools)                 │
│  3. Compaction if needed (preserve: task, files, decisions) │
│  4. Stop hook: run all verifiers before PR                  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  VERIFIER PIPELINE (Inner Loop)                              │
│  • Schema validation (JSON Schema for PR)                   │
│  • Build verification (Gradle/Maven via MCP)                │
│  • Test execution (via MCP)                                 │
│  • Static analysis (SpotBugs, Error Prone via MCP)          │
│  • LLM Judge: "Does this solve the user's problem?"         │
│    - Vetoes ~25% of sessions; 50% auto-correct              │
│    - Most common trigger: agent exceeds prompt scope        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  PR CREATION                                                 │
│  • Title, description from task spec                         │
│  • Diff + test results + verification summary                │
│  • Auto-assign reviewers based on code ownership             │
└─────────────────────────────────────────────────────────────┘
```

## Key Context Engineering Decisions

### 1. Deterministic Retrieval via SCIP Index
Instead of embedding-based RAG (which fails on code), Minions uses **Source Code Intelligence Protocol (SCIP)** — a compiler-accurate index that resolves definitions and references across 4,000+ repositories.

```python
# JIT retrieval pattern (pseudocode)
class MinionsRetriever:
    def __init__(self, scip_index: SCIPIndex, mcp_client: MCPClient):
        self.scip = scip_index
        self.mcp = mcp_client
    
    def get_context_for_task(self, task: TaskSpec) -> ContextBundle:
        # 1. Identify entry points from task description
        symbols = self._extract_symbols(task.description)
        
        # 2. Deterministic lookups (compiler-accurate)
        definitions = [self.scip.get_definition(s) for s in symbols]
        references = [self.scip.get_references(s) for s in symbols]
        
        # 3. Selective retrieval — only what's needed
        files = self._rank_by_signal(definitions + references)
        return ContextBundle(
            static_rules=STATIC_RULES,
            task_formulation=task.formulation,
            retrieved_files=files[:10],  # Hard cap
            tools=self.mcp.list_tools()
        )
```

### 2. One-Shot = No Conversation History
The agent does not accumulate history. Each task is a fresh context window:
- **Pros**: No context rot, no compaction needed, predictable cost
- **Cons**: Must fit entire task in one window (solved by JIT + deterministic retrieval)

### 3. Comprehensive Prompts as Static Context (Part 2)
Rather than MCP tools for dynamic retrieval, Spotify chose **large static prompts** with comprehensive context:
- Version-controlled, testable, evaluatable prompts
- Migration map tables for field-to-field mappings (Part 4)
- Explicit "where NOT to act" instructions (Part 2, 4)
- Concrete code examples in prompts

> "We prefer to have larger static prompts, which are easier to reason about. You can version-control the prompts, write tests, and evaluate their performance." — Spotify Engineering, Part 2

### 4. Verification as Context Gate (Part 3)
Nothing enters the PR context until it passes the verifier pipeline. The LLM judge is the final gate:
- Runs on a separate model (cheaper than frontier)
- Rubric: correctness, style, test coverage, intent alignment
- Failure → retry with judge feedback (max 2 retries)
- **Judge vetoes ~25% of sessions; agent auto-corrects 50% of those** (see [[04-verifiers-and-mcp|Verifiers and MCP]])

### 5. Verification Loop Architecture (Part 3)

```python
# Verifier abstraction via MCP
class VerifierMCPTool:
    name = "verify"
    description = "Run formatters, linters, and tests for the target repository"
    
    async def call(self, repo: RepoContext) -> VerificationResult:
        # Abstracts build system complexity from agent
        verifier = self._select_verifier(repo)  # Maven, Gradle, dbt, etc.
        return await verifier.run(repo)
```

- **MCP abstraction**: Agent calls generic `verify` tool; backend selects Maven/Gradle/dbt
- **Output summarization**: Regex extracts only relevant error messages (see [[04-verifiers-and-mcp|Verifiers and MCP]])
- **Stop hook integration**: Claude Code stop hook runs all verifiers before PR
- **CI outer loop**: GitHub Actions reruns verifiers post-integration

### 6. Tool Set Curation (Minimal Viable)
| Tool | Purpose | Context Cost |
|------|---------|--------------|
| `go_to_definition` | Navigate to symbol | Low (single file) |
| `find_references` | Find call sites | Medium (bounded to 20) |
| `keyword_search` | Fallback text search | Low (exact match) |
| `run_build` | Compile + package | None (side effect) |
| `run_tests` | Execute test suite | None (side effect) |
| `static_analysis` | SpotBugs, Error Prone | None (side effect) |
| `verify` (MCP) | Unified build/test/lint | None (side effect) |
| `git` (MCP) | Standardized git ops | None (side effect) |
| `bash` (allowlist) | ripgrep, limited cmds | Low |

**No overlapping tools** — each has a distinct, unambiguous purpose.

### 7. Dataset Migration Case Study (Part 4)
- **Challenge**: Migrate 1,800 downstream pipelines from 2 deprecated datasets in 6 months
- **Frameworks**: BigQuery Runner, dbt (standardized), Scio (non-standardized)
- **Result**: 240 automated PRs via Fleetshift; ~10 engineering weeks saved
- **Key insight**: Standardization + testing requirements are prerequisites for agent success

## Results

| Metric | Before Minions | With Minions |
|--------|----------------|--------------|
| **Feature cycle time** | Days-weeks | Minutes-hours |
| **PR size** | Large (many files) | Focused (single feature) |
| **Review time** | Hours | Minutes (verification summary) |
| **Defect rate** | Baseline | Reduced (verifier gate) |
| **Developer satisfaction** | — | High (automation of grunt work) |
| **Judge veto rate** | — | ~25% of sessions |
| **Auto-correction rate** | — | 50% of vetoed sessions |

## Lessons for Context Engineering

1. **Deterministic > Semantic for code** — SCIP index beats embeddings for definition/reference navigation
2. **One-shot forces discipline** — no history to fall back on means context assembly must be correct first try
3. **Verification is context engineering** — the verifier pipeline *is* the quality gate for what enters context
4. **Tool curation prevents bloat** — 6 well-defined tools beat 20 overlapping ones
5. **Observability enables iteration** — cache hit rates, token budgets, judge scores drive improvements
6. **Static prompts > dynamic tools for predictability** — version-controlled prompts are testable; MCP tools add unpredictability dimensions (Part 2)
7. **Standardization is a prerequisite** — non-standardized frameworks (Scio) blocked automation; standardized ones (dbt, BQ) succeeded (Part 4)
8. **Testing infrastructure enables verification** — repos without unit tests lost the verification feedback loop (Part 4)
9. **LLM judge catches scope creep** — most common veto: agent exceeds prompt instructions (Part 3)
10. **Platform integration matters** — Backstage + Fleetshift for lineage, orchestration, monitoring (Part 4)

## Related Concepts

- [[MCP Protocol]] — the protocol Minions uses for tool integration
- [[04-verifiers-and-mcp|Verifiers and MCP]] — the verification pipeline pattern
- [[03-jit-and-subagents|JIT and Subagents]] — JIT retrieval via MCP tools
- [[01-static-rules|Static Rules]] — the cached prefix Minions uses
- [[Maturity Pyramid]] — Minions operates at Level 4-5
- [[Agent Harness]] — the harness architecture around the model
- [[Harness Engineering]] — feedforward/feedback control system

## My Understanding

Minions proves that context engineering at enterprise scale requires **deterministic retrieval** (not just RAG), **verification as a first-class pipeline stage**, and **tool curation** (not tool accumulation). The one-shot architecture eliminates context rot by design but demands that context assembly be correct on the first try — which is exactly what the context engineering discipline provides.

The Spotify series reveals a crucial evolution: they started with dynamic MCP tools but moved to **static comprehensive prompts** for predictability. Their verifier pipeline (computational + LLM judge) is the gold standard for "inner loop" feedback. The dataset migration case study shows that **organizational standardization** (schemas, testing, architecture) is as important as agent capability.

## Sources

- Spotify Engineering, [1,500+ PRs Later: Spotify's Journey with Our Background Coding Agent (Honk, Part 1)](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1), 2025.
- Spotify Engineering, [Background Coding Agents: Context Engineering (Honk, Part 2)](https://engineering.atspotify.com/2025/11/context-engineering-background-coding-agents-part-2), 2025.
- Spotify Engineering, [Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3), 2025.
- Spotify Engineering, [Background Coding Agents: Supercharging Downstream Consumer Dataset Migrations (Honk, Part 4)](https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4), 2026.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Sourcegraph, [SCIP: An Open Code Intelligence Format](https://sourcegraph.com/blog/announcing-scip), 2022.