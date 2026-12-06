---
type: index
status: draft
tags:
  - llm
  - architecture
  - agents
---

# Context Engineering

The discipline of designing what an LLM sees on every inference call: static rules, retrieval, memory, tools, verification, and the pipelines that assemble them.

## Subdomains

| Subdomain                    | Description                                                                                | Index                                                        |
| ---------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| **01-foundations**           | Fundamental constraints: context rot, lost in the middle, attention budget                 | `wiki/context-engineering/01-foundations/index.md`           |
| **02-pipeline-steps**        | Runtime assembly pipeline: static rules, task formulation, JIT, verifiers, judges, sensors | `wiki/context-engineering/02-pipeline-steps/index.md`        |
| **03-architecture-patterns** | Reusable patterns: MCP, maturity pyramid, agent harness, harness engineering               | `wiki/context-engineering/03-architecture-patterns/index.md` |
| **04-case-studies**          | Production systems: Spotify Honk (Minions)                                                 | `wiki/context-engineering/04-case-studies/index.md`          |

## Start Here

- [[Context Rot]] — the fundamental constraint that makes context engineering a discipline
- [[Context Engineering Formal Definition]] — the mathematical formalization beneath the practice
- [[Context Engineering Taxonomy]] — the two-axis map of components and implementations
- [[Static Rules]] — the cacheable foundation of every production context pipeline
- [[MCP Protocol]] — the standard for tool/resource/prompt interoperability
- [[Harness Engineering]] — feedforward/feedback control system for agent reliability
- [[Spotify Honk]] — one-shot end-to-end coding agent at 4,000+ repositories