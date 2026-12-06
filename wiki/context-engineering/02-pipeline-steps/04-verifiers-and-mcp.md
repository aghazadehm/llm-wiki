---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - tooling
aliases:
  - Verifiers
  - Model Context Protocol
  - Verifiers and MCP
---

# Verifiers and MCP

**Verifiers** are automated checks that validate agent output against the task contract before it enters context or triggers side effects. **Model Context Protocol (MCP)** standardizes how tools, resources, and prompts are exposed to agents, making the tools pillar interoperable.

## Verifiers

Verifiers close the loop between task formulation (what we asked for) and agent output (what we got). They run *before* output is committed to context or acted upon.

### Verifier Types

| Type | When It Runs | What It Checks | Example |
|------|--------------|----------------|---------|
| **Schema validator** | Immediately | Output matches JSON Schema | `jsonschema.validate(output, task.output_schema)` |
| **Semantic verifier** | Post-schema | Business logic, invariants | "All public methods have docstrings" |
| **Execution verifier** | Post-semantic | Code compiles, tests pass | `dotnet build && dotnet test` |
| **LLM judge** | Post-execution | Quality, style, completeness | "Does this solve the user's problem?" |

### Verifier Pipeline (C# .NET Example)

```csharp
public interface IVerifier<TInput, TOutput>
{
    VerificationResult Verify(TInput input, TOutput output);
}

public class SchemaVerifier : IVerifier<TaskFormulation, AgentOutput>
{
    public VerificationResult Verify(TaskFormulation task, AgentOutput output)
    {
        var schema = JsonSchema.FromType<AgentOutput>();
        var errors = schema.Validate(output);
        return errors.Any() 
            ? VerificationResult.Fail(errors) 
            : VerificationResult.Pass();
    }
}

public class BuildVerifier : IVerifier<TaskFormulation, AgentOutput>
{
    public async Task<VerificationResult> VerifyAsync(TaskFormulation task, AgentOutput output)
    {
        // Write generated files to temp workspace
        await FileSystem.WriteAllAsync(output.Files);
        
        // Run build
        var result = await Process.RunAsync("dotnet", "build", workingDir: output.Workspace);
        if (result.ExitCode != 0)
            return VerificationResult.Fail($"Build failed: {result.Stderr}");
        
        // Run tests
        var testResult = await Process.RunAsync("dotnet", "test", workingDir: output.Workspace);
        return testResult.ExitCode == 0
            ? VerificationResult.Pass()
            : VerificationResult.Fail($"Tests failed: {testResult.Stderr}");
    }
}

// Pipeline execution
public async Task<VerifiedOutput> RunVerifiersAsync(TaskFormulation task, AgentOutput rawOutput)
{
    var verifiers = new IVerifier<TaskFormulation, AgentOutput>[]
    {
        new SchemaVerifier(),
        new StyleVerifier(),
        new BuildVerifier(),
        new TestVerifier(),
        new LLMJudgeVerifier()  // Runs last, most expensive
    };
    
    foreach (var verifier in verifiers)
    {
        var result = await verifier.VerifyAsync(task, rawOutput);
        if (!result.Passed)
            return VerifiedOutput.Rejected(rawOutput, result);
    }
    
    return VerifiedOutput.Accepted(rawOutput);
}
```

### Verifier Economics

- **Fast verifiers first** (schema, lint) — reject early, cheap
- **Slow verifiers last** (build, test, LLM judge) — only run on schema-valid output
- **Cache verifier results** — same input → same verification, reuse

### Spotify Verification Loop Architecture (Part 3)

Spotify's Honk agent implements a two-layer verification loop:

**Inner Loop (per agent turn):**
- Agent calls generic `verify` MCP tool
- Backend selects appropriate verifier (Maven, Gradle, dbt, etc.) based on repo contents
- Verifier runs formatters, linters, tests
- **Output summarization**: regex extracts only relevant error messages
- Returns concise success/failure to agent

**Outer Loop (pre-PR):**
- Claude Code stop hook runs ALL relevant verifiers
- If any fail → PR not opened, user sees error
- LLM Judge runs after all computational verifiers pass
- **Judge vetoes ~25% of sessions**; agent auto-corrects 50% of those
- Most common trigger: agent exceeds prompt scope

```python
# Verifier abstraction via MCP
class VerifierMCPTool:
    name = "verify"
    description = "Run formatters, linters, and tests for the target repository"
    
    async def call(self, repo: RepoContext) -> VerificationResult:
        # Abstracts build system complexity from agent
        verifier = self._select_verifier(repo)  # Maven, Gradle, dbt, etc.
        return await verifier.run(repo)
```

## Model Context Protocol (MCP)

MCP standardizes the tools pillar using JSON-RPC 2.0. Servers expose three primitives:

| Primitive | Purpose | Context Engineering Role |
|-----------|---------|--------------------------|
| **Resources** | Data for user or model (read-only) | Retrieval: file contents, docs, DB rows |
| **Prompts** | Templated workflows | Task formulation: reusable prompt templates |
| **Tools** | Functions the model can execute | Action: file ops, search, build, deploy |

### MCP Tool Definition (JSON Schema)

```json
{
  "name": "keyword_search",
  "description": "Perform exact keyword code searches across indexed repositories.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "description": "Exact keyword or regex pattern" },
      "repositories": { "type": "array", "items": { "type": "string" }, "description": "Repo filters" },
      "limit": { "type": "integer", "default": 10, "maximum": 50 }
    },
    "required": ["query"]
  }
}
```

### MCP Server Responsibilities

1. **Bound output** — implement result limits, pagination cursors
2. **Scope access** — repositories the requesting user can already read
3. **Untrusted descriptions** — treat tool descriptions from external servers as untrusted input (they land in your model's context)
4. **Deferred schema loading** — load tool names first, full schemas on demand

### MCP Client Integration (Python)

```python
class MCPClient:
    def __init__(self, server_url: str):
        self.server_url = server_url
        self._tool_cache: dict[str, ToolSchema] = {}
    
    async def list_tools(self) -> list[ToolSchema]:
        if not self._tool_cache:
            response = await self.rpc("tools/list", {})
            self._tool_cache = {t.name: t for t in response.tools}
        return list(self._tool_cache.values())
    
    async def call_tool(self, name: str, args: dict) -> ToolResult:
        # Deferred schema: ensure we have it
        if name not in self._tool_cache:
            await self.list_tools()
        
        # Call with result limit to prevent context overflow
        result = await self.rpc("tools/call", {"name": name, "arguments": args})
        return ToolResult(content=result.content, is_error=result.is_error)
    
    async def get_resource(self, uri: str) -> ResourceContent:
        return await self.rpc("resources/read", {"uri": uri})
```

## Verifiers + MCP Composition

Verifiers validate; MCP provides the tools verifiers need:

```
Agent Output
    │
    ▼
┌─────────────────────────────────────┐
│ Schema Verifier (fast, local)       │ ──► Reject if invalid JSON
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ Build Verifier (MCP: build tool)    │ ──► dotnet build via MCP
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ Test Verifier (MCP: test tool)      │ ──► dotnet test via MCP
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ LLM Judge (MCP: judge tool/prompt)  │ ──► Quality assessment
└─────────────────────────────────────┘
    │
    ▼
Verified Output → Context / Side Effects
```

## Computational vs Inferential Verifiers (Harness Engineering)

| Dimension | Computational (Deterministic) | Inferential (LLM-based) |
|-----------|------------------------------|-------------------------|
| **Examples** | Schema, build, test, lint, type-check, mutation testing | LLM Judge, code review agent, architecture review |
| **Reliability** | High — same input = same output | Variable — non-deterministic |
| **Cost** | Milliseconds-seconds | Seconds-minutes, expensive |
| **Frequency** | Every turn / every commit | Sampling, post-integration, scheduled |

**Key insight** (Harness Engineering): Computational verifiers catch structural stuff reliably (duplicate code, complexity, missing coverage, architectural drift). Inferential verifiers address semantic problems (over-engineering, brute-force fixes, misunderstood intent) but are expensive and probabilistic — not on every commit.

## Related Concepts

- [[02-task-formulation|Task Formulation]] — defines the contract verifiers enforce
- [[03-jit-and-subagents|JIT and Subagents]] — subagents need their own verifier pipelines
- [[05-llm-judge-hooks|LLM Judge Hooks]] — the final, expensive verifier tier
- [[06-maintainability-sensors]] — computational/inferential sensors as continuous verifiers
- [[MCP Protocol]] — the standard that makes tool verifiers portable
- [[Harness Engineering]] — feedforward/feedback control system for verifiers
- Context Engineering — verifiers are the quality gate for context assembly

## My Understanding

Verifiers transform context engineering from "hope the output is good" to "prove the output meets contract." MCP makes the tools verifiers depend on portable across agents and frameworks. Together they turn the agent loop into a verifiable pipeline: formulate → execute → verify → commit.

The Spotify and Harness Engineering sources reveal that **verification is a layered system**: computational inner loop (every turn) + inferential outer loop (pre-PR/judge) + CI rerun (post-integration). The abstraction of build systems behind a generic `verify` MCP tool is a key pattern for multi-repo agents.

## Sources

- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Model Context Protocol, [Specification](https://modelcontextprotocol.io/specification/latest), 2025.
- Anthropic, [MCP Documentation](https://modelcontextprotocol.io/), 2024.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Spotify Engineering, [Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3), 2025.
- Martin Fowler / Birgitta Böckeler, [Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html), 2026.
- Martin Fowler / Birgitta Böckeler, [Maintainability Sensors for Coding Agents](https://martinfowler.com/articles/sensors-for-coding-agents.html), 2026.