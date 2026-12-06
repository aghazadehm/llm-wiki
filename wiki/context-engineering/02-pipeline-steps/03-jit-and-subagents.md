---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Just-in-Time Context
  - Subagent Architecture
  - JIT and Subagents
---

# JIT and Subagents

**Just-in-Time (JIT) Context** and **Subagent Architectures** are two complementary strategies for managing context in long-horizon agent tasks. JIT defers loading heavy context until a tool call demands it; subagents isolate focused work into clean, independent context windows.

## Just-in-Time Context

Traditional RAG pre-loads all potentially relevant data. JIT loads lightweight references (file paths, query IDs, document handles) and resolves them at runtime via tools.

### JIT Pattern

```python
# Instead of loading 50 files upfront:
# BAD: context = read_all_files(repo)  # 500K tokens

# GOOD: Load handles, resolve on demand
class JITRetriever:
    def __init__(self, index: CodeIndex):
        self.index = index
    
    def get_handles(self, query: str) -> list[FileHandle]:
        # Returns lightweight metadata only (~50 tokens per result)
        return self.index.search(query, k=20)
    
    def resolve(self, handle: FileHandle) -> str:
        # Tool call: loads full content only when agent requests it
        return self.index.read_file(handle.path)

# Agent sees: [FileHandle(path="auth/jwt.py", symbols=["verify_token"]), ...]
# Agent calls: read_file(handle) → gets full content when needed
```

### Benefits

| Aspect | Pre-retrieval | JIT |
|--------|---------------|-----|
| **Token cost** | High upfront | Pay per use |
| **Precision** | Low (noise in window) | High (agent chooses) |
| **Latency** | Fast first turn | Slower per tool call |
| **Scalability** | Breaks at ~400K LOC | Scales to millions of lines |

### When to Use Each

- **Pre-retrieve**: Essential baseline (system prompt, core tool defs, 3-5 high-signal docs)
- **JIT**: Exploration, large codebases, multi-repo tasks, when precision > speed

## Subagent Architectures

Subagents give focused work its own clean context window. A coordinator holds the plan; subagents do deep technical work and return distilled results.

### Pattern

```
Coordinator (planning context)
├── Subagent: Researcher (search tools + retrieved docs)
├── Subagent: Coder (file read/write + linter + tests)
├── Subagent: Reviewer (diff + style guide + security rules)
└── Subagent: Documenter (codebase + API specs + examples)
```

### Implementation (Python/asyncio)

```python
async def run_subagent(task: Subtask, tools: ToolSet, context_budget: int) -> SubagentResult:
    # Fresh context window per subagent
    context = build_context(
        static_rules=COORDINATOR_STATIC_RULES,
        task_formulation=task.formulation,
        tools=tools.filter(task.required_tools),
        budget=context_budget
    )
    
    # Run agent loop in isolated context
    result = await agent_loop(context, max_turns=task.max_turns)
    
    # Return distilled output, not raw history
    return SubagentResult(
        summary=result.summary,
        artifacts=result.artifacts,  # files changed, tests added, etc.
        decisions=result.decisions,  # why X over Y
        failed_approaches=result.failed_approaches  # prevent retry
    )
```

### Compaction Prompt for Subagent Handoff

```text
Summarize this subagent session for the coordinator. Preserve:
1. The task statement and success criteria.
2. File paths inspected and what each contained.
3. Decisions taken and the reason for each.
4. Approaches already tried that failed, and why.
Everything else may be dropped.
```

### Coordination Overhead

| Benefit | Cost |
|---------|------|
| Most headroom per task | Most coordination complexity |
| Isolation prevents context poisoning | Subagent that retrieves badly returns confident wrong summary |
| Parallel execution possible | Debugging requires tracing across contexts |

## Related Concepts

- [[01-static-rules|Static Rules]] — shared stable prefix for all subagents
- [[02-task-formulation|Task Formulation]] — each subagent gets its own task contract
- [[04-verifiers-and-mcp|Verifiers and MCP]] — validation of subagent outputs
- [[Context Rot]] — what subagents avoid by window isolation
- Compaction — alternative to subagents for single-agent long runs

## My Understanding

JIT and subagents are not mutually exclusive — they compose. A coordinator uses JIT to stay light; subagents use JIT internally. The key insight: **context is a runtime decision, not a design-time artifact**. Every token in the window should be there because the agent *chose* it, not because the pipeline *dumped* it.

## Sources

- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Anthropic, [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), 2024.
- LangChain, [Context Engineering for Agents](https://blog.langchain.com/context-engineering-for-agents/), 2025.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.