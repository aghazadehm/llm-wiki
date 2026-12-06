---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Lost in the Middle
---

# Lost in the Middle

**Lost in the Middle** is the phenomenon where LLM performance degrades significantly when relevant information is placed in the middle of a long context window, compared to the beginning or end.

## Mechanism

The positional encoding method used in most modern LLMs (Rotary Position Embedding, RoPE) introduces a decay effect that makes tokens far from both the start and end of the sequence land in a low-attention zone. Newer models have reduced the severity, but no production model has fully eliminated it.

The attention mechanism compares every token against every other token, but attention is not distributed evenly:
- **High attention** at the beginning (primacy effect)
- **High attention** at the end (recency effect)
- **Significant drop-off** in the middle

Liu et al. (2023) found accuracy can drop by over 30% when relevant information is in the middle versus the beginning or end.

## Implications for Context Engineering

| Placement | Attention | Use For |
|-----------|-----------|---------|
| **Top of window** | Highest | System prompt, policies, invariant tool definitions, critical instructions |
| **Bottom of window** | High | User query, retrieved passages, tool outputs, conversation history |
| **Middle** | Low | Avoid placing critical information here |

## Mitigation Strategies

1. **Stable-first ordering** — put unchanging content (system prompt, tool schemas) at the top where it stays cached
2. **Dynamic content at the bottom** — user turns, retrieved docs, tool results assemble per-request at the bottom
3. **Explicit cache markers** — mark stable prefixes for provider caching (Anthropic, OpenAI, Gemini)
4. **Hierarchical context loading** — design each layer (system, memory, retrieval, tools, user) as its own slot with its own budget
5. **Re-rank retrieved chunks** — put highest-signal passages at top or bottom of retrieval block, never buried

## Related Concepts

- [[Context Rot]] — the broader degradation that lost-in-the-middle compounds
- [[Attention Budget]] — the finite resource unevenly distributed by positional bias
- [[Context Engineering]] — the discipline that must account for positional effects
- [[RAG]] — retrieval systems that must order results by signal, not just relevance score

## My Understanding

Lost in the Middle is not a bug — it's a structural property of transformer attention. Every context engineering decision (what to retrieve, where to place it, what to cache) must account for this bias. The "stable first, dynamic last" pattern is not stylistic; it's what makes caching work and keeps critical instructions out of the lossy middle.

## Sources

- Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), 2023.
- ByteByteGo, [A Guide to Context Engineering for LLMs](https://blog.bytebytego.com/p/a-guide-to-context-engineering-for), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.