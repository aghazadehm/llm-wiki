---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Context Engineering
  - Context Engineering Definition
---

# What Is Context Engineering?

**Context Engineering** is the discipline of designing and managing everything a language model receives for a single inference request — the complete assembled payload of instructions, retrieved evidence, conversation history, tool definitions, memory records, user data, and runtime metadata — including how each component is selected, ordered, compressed, and fitted within the context window.

## The Core Distinction

| Practice | What It Controls | When It Changes |
|----------|------------------|-----------------|
| **Prompt Engineering** | The instructions, examples, and output format *inside* the payload | On deliberate edits, versioned like code |
| **Context Engineering** | The *complete payload assembled for each request*: selection, ordering, freshness, compression, and token budget | Every request, as retrieval results, history, memory, and application state change |

**Prompt engineering has not stopped mattering. It has stopped being where the gains are**, because a well-phrased instruction sitting on top of badly chosen context still produces a bad answer.

## The Four Input Categories

See [[Attention Budget]] for the detailed table of Instructions, Retrieval, Tools, and Memory — the four sources competing for the same token budget, and their failure modes when overused.

**Key insight**: Tools are the invisible line item. Every tool exposed via MCP occupies window space on every request, whether called or not.

## The Context Assembly Pipeline

Context assembly is the request-time pipeline that turns candidate information into the exact payload sent to the model:

```
1. GATHER          →  Collect from retrieval, memory, tools, app state
2. FILTER & RANK   →  Score against request, apply relevance thresholds, rerank
3. DEDUPE & RESOLVE → Collapse overlapping sources, apply precedence rules
4. COMPRESS        →  Summarize history, narrow documents, reduce tool output
5. ORDER & FORMAT  →  Arrange with deliberate sequence, consistent labels
6. ENFORCE BUDGET  →  Measure against limit, truncate lowest-value first
7. EXECUTE         →  Send to model, capture response + metadata
8. TRACE           →  Record selected sources, order, age, token share, decisions
9. SCORE & FEEDBACK → Evaluate, move failures to regression datasets
```

(Adapted from Braintrust's 9-stage assembly workflow)

## Why It Became the Harder Problem

**When windows were small, the constraint was capacity: fit the task in.** Now that windows are large (100K–1M+ tokens), the constraint is **attention**: the model can technically receive vast input but does not use all of it well.

Two consequences:

1. **Adding context often makes output worse** — Irrelevant material competes with relevant material; the more plausible the irrelevant material, the more expensive it is to ignore. This is *context rot* ([[Context Rot]]).

2. **The stated window is not the usable window** — Models attend unevenly across long inputs (lost in the middle). Material at the start and end is used more reliably than material in the middle ([[Lost in the Middle]]).

So the discipline is not "how much can I fit." It is **"what is the smallest set of things that makes this answer correct."**

## Foundational Constraints

- [[Context Rot]] — Performance degrades as input length increases, even on simple tasks
- [[Lost in the Middle]] — Positional attention bias: middle of context window is a low-attention zone
- [[Attention Budget]] — Finite capacity every token competes for; budgeting per route is baseline engineering

## Pipeline Steps

- [[01-static-rules|Static Rules]] — Invariant, cacheable layer (system prompt, tool schemas, domain guides)
- [[02-task-formulation|Task Formulation]] — Dynamic task contract with structured I/O schemas
- [[03-jit-and-subagents|JIT & Subagents]] — Just-in-time retrieval; subagent isolation for clean windows
- [[04-verifiers-and-mcp|Verifiers & MCP]] — Computational + inferential verification pipeline
- [[05-llm-judge-hooks|LLM Judge Hooks]] — Semantic evaluation as final quality gate
- [[06-maintainability-sensors|Maintainability Sensors]] — Continuous computational/inferential feedback

## Architecture Patterns

- [[MCP Protocol]] — Standardized tools, resources, prompts via JSON-RPC 2.0
- [[Maturity Pyramid]] — Five levels: static prompts → structured + RAG → conditional → caching/memory/measurement → semantic caching/runtime budgeting/inline evals
- [[Agent Harness]] — Model + Harness: filesystem, sandbox, verification, context management
- [[Harness Engineering]] — Feedforward guides + feedback sensors as cybernetic governor

## Case Studies

- [[Spotify Honk]] — One-shot coding agent at 4,000+ repos: deterministic SCIP retrieval, static prompts, verification loops, LLM judge

## Measurement

See [[Attention Budget]] for the measurement framework: token counts by category, p99 distributions, answer quality vs input size, retrieval precision, groundedness, utilization, and token share per source.

## Related Concepts

- [[Context Engineering Formal Definition]] — the mathematical formalization of the payload-assembly view
- [[Context Engineering Taxonomy]] — the components-and-implementations map of the field
- [[Prompt Engineering]] — phrasing the instruction; distinct from assembling the payload
- [[RAG]] — supplies candidates that context engineering selects from
- Memory Systems — durable facts across sessions; requires freshness validation (planned)
- LLM Observability — where token counts, groundedness, utilization live (planned)

## My Understanding

Context engineering is not "better prompts" — it's **treating the assembled request as engineered infrastructure**. Every token is a line item with a cost (latency, dollars, attention dilution) and a value signal. The discipline emerged when context windows grew large enough that the bottleneck shifted from *capacity* to *attention management*. Teams that measure token counts by category, enforce per-route budgets, filter before ranking, and trace assembly decisions ship reliable agents; teams that treat the window as free space ship agents that get slower, more expensive, and less accurate as context grows.

## Sources

- Braintrust, [What Is Context Engineering?](https://www.braintrust.dev/articles/what-is-context-engineering), 2026.
- Coworker AI, [Context Engineering: A Practical Guide](https://coworker.ai/blog/context-engineering), 2026.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Elastic, [Context Engineering vs. Prompt Engineering](https://www.elastic.co/search-labs/blog/context-engineering-vs-prompt-engineering), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Chroma Research, [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot), 2025.
- Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), 2023.