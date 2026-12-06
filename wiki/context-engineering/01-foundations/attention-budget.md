---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Attention Budget
---

# Attention Budget

**Attention Budget** is the finite computational and representational capacity of a transformer's self-attention mechanism. Every token in the context window competes for this budget; adding tokens does not increase the budget — it dilutes it.

## The Budget Model

| Resource | Behavior | Constraint |
|----------|----------|------------|
| **Quadratic attention** | n tokens → ~n² pairwise comparisons | Computational cost grows quadratically |
| **Positional bias** | Attention concentrates at start/end | Effective capacity is not uniform |
| **Context rot** | Performance degrades as window fills | Quality drops non-linearly with length |
| **Token cost** | Linear in tokens sent | Latency and dollar cost scale with input |

**Coworker AI framing**: "The discipline is not 'how much can I fit'. It is 'what is the smallest set of things that makes this answer correct.'"

## The Four Input Categories You Budget

Every request is assembled from four sources competing for the same space (Coworker AI):

| Input | What It Is | Failure Mode When Overused |
|-------|------------|---------------------------|
| **Instructions** | System prompt, task framing | Bloated preambles nobody maintains |
| **Retrieval** | Passages pulled for this query | Near-misses crowding out the answer |
| **Tools** | Definitions of what the model can call | Fixed cost on every request, used or not |
| **Memory** | Durable facts from previous sessions | Stale facts asserted confidently |

**Tools are the invisible line item**: Every tool exposed via MCP occupies window space on every request, whether called or not. Connect 50 tools and a meaningful slice of the window is spent before the user types anything. Scoping the tool set is simultaneously cost control, quality control, and security control.

**Braintrust context components**: System instructions, few-shot examples, conversation history, retrieved documents, memory/user state, tool definitions/results, user/account data, application metadata.

## Budgeting Strategies

### 1. Per-Route Token Budgets
Enforce explicit budgets in code for each context component:
```
System prompt:       2,000 tokens (stable, cacheable)
Tool schemas:        3,000 tokens (stable, cacheable)
Session memory:      4,000 tokens (summarized periodically)
Retrieved passages:  3,000 tokens (top-k, re-ranked)
User turn:           1,000 tokens
Reserved output:     4,000 tokens
Total budget:       17,000 tokens (well below 200K ceiling)
```

### 2. Stability Tiering
- **Tier 1 (Top, Cached)**: System prompt, tool definitions, domain guides — byte-identical across calls
- **Tier 2 (Middle, Semi-stable)**: Session summary, long-term memory — changes slowly
- **Tier 3 (Bottom, Dynamic)**: Retrieved chunks, tool outputs, user message — fresh every call

### 3. Retrieval as Filtering, Not Dumping
- Tune k per route (typically 3–8)
- Require minimum similarity threshold
- Deduplicate near-identical passages before they hit the prompt
- Re-rank by signal, not just relevance score

### 4. Compression Before Truncation
- Summarize older conversation turns into rolling recap
- Extract key facts from long documents
- Keep raw source only for spans that actually matter
- Truncation throws away signal; compression preserves it

### 5. Token Budgeting Enforcement (Braintrust)
- **Reserve space** for each part before final assembly
- **Overflow policy**: defined truncation order removing lowest-value material first
- **Log exactly what was dropped** and why
- **Protect instructions**, cap conversation history and tool output

## Measurement (Coworker AI / Braintrust)

You cannot engineer what you don't measure. Most teams measure none of this.

| Metric | Purpose |
|--------|---------|
| **Token counts by category per request** | Instructions, retrieval, tools, memory, conversation — split is almost always surprising |
| **Distribution, not mean** | p99 request is where unbounded retrieval and runaway loops appear |
| **Answer quality vs input size** | Direct test for context rot: short focused prompt vs full production context |
| **Retrieval precision, not just recall** | How many retrieved passages were actually used |
| **Context precision/recall** | Selection quality before assembly |
| **Groundedness** | Claims supported by supplied context |
| **Utilization** | How much supplied info actually contributed |
| **Token share per source** | In trace, reveals context bloat |

All of this lives in **LLM observability** — without it, context engineering is guesswork.

## Related Concepts

- [[Context Rot]] — what happens when the budget is overspent
- [[Lost in the Middle]] — how positional bias distorts budget allocation
- [[Context Engineering]] — the discipline of budgeting the window
- Prompt Caching — economic lever that rewards stable prefixes (see [[LLM Parameters]])
- [[Verifiers and MCP]] — tool definitions as budget line items
- [[Harness Engineering]] — tool curation as cost/quality/security control

## My Understanding

The attention budget is the fundamental constraint that makes context engineering an engineering discipline. Every token is a line item. Teams that treat the window as free space ("the model supports 200K") ship agents that are slower, more expensive, and less accurate. Budgeting per route, tiering by stability, and compressing before truncating are not optimizations — they are the baseline for production systems.

The Coworker AI and Braintrust sources emphasize that **measurement is the prerequisite for engineering**. Token counts by category, p99 distributions, and retrieval precision vs recall are the instrumentation that changes behavior. Tools are the consistently missed line item — scoping them is a three-for-one win (cost, quality, security).

## Sources

- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Chroma Research, [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot), 2025.
- Coworker AI, [Context Engineering: A Practical Guide](https://coworker.ai/blog/context-engineering), 2026.
- Braintrust, [What Is Context Engineering?](https://www.braintrust.dev/articles/what-is-context-engineering), 2026.