---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Static Rules
---

# Static Rules

**Static Rules** are the invariant, cacheable layer of context that loads on every inference call. They form the stable prefix that enables provider caching and keeps critical instructions out of the lossy middle.

## Components

| Component | Purpose | Cache Strategy |
|-----------|---------|----------------|
| **System prompt** | Role, constraints, output format | Byte-identical across all calls |
| **Domain guide** | Policies, style guides, conventions | Updated rarely, versioned |
| **Tool schemas** | Function definitions, input/output types | Stable per agent version |
| **Invariant few-shots** | Canonical examples of desired behavior | Fixed set, ordered weakest-to-strongest |

## Implementation Pattern

```python
# Pseudocode: static context assembly
def build_static_context(agent_config: AgentConfig) -> str:
    parts = []
    parts.append(f"<system>\n{agent_config.system_prompt}\n</system>")
    
    if agent_config.domain_guide:
        parts.append(f"<domain_guide>\n{agent_config.domain_guide}\n</domain_guide>")
    
    if agent_config.tool_schemas:
        parts.append(f"<tool_schemas>\n{json.dumps(agent_config.tool_schemas, indent=2)}\n</tool_schemas>")
    
    if agent_config.invariant_examples:
        parts.append(f"<examples>\n{format_examples(agent_config.invariant_examples)}\n</examples>")
    
    return "\n\n".join(parts)

# Mark for provider caching (Anthropic example)
STATIC_PREFIX = "[CACHE: stable prefix]\n" + build_static_context(config) + "\n[/CACHE]"
```

## Cache Marker Syntax by Provider

| Provider | Mechanism | Syntax |
|----------|-----------|--------|
| **Anthropic** | Cache breakpoints | `{"type": "text", "text": "...", "cache_control": {"type": "ephemeral"}}` |
| **OpenAI** | Automatic prefix caching | Byte-identical prefix (no explicit marker) |
| **Gemini** | Explicit cache | `cached_content` API with TTL |

## Design Principles

1. **Byte-identical across calls** — any change invalidates the cache
2. **Versioned, not dynamic** — update via deployment, not at runtime
3. **Minimal but complete** — everything the agent *always* needs to know
4. **Ordered by stability** — most stable at the very top

## Failure Modes

- **Drift** — runtime modifications to "static" content break caching
- **Bloat** — adding rarely-used tools to every call wastes budget
- **Contradiction** — static rules that fight the model's default behavior cause confused decisions

## Related Concepts

- Prompt Caching — the economic lever static rules enable (see [[LLM Parameters]])
- [[Attention Budget]] — static rules consume budget but enable caching
- [[02-task-formulation|Task Formulation]] — dynamic layer that sits below static rules
- Context Engineering — the discipline that separates static from dynamic

## My Understanding

Static rules are the foundation of a production context pipeline. They are not "prompts" — they are infrastructure. The discipline is in keeping them truly static, versioned, and minimal. Every token here must earn its place by being needed on *every* call.

## Sources

- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Anthropic, [Prompt Caching Documentation](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching), 2024.