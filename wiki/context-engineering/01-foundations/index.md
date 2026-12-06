---
type: index
status: draft
tags:
  - llm
  - architecture
  - agents
---

# Context Engineering Foundations

The fundamental constraints that make context engineering a discipline rather than a craft.

## Written Articles

- [[Context Engineering]] — definition, scope, and why it's distinct from prompt engineering
- [[Context Engineering Formal Definition]] — the mathematical formalization: assembly function, optimization objective, information-theoretic and Bayesian lenses
- [[Context Engineering Taxonomy]] — the two-axis map of foundational components and system implementations
- [[Context Rot]] — performance degradation as input length increases
- [[Lost in the Middle]] — positional attention bias in transformer models
- [[Attention Budget]] — the finite capacity every token competes for

## Planned Articles

- Token Economics — cost modeling per route and model tier
- Positional Encoding Deep Dive — RoPE, ALiBi, and attention decay
- Context Window Benchmarks — evaluating effective vs. advertised capacity

## Related Domains

- Pipeline Steps (wiki/context-engineering/02-pipeline-steps/) — the runtime assembly pipeline that consumes these foundations
- Architecture Patterns (wiki/context-engineering/03-architecture-patterns/) — reusable patterns built on these constraints
- Case Studies (wiki/context-engineering/04-case-studies/) — production systems demonstrating these principles at scale