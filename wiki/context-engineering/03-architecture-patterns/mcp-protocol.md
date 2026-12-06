---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - tooling
aliases:
  - Model Context Protocol
  - MCP
  - MCP Protocol
---

# MCP Protocol

**Model Context Protocol (MCP)** is the standard for exposing tools, resources, and prompts to LLM agents. It uses JSON-RPC 2.0 over stdio, HTTP, or WebSocket, and borrows design principles from the Language Server Protocol (LSP).

## Architecture

```
┌─────────────┐     JSON-RPC 2.0      ┌─────────────┐
│   Host      │ ◄──────────────────►  │   Server    │
│  (Agent)    │                       │  (Provider) │
└─────────────┘                       └─────────────┘
       │                                    │
       ▼                                    ▼
┌─────────────┐                       ┌─────────────┐
│  Client     │                       │  Resources  │
│  (Transport)│                       │  Prompts    │
└─────────────┘                       │  Tools      │
                                       └─────────────┘
```

## Three Primitives

| Primitive | Direction | Use Case | Context Engineering Role |
|-----------|-----------|----------|--------------------------|
| **Resources** | Server → Client | Read-only data (files, docs, DB rows) | Retrieval pillar — deterministic, cacheable |
| **Prompts** | Server → Client | Templated workflows, few-shot bundles | Task formulation pillar — reusable, versioned |
| **Tools** | Client → Server | Functions with side effects (write, search, build) | Tools pillar — bounded, scoped, verifiable |

## Resource Example

```json
// Request
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "resources/read",
  "params": { "uri": "file:///repo/src/auth/jwt.cs" }
}

// Response
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "contents": [{
      "uri": "file:///repo/src/auth/jwt.cs",
      "mimeType": "text/plain",
      "text": "namespace Auth { public class JwtService { ... } }"
    }]
  }
}
```

## Prompt Example

```json
// Request
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "prompts/get",
  "params": { 
    "name": "code-review",
    "arguments": { "language": "csharp", "focus": "security" }
  }
}

// Response
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "description": "Security-focused code review prompt for C#",
    "messages": [{
      "role": "user",
      "content": "Review this C# code for security vulnerabilities:\n{{code}}"
    }]
  }
}
```

## Tool Example (with Result Bounding)

```json
// Request
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "keyword_search",
    "arguments": { "query": "JwtService", "limit": 10 }
  }
}

// Response (bounded to prevent context overflow)
{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {
    "content": [{
      "type": "text",
      "text": "Found 3 results:\n1. src/auth/JwtService.cs:45 - class JwtService\n2. tests/auth/JwtServiceTests.cs:12 - test class\n3. src/auth/TokenValidator.cs:78 - uses JwtService"
    }],
    "isError": false,
    "_meta": { "cursor": "next-page-token", "total": 47 }
  }
}
```

## Security Model

1. **Tool descriptions are untrusted input** — they land in your model's context; a malicious server can inject instructions
2. **Scope to operator permissions** — MCP access cannot widen an agent's reach past its operator
3. **Bound all outputs** — result limits, pagination cursors, token budgets
4. **No free tier for enterprise servers** — Sourcegraph MCP requires Enterprise plan

## Client Implementation (C# .NET)

```csharp
public class McpClient : IAsyncDisposable
{
    private readonly JsonRpc _rpc;
    private readonly Dictionary<string, ToolSchema> _toolCache = new();
    
    public McpClient(string serverUrl)
    {
        var handler = new HttpMessageHandler();
        _rpc = new JsonRpc(new HttpClient(handler) { BaseAddress = new Uri(serverUrl) });
    }
    
    public async Task<IReadOnlyList<ToolSchema>> ListToolsAsync(CancellationToken ct = default)
    {
        if (_toolCache.Count == 0)
        {
            var response = await _rpc.InvokeAsync<ToolsListResponse>("tools/list", ct);
            foreach (var tool in response.Tools)
                _toolCache[tool.Name] = tool;
        }
        return _toolCache.Values.ToList();
    }
    
    public async Task<ToolResult> CallToolAsync(string name, object arguments, CancellationToken ct = default)
    {
        if (!_toolCache.ContainsKey(name))
            await ListToolsAsync(ct);
        
        var response = await _rpc.InvokeAsync<ToolCallResponse>("tools/call", new { name, arguments }, ct);
        return new ToolResult(response.Content, response.IsError);
    }
    
    public async Task<ResourceContent> ReadResourceAsync(string uri, CancellationToken ct = default)
    {
        var response = await _rpc.InvokeAsync<ResourceReadResponse>("resources/read", new { uri }, ct);
        return response.Contents.First();
    }
    
    public async ValueTask DisposeAsync() => await _rpc.DisposeAsync();
}

// Usage in agent pipeline
public class McpToolProvider : IToolProvider
{
    private readonly McpClient _client;
    
    public async Task<ToolResult> ExecuteAsync(string toolName, JsonElement args)
    {
        return await _client.CallToolAsync(toolName, args);
    }
}
```

## Server Implementation Pattern (Python)

```python
from mcp.server import Server
from mcp.types import Tool, Resource, Prompt

server = Server("code-intelligence")

@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="keyword_search",
            description="Exact keyword code search",
            inputSchema={...}
        ),
        Tool(
            name="go_to_definition",
            description="Navigate to symbol definition",
            inputSchema={...}
        ),
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "keyword_search":
        results = await code_index.search(arguments["query"], limit=arguments.get("limit", 10))
        return [TextContent(type="text", text=format_results(results))]
    # ... other tools

@server.list_resources()
async def list_resources() -> list[Resource]:
    return [
        Resource(uri="file:///repo/{path}", name="Repository File", mimeType="text/plain"),
    ]

@server.read_resource()
async def read_resource(uri: str) -> ReadResourceResult:
    path = uri.replace("file:///repo/", "")
    content = await file_store.read(path)
    return ReadResourceResult(contents=[ResourceContent(uri=uri, text=content)])
```

## Context Engineering Integration

MCP standardizes the **tools pillar** so context engineering decisions (which tools to expose, what schemas to load, how to bound outputs) become portable across agents and frameworks.

| Decision | MCP Mechanism |
|----------|---------------|
| Which tools to load | `tools/list` — expose core set, not full suite |
| When to load schemas | Deferred: names first, schemas on demand |
| How to bound outputs | Result limits + pagination cursors in `_meta` |
| How to scope access | Server enforces operator's repository permissions |

## Related Concepts

- [[04-verifiers-and-mcp|Verifiers and MCP]] — verifiers that use MCP tools for validation
- [[03-jit-and-subagents|JIT and Subagents]] — subagents discover tools via MCP
- [[01-static-rules|Static Rules]] — tool schemas as cacheable static context
- Context Engineering — MCP makes the tools pillar interoperable

## My Understanding

MCP is not just "tool calling" — it's a protocol for **context engineering the tools pillar**. It separates tool discovery from schema loading, bounds outputs by design, and makes the agent's executable surface portable. The security model (untrusted descriptions, scoped access) is not optional — it's what makes MCP viable in enterprise.

## Sources

- Model Context Protocol, [Specification](https://modelcontextprotocol.io/specification/latest), 2025.
- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- Anthropic, [MCP Documentation](https://modelcontextprotocol.io/), 2024.
- Sourcegraph, [MCP Server Documentation](https://sourcegraph.com/docs/api/mcp), 2026.