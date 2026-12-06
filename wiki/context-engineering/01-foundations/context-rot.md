---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Context Rot
---

# Context Rot

**Context Rot** is the degradation of LLM performance as input length increases, even on simple tasks. It is a structural property of transformer attention, not a limit a vendor can raise.

## Mechanism

Dense self-attention compares tokens pairwise, with n tokens producing on the order of n² relationships. As context grows:

1. **Irrelevant information buries signal** — every added token draws from a finite attention budget
2. **Distractors confuse relevance detection** — content that sounds related but isn't useful degrades the model's ability to identify what matters
3. **Performance drops non-linearly** — models can maintain near-perfect accuracy up to a threshold, then fall off a cliff unpredictably

The [Chroma 2025 study](https://research.trychroma.com/context-rot) tested 18 frontier models and confirmed this degradation is universal and task-dependent.

**Coworker AI framing**: "Adding context often makes output worse. Not slower or more expensive, though also those. Worse. Irrelevant material competes with relevant material, and the more plausible the irrelevant material, the more expensive it is to ignore. This is context rot, and it is the single most common self-inflicted failure in retrieval systems."

## Why Bigger Windows Don't Solve It

| Misconception | Reality |
|---------------|---------|
| "200K tokens means I can send 200K" | The ceiling is not an invitation; effective context is often much smaller |
| Larger window = better recall | Recall degrades with length, not with the limit (Liu et al., *Lost in the Middle*, 2023) |
| Needle-in-haystack benchmarks prove it | These are lexical retrieval tasks, not the semantically flexible work agents do |

**Braintrust finding**: Most context failures produce a plausible response rather than an error, which is why each needs a specific detection signal rather than a general quality check.

## Mitigation Strategies

- **Budget the window as tokens, not "fill it up"** — enforce per-route budgets in code
- **Put stable content first** — role, policies, tool definitions at the top (cacheable prefix)
- **Retrieve selectively** — tune k (often 3–8), require minimum score threshold, deduplicate
- **Compress before truncating** — summarize older turns, extract key facts from long documents
- **Use explicit cache markers** — Anthropic cache breakpoints, OpenAI prefix caching, Gemini explicit cache
- **Filter before rank** — constrain by entity, owner, time period, permission before similarity ranking (Coworker AI)
- **Distinguish durable from live** — don't re-fetch stable facts every session (Coworker AI)
- **Position matters** — put instruction and critical material at edges (Coworker AI)
- **Compact rather than accumulate** — progressive summarization, check what compaction discards (Coworker AI)
- **Split the task** — 100K tokens often = several 10K requests; decomposition sidesteps degradation (Coworker AI, Anthropic)

## Related Concepts

- [[Lost in the Middle]] — positional attention bias that compounds context rot
- [[Attention Budget]] — the finite resource context rot consumes
- [[Context Engineering]] — the discipline of curating what the model sees
- [[RAG]] — retrieval that must be precise to avoid adding distractors
- [[Harness Engineering]] — compaction, tool offloading, skill disclosure as harness-level mitigations
- [[Agent Harness]] — sidecar patterns for token-efficient sensor feedback

## My Understanding

Context rot is the central constraint that makes context engineering a discipline rather than a craft. It forces every design decision: retrieval precision, compression strategy, cache policy, and tool selection. Teams that treat the context window as free space ship agents that get slower and less accurate as context grows.

The Coworker AI and Braintrust sources emphasize that context rot is not a model problem — it's an assembly problem. The fix is not "better models" but "better context engineering": filter before rank, retrieve less but more precisely, distinguish durable from live, and measure token counts by category.

## Sources

- Chroma Research, [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot), 2025.
- Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), 2023.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Coworker AI, [Context Engineering: A Practical Guide](https://coworker.ai/blog/context-engineering), 2026.
- Coworker AI, [What Is Context Rot?](https://coworker.ai/blog/context-rot), 2026.
- Braintrust, [What Is Context Engineering?](https://www.braintrust.dev/articles/what-is-context-engineering), 2026.