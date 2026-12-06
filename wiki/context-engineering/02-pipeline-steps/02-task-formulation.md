---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
aliases:
  - Task Formulation
---

# Task Formulation

**Task Formulation** is the dynamic layer that defines what the agent should accomplish on this specific call. It sits below static rules and above retrieved context, translating user intent into structured instructions the model can execute reliably.

## Components

| Component | Purpose | Example |
|-----------|---------|---------|
| **Task statement** | One-sentence goal, delimited | `<task>Refactor the auth module to use JWT</task>` |
| **Structured input schema** | Expected fields, types, constraints | JSON Schema for parameters |
| **Output contract** | Exact format the model must produce | JSON with required fields, enum values |
| **Constraints & guardrails** | Must/must-not rules for this task | "Do not modify tests", "Use existing DI container" |
| **Success criteria** | How to verify completion | "All tests pass", "No lint errors" |

## Structured Input/Output Pattern

```json
{
  "task": "Generate search subtasks for deep research",
  "input_schema": {
    "type": "object",
    "properties": {
      "user_query": { "type": "string" },
      "current_date": { "type": "string", "format": "date-time" },
      "max_subtasks": { "type": "integer", "minimum": 1, "maximum": 10 }
    },
    "required": ["user_query", "current_date"]
  },
  "output_schema": {
    "type": "object",
    "properties": {
      "subtasks": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "id": { "type": "string" },
            "query": { "type": "string" },
            "source_type": { "type": "string", "enum": ["web", "news", "academic", "specialized"] },
            "time_period": { "type": "string", "enum": ["today", "last_week", "recent", "past_year", "all_time"] },
            "domain_focus": { "type": "string" },
            "priority": { "type": "integer", "minimum": 1, "maximum": 5 }
          },
          "required": ["id", "query", "source_type", "priority"]
        }
      }
    },
    "required": ["subtasks"]
  },
  "constraints": [
    "Create 2-5 subtasks covering different aspects",
    "Infer start_date/end_date from current_date and time_period",
    "Use ISO 8601 format for dates"
  ]
}
```

## Delimiter Discipline

Use explicit delimiters to separate concerns:
```
<system>
[Static rules — cached]
</system>

<task>
[Task formulation — this call's goal]
</task>

<context>
[Retrieved passages, tool outputs, memory — dynamic]
</context>

<user>
[User message — always at the bottom]
</user>
```

## Intent Engineering Connection

Task formulation bridges **context engineering** (what the model knows) and **intent engineering** (what the model should try to do). A well-formed task statement:
- Defines "done" explicitly
- States trade-offs the model may make
- Names the failure mode to avoid

> "If your agent has good tools and still flails, check what you told it to want before you rebuild the pipeline." — Sourcegraph, *Context Engineering for AI Agents*, 2026

## Related Concepts

- [[01-static-rules|Static Rules]] — the stable layer above task formulation
- [[03-jit-and-subagents|JIT and Subagents]] — dynamic retrieval triggered by task needs
- [[04-verifiers-and-mcp|Verifiers and MCP]] — validation that task output meets contract
- [[05-llm-judge-hooks|LLM Judge Hooks]] — evaluation of task completion quality
- Intent Engineering — the goal layer that guides formulation

## My Understanding

Task formulation is where prompt engineering graduates to context engineering. It's not "write a better prompt" — it's "define a structured contract the system assembles at runtime." The schema, constraints, and success criteria are code, not copy. They version, test, and observe like any other component.

## Sources

- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Elastic, [Context Engineering vs. Prompt Engineering](https://www.elastic.co/search-labs/blog/context-engineering-vs-prompt-engineering), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.