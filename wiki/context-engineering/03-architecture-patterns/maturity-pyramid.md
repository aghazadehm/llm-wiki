---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - process
aliases:
  - Context Engineering Maturity Model
  - Maturity Pyramid
---

# Maturity Pyramid

**Context Engineering Maturity Model** scores context assembly on five levels. Each level adds capabilities that compound — Level 4 teams ship agents that are faster, cheaper, and more accurate because they treat context as infrastructure, not copy.

## The Five Levels

```
Level 5: SEMANTIC CACHING + RUNTIME BUDGETING + INLINE EVALS
    │  ┌─ Semantic cache (embedding-based reuse across similar queries)
    │  ├─ Token budgeting per route, enforced in code
    │  └─ Eval probes run on every deploy (context rot, needle-in-haystack)
    │
Level 4: CACHING + MEMORY + MEASUREMENT
    │  ├─ Explicit cache markers (Anthropic, OpenAI, Gemini)
    │  ├─ Memory layer: session summary + long-term facts with invalidation
    │  ├─ Observability: cache hit rate, token counts, latency per call
    │  └─ Retrieval: re-ranker with hard cap, deduplication
    │
Level 3: RETRIEVAL + CONDITIONAL CONTEXT
    │  ├─ RAG with tuned k and score threshold
    │  ├─ Conditional context: "if X, load Y"
    │  ├─ Few-shot selection by similarity + diversity
    │  └─ Tool descriptions loaded dynamically
    │
Level 2: STRUCTURED PROMPTS + BASIC RETRIEVAL
    │  ├─ System prompt with role, constraints, output format
    │  ├─ Basic RAG (vector search, fixed k)
    │  ├─ Conversation history (truncated, not summarized)
    │  └─ Static tool descriptions
    │
Level 1: STATIC HAND-WRITTEN PROMPTS
       ├─ One prompt template per use case
       ├─ No retrieval, no memory, no caching
       ├─ Context window treated as free space
       └─ Debugging = "rewrite the prompt"
```

## Level-by-Level Capabilities

### Level 1: Static Prompts
- **Artifact**: Prompt template file
- **Failure mode**: Ambiguity, hallucination from missing context
- **Debugging**: Linguistic — "try different wording"
- **Cost model**: Unknown (no token tracking)

### Level 2: Structured + Basic RAG
- **Artifact**: Prompt template + vector index
- **Failure mode**: Context overflow, stale retrieval, distraction
- **Debugging**: Read assembled prompt, check retrieved chunks
- **Cost model**: Tracked but not budgeted

### Level 3: Retrieval + Conditional
- **Artifact**: Retrieval pipeline, conditional context rules
- **Failure mode**: Retrieval precision vs. noise tradeoff, tool bloat
- **Debugging**: Trace retrieval decisions, tool selection
- **Cost model**: Per-route budgets, cache hit rate tracked

### Level 4: Caching + Memory + Measurement (Production Baseline)
- **Artifact**: Cache markers, memory layer, observability stack
- **Key practices** (SurePrompts 12-Point Checklist items 2, 3, 12):
  1. **Stable-first ordering** — static rules at top, dynamic at bottom
  2. **Explicit cache markers** — byte-identical prefixes marked for provider cache
  3. **Instrument and iterate** — log prompt hash, slot sizes, cache status, latency
- **Memory**: Session summary (rolling) + long-term facts (extract/write/retrieve + eviction)
- **Retrieval**: Re-ranker with hard cap, deduplication, minimum score threshold
- **Debugging**: Replay from logs, compare cache hit rates, needle evals

### Level 5: Semantic Caching + Runtime Budgeting + Inline Evals
- **Artifact**: Semantic cache, budget enforcer, eval harness
- **Semantic cache**: Embedding-based reuse across similar queries (not just prefix)
- **Runtime budgeting**: Token budget per route, enforced in code, fail loudly on overshoot
- **Inline evals**: Context rot probes + needle-in-haystack on every deploy
- **Model routing**: Cheap model for draft/classify, frontier for reasoning-heavy turns

## Maturity Assessment Checklist

| Capability | L1 | L2 | L3 | L4 | L5 |
|------------|----|----|----|----|----|
| Static prompt template | ✓ | ✓ | ✓ | ✓ | ✓ |
| Structured I/O schemas | | ✓ | ✓ | ✓ | ✓ |
| Basic RAG (fixed k) | | ✓ | ✓ | ✓ | ✓ |
| Tuned retrieval (k, threshold, dedup) | | | ✓ | ✓ | ✓ |
| Conditional context loading | | | ✓ | ✓ | ✓ |
| Stable-first prompt ordering | | | | ✓ | ✓ |
| Explicit cache markers | | | | ✓ | ✓ |
| Memory layer (session + long-term) | | | | ✓ | ✓ |
| Memory invalidation policy | | | | ✓ | ✓ |
| Observability (cache hit, tokens, latency) | | | | ✓ | ✓ |
| Re-ranker with hard cap | | | | ✓ | ✓ |
| Semantic caching | | | | | ✓ |
| Runtime token budgeting (enforced) | | | | | ✓ |
| Inline eval probes (rot, needle) | | | | | ✓ |
| Model routing by task | | | | | ✓ |

## Level 4 → 5 Transition: What Changes

| Dimension | Level 4 | Level 5 |
|-----------|---------|---------|
| **Caching** | Prefix caching (provider) | Semantic caching (embedding-based, cross-query) |
| **Budgeting** | Per-route budgets (advisory) | Runtime enforcement (fail fast on overshoot) |
| **Evaluation** | Offline benchmarks | Inline probes on every deploy |
| **Model use** | Single model | Routed: cheap → medium → frontier |
| **Debugging** | Replay logs | Replay + counterfactual eval |

## Practical Next Steps by Current Level

| Current Level | Do This Next |
|---------------|--------------|
| **L1** | Add structured output schema + basic RAG (→ L2) |
| **L2** | Tune retrieval (k, threshold, dedup), add conditional loading (→ L3) |
| **L3** | Stable-first ordering, explicit cache markers, memory layer, observability (→ L4) |
| **L4** | Semantic cache, runtime budget enforcer, inline eval probes, model routing (→ L5) |

## Related Concepts

- [[01-static-rules|Static Rules]] — Level 4+ stable-first ordering
- Prompt Caching — Level 4 explicit cache markers (see [[LLM Parameters]])
- Memory Systems — Level 4 memory layer with invalidation
- [[04-verifiers-and-mcp|Verifiers and MCP]] — Level 4+ retrieval with re-ranker
- [[05-llm-judge-hooks|LLM Judge Hooks]] — Level 5 inline evals
- Context Engineering — the discipline this model measures

## My Understanding

The maturity model is not a ladder to climb for its own sake — it's a map of which capabilities compound. Level 4 (caching + memory + measurement) is the production baseline: below it, you're guessing; at it, you're measuring. Level 5 adds the automation that makes measurement continuous. Most teams should target L4 first, then evolve to L5 as volume justifies it.

## Sources

- SurePrompts, [Context Engineering Maturity Model](https://sureprompts.com/glossary/context-engineering-maturity-model), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.