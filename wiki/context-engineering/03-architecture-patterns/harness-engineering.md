---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - process
aliases:
  - Harness Engineering
  - Feedforward Feedback
  - Cybernetic Governor
  - harness-engineering
  - harness engineering
---

# Harness Engineering

**Harness Engineering** is the discipline of building feedforward guides and feedback sensors that regulate a coding agent toward desired codebase states. It treats the agent harness as a **cybernetic governor** combining anticipation (feedforward) and observation (feedback) to increase trust and reduce supervision.

## The Three Concentric Contexts

| Context | Scope | Examples |
|---------|-------|----------|
| **Model** | Core intelligence | LLM weights, post-training |
| **Builder Harness** | Agent product internals | System prompt, retrieval, orchestration |
| **User Harness** | Outer customization | AGENTS.md, Skills, custom linters, review agents |

The user harness is where teams encode their specific conventions, architecture, and quality standards.

## Feedforward Controls (Guides)

Guides anticipate agent behavior and steer it **before** it acts. They increase the probability of good results on the first attempt.

| Type | Computational | Inferential |
|------|---------------|-------------|
| **Coding conventions** | — | AGENTS.md, Skills |
| **Project bootstrap** | Codemods, scripts | Skill with instructions + script |
| **Structural rules** | OpenRewrite recipes, dependency-cruiser | — |
| **Architecture docs** | architecture.md | — |

## Feedback Controls (Sensors)

Sensors observe **after** the agent acts and enable self-correction. Most powerful when they produce signals optimized for LLM consumption — custom messages with self-correction guidance (a "positive kind of prompt injection").

| Type | Computational | Inferential |
|------|---------------|-------------|
| **Static analysis** | ESLint, type checker, Semgrep, dependency-cruiser | — |
| **Tests** | Unit, integration, mutation testing | — |
| **Code review** | — | Review agents, Skills |
| **Architecture fitness** | ArchUnit, performance tests | Architecture review skills |
| **Security** | GitLeaks, SAST | Security review prompts |
| **Drift detection** | Dead code, dependency freshness | Modularity review skills |

## Computational vs Inferential

See [[04-verifiers-and-mcp|Verifiers and MCP]] for the detailed comparison table.

**Computational sensors** catch structural stuff reliably: duplicate code, complexity, missing coverage, architectural drift, style violations. Cheap, proven, deterministic.

**Inferential sensors** address semantic problems: semantically duplicate code, redundant tests, brute-force fixes, over-engineering. Expensive, probabilistic. Not on every commit.

## The Steering Loop

The human's job is to **steer** the agent by iterating on the harness. When an issue happens multiple times:
1. Improve feedforward guides to make it less probable
2. Add feedback sensors to catch it earlier
3. Use AI to improve the harness (write structural tests, generate rules from patterns, scaffold custom linters)

## Timing: Keep Quality Left

Distribute sensors across the change lifecycle by cost/speed/criticality:

| Stage | Sensors | Rationale |
|-------|---------|-----------|
| **Pre-commit** | Linters, type check, fast tests, basic review agent | Cheap, fast, catches issues before they enter history |
| **Post-integration (CI)** | All pre-commit + mutation testing, broader review | Clean infrastructure, integrated state |
| **Continuous (scheduled)** | Security review, dependency freshness, modularity review | Drift accumulates gradually |
| **Runtime** | SLO degradation, log anomaly sampling | Production feedback |

## Regulation Categories

The harness regulates three dimensions of desired state:

### 1. Maintainability Harness
Regulates internal code quality. Easiest type — lots of pre-existing tooling.
- **Computational**: ESLint, type check, mutation testing, dependency-cruiser
- **Inferential**: Semantic duplication, over-engineering detection
- **Gap**: Misdiagnosis, misunderstood instructions — neither catches reliably

### 2. Architecture Fitness Harness
Defines and checks architecture characteristics via **Fitness Functions**.
- Skills for performance requirements + performance tests as feedback
- Logging standards as guide + debugging reflection as feedback

### 3. Behavior Harness (The Elephant)
Functional correctness: does the app behave as needed?
- **Feedforward**: Functional specification (prompt to multi-file descriptions)
- **Feedback**: AI-generated test suite + mutation testing + manual testing
- **Gap**: Faith in AI-generated tests not yet justified. Approved fixtures pattern helps selectively.

## Harnessability

Not every codebase is equally amenable:
- **Strong typing** → natural type-checking sensor
- **Clear module boundaries** → architectural constraint rules
- **Frameworks** (Spring, etc.) → abstract away details agent needn't worry about

**Greenfield**: Bake harnessability in from day one (tech decisions determine governability)
**Legacy**: Hardest where most needed — technical debt makes harness building harder

## Harness Templates

Enterprises have common service topologies (CRUD API, event processor, data dashboard). These evolve into **harness templates**: bundles of guides+sensors for a topology's structure, conventions, and tech stack.

Challenges: versioning, contribution sync, non-deterministic guide/sensor testing.

## Human Role

Humans bring implicit harness: social accountability, aesthetic disgust at complexity, intuition about conventions, organizational memory, awareness of business context. Agents have none of this.

Harnesses externalize and make explicit what human experience brings — but only go so far. Goal: **direct human input to where it's most important**, not eliminate it.

## Open Questions

- How to keep harness coherent as it grows (guides/sensors in sync, non-contradictory)?
- How far can agents make sensible trade-offs when signals conflict?
- If sensors never fire: high quality or inadequate detection?
- How to evaluate harness coverage/quality (like code coverage/mutation testing for tests)?
- Tooling to configure, sync, reason about guides+sensors as a system?

## Related Concepts

- [[Agent Harness]] — the infrastructure this engineering discipline designs
- [[Verifiers and MCP]] — computational sensors via MCP tools
- [[LLM Judge Hooks]] — inferential sensors (LLM as judge)
- [[Maturity Pyramid]] — harness engineering maturity progression
- [[Context Engineering]] — harness is the runtime for context assembly

## My Understanding

Harness engineering reframes agent reliability from "better prompts" to "better control systems." The cybernetic metaphor (feedforward/feedback, computational/inferential, regulation categories) provides a precise vocabulary for what was previously ad-hoc. The key insight: **building a coherent system of guides and sensors is an ongoing engineering practice, not a one-time configuration.**

## Sources

- Martin Fowler / Birgitta Böckeler, [Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html), 2026.
- Martin Fowler / Birgitta Böckeler, [Maintainability Sensors for Coding Agents](https://martinfowler.com/articles/sensors-for-coding-agents.html), 2026.
- LangChain, [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness), 2026.
- OpenAI, [Harness Engineering](https://openai.com/index/harness-engineering/), 2026.
- Stripe, [Minions: Stripe's One-Shot, End-to-End Coding Agents](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents), 2026.