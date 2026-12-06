---
type: index
status: draft
tags:
  - llm
  - architecture
  - agents
---

# Context Engineering Pipeline Steps

The runtime pipeline that assembles context on every inference call.

## Written Articles

- [[01-static-rules]] — invariant, cacheable layer (system prompt, tool schemas, domain guides)
- [[02-task-formulation]] — dynamic task contract with structured I/O schemas
- [[03-jit-and-subagents]] — just-in-time retrieval and subagent isolation
- [[04-verifiers-and-mcp]] — verification pipeline and Model Context Protocol integration
- [[05-llm-judge-hooks]] — LLM-based semantic evaluation as final quality gate
- [[06-maintainability-sensors]] — computational and inferential feedback sensors for code quality

## Planned Articles

- Compaction Strategies — when and how to summarize history
- Memory Systems — session summary, long-term facts, invalidation
- Model Routing — cheap → medium → frontier by task complexity
- Context Assembly Workflow — gather, filter, dedupe, compress, order, budget (Braintrust)

## Related Domains

- Foundations (wiki/context-engineering/01-foundations/) — the constraints this pipeline manages
- Architecture Patterns (wiki/context-engineering/03-architecture-patterns/) — patterns this pipeline composes at runtime
- Case Studies (wiki/context-engineering/04-case-studies/) — production deployments of this pipeline