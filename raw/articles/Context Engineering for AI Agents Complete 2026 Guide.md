---
title: "Context Engineering for AI Agents: Complete 2026 Guide"
source: "https://sourcegraph.com/blog/context-engineering"
author:
  - "[[Matt Tanner]]"
published: 2026-09-15
created: 2026-12-06
description: "Context engineering for AI agents: the four pillars, retrieval at codebase scale, failure modes, and the tools that keep agent context accurate in 2026."
tags:
  - "clippings"
---
Most context engineering guides are written against a corpus you could read over a weekend: they name the pillars, warn you about the context window, and stop. Point that same agent at 1.4 million lines of Go across 22,000 files, ask it to trace how one resource allocation mechanism propagates, and it navigates for 6,000 seconds, produces nothing, and scores zero. That run is from our own benchmark. The agent wasn't confused about Kubernetes; it was confused about where to look.

This guide is for platform and ML engineers running agents past the demo stage: the four pillars, the techniques for tasks that outlive one context window, and what breaks when the corpus is millions of lines across thousands of repositories.

## What is context engineering?

Context engineering is the practice of deliberately designing what a model sees on every inference call: the system prompt, the user input, retrieved content, conversation history, tool definitions, tool outputs, and anything the agent has stored in memory between sessions. Prompt engineering shapes one string. Context engineering owns the pipeline that produces it.

The academic framing agrees. [A 2025 survey of over 1,400 papers](https://arxiv.org/abs/2507.13334) defines context engineering as a formal discipline covering context retrieval and generation, context processing and context management, treating RAG, memory, and multi-agent systems as implementations of those components. That split separates the three things teams conflate: getting the right information to the model at the right time, shaping it, and deciding what to discard.

### What counts as "context"?

Everything inside the token budget at inference time, which is more than most teams account for. System prompts and the user's message are obvious. Less obvious: the JSON schema for every tool loaded upfront, every tool result already returned in full, and retrieved chunks that proved irrelevant and never got evicted.

What tool definitions cost is a runtime decision, not a constant. Built-in tools and anything set to load upfront occupy the window on every request, but deferred discovery changes that: Claude Code defaults to a tool search step that loads MCP tool names first and fetches full schemas on demand.

### Why "engineering" and not "prompting"

Because the improvements come from rewiring, not rewording. What gets retrieved, in what order, and what gets evicted when the window fills is systems work: caching policy, eviction policy, and a relevance ranker in new clothes.

## Context engineering vs. prompt engineering

Prompt engineering isn't obsolete. It sits inside context engineering as one layer, since tool descriptions are prompts and a bad one sinks a well-built retrieval layer. The unit of work changes.

| Dimension | Prompt engineering | Context engineering |
| --- | --- | --- |
| Unit of work | One instruction string | Every token in the window at inference time |
| When it happens | Design time, mostly by hand | Runtime, on every turn, by code |
| Scope | System prompt and user message | Instructions, retrieval, memory, tool defs, tool outputs, history |
| Typical failure mode | The model misreads the task | The model has too much, too little, or stale information |
| Typical artifact | A prompt template | A retrieval pipeline, a re-ranker, an eviction policy |
| Who owns it | Whoever writes the prompt | The platform team owning the agent |

A prompt you edit in a text file is prompt engineering; a decision made fresh on turn 47, from information you don't have at design time, is context engineering, and it needs code.

## Why context engineering matters: context rot and the attention budget

This is a budget problem, not a storage problem, and the reason sits in the transformer. Dense self-attention compares tokens pairwise, with n tokens producing on the order of n² relationships. That computational cost does not by itself explain recall failures; evaluations also measure how reliably models use longer inputs. [Chroma's 2025 evaluation of 18 models](https://www.trychroma.com/research/context-rot), the report that named context rot, found that models "do not use their context uniformly; instead, their performance grows increasingly unreliable as input length grows." That is a fact about how models behave, not a limit a vendor can raise.

### Why bigger context windows don't solve it

A bigger window changes the constraint but doesn't remove it.

- **Recall degrades with length, not with the limit.** The [*Lost in the Middle* research by Liu et al.](https://arxiv.org/abs/2307.03172), published in 2023 and measured on multi-document question answering and key-value retrieval, found performance "is often highest when relevant information occurs at the beginning or end of the input context, and significantly degrades when models must access relevant information in the middle of long contexts, even for explicitly long-context models." A larger window gives you more middle.
- **Cost and latency scale with what you send, not with what you could send.**
- **The usual evaluation misses the hard part.** Needle-in-a-haystack benchmarks are lexical retrieval tasks, as the context rot researchers note: matching a distinctive string isn't the semantically flexible work agents do.

## The four pillars of context engineering

Authors carve this up differently, but a four-pillar model maps cleanly onto the code you write.

![Diagram of the four context engineering pillars (instructions, retrieval, memory, and tools) passing through selection and re-ranking into a fixed-budget context window that feeds one inference call](https://sourcegraph.com/_docssvc-assets/blog/20260915_context-engineering_four-pillars.png)

### 1\. Instructions and the system prompt

What the model knows about its role, constraints, and output format before it sees anything else. The failure mode here is contradiction, not length: instructions that fight the model's default tool-use behavior produce confused decisions every turn, and they're expensive to debug because the symptom surfaces three tool calls later.

### 2\. Retrieval

Retrieval is how external data gets into the window: vector search, keyword search, structured queries, file reads, and the just-in-time pattern of holding lightweight identifiers like file paths or saved queries, then loading content only when a tool call asks for it.

Context retrieval sets the quality ceiling. Our work on [how a code completion is actually assembled](https://sourcegraph.com/blog/the-lifecycle-of-a-code-ai-completion) found what teams keep rediscovering the hard way: adding irrelevant context makes response quality worse, not neutral.

### 3\. Memory

Short-term memory is the run's working memory: the conversation so far, including every tool call and result. Long-term memory survives the session and holds project conventions and decisions already made. Most production systems run both, plus compaction once the window fills.

Invalidation is the part teams underbuild. A long term memory recording that the auth service uses JWT sessions, which never learns the team migrated six weeks ago, is worse than no memory: the agent holds a confident, wrong prior it will defend.

### 4\. Tools

Available tools are the executable surface the agent can reach, and they cost tokens three ways: definitions occupy the window whenever they load upfront, every call returns output into the window, and overlapping tools make the model spend reasoning on choosing between near-duplicates. Deferred schema loading cuts the first cost and does nothing about the other two.

The [Model Context Protocol](https://modelcontextprotocol.io/specification/latest) is where this pillar is standardized. MCP uses JSON-RPC 2.0 messages between hosts, clients, and servers, and servers expose three things: resources (data for the user or the model), prompts (templated workflows), and tools (functions the model can execute). Its design borrows from the Language Server Protocol. One caution: the spec treats tool descriptions from a server you don't trust as untrusted input, because they land in your model's context.

## Context engineering for long-horizon agent tasks

Everything above assumes the task fits in one context window. Agentic context engineering is what you do when it doesn't: a six-hour migration, an incident investigation across a dozen services, a refactor with 400 call sites. Three techniques have settled into standard practice, and they get confused constantly because each reduces token pressure in a different way.

![Three long-horizon techniques: compaction, structured note-taking, and sub-agent architectures](https://sourcegraph.com/_docssvc-assets/blog/20260915_context-engineering_long-horizon.png)

### Compaction

Compaction takes a conversation approaching the window limit, summarizes it, and reinitializes a new window with the summary. It reduces context size but can lose detail: omitted information is unavailable unless retained in logs, files, or another retrievable store. The prompt that survives production names what must be preserved instead of asking for a summary:

```
Summarize this session to seed a fresh context window. Preserve:
1. The task statement.
2. File paths already inspected, and what each contained.
3. Decisions taken, and the reason for each.
4. Approaches already tried that failed, and why.
Everything else may be dropped.
```

Leave that last item out and the fresh window will cheerfully retry them.

### Structured note-taking

Structured note-taking, sometimes called agentic memory, has the agent write what it learns to durable storage outside the window and pull it back when relevant. Recorded information persists, but the agent still decides what to write and when to re-read; omitted details are not automatically retained.

### Sub-agent architectures

Sub-agent architectures give focused work its own clean window: a coordinator holds the plan while sub-agents do the deep technical work and return distilled results. Most headroom, most coordination, and it's where [agentic coding workflows](https://sourcegraph.com/blog/agentic-coding) get hard to reason about, because a sub-agent that retrieved badly still returns a confident summary.

### Intent engineering: when context isn't the problem

Intent engineering is a newer label, and it isn't standardized: no specification, no agreed definition, and most of what's written about it is definitional argument. The useful core is a distinction. Context engineering decides what the agent should know; intent engineering decides what it should be trying to do, including what "done" means and what it may trade away.

That earns its keep when retrieval is already good and the agent still fails, which is what we hit building our own benchmark. The preamble telling the agent about its tools took five revisions: the first two were too subtle, and the agent ignored the tools; the third hit 90% adoption with all-caps reinforcement but left the agent retrying failed queries, and the fourth reverted to soft guidance and fell to 40%. The retrieval layer never changed, so the statement of intent drove the outcome. If your agent has good tools and still flails, check what you told it to want before you rebuild the pipeline.

## Context engineering at enterprise codebase scale

Every general guide explains context engineering against a corpus small enough to summarize. Enterprise code isn't that. As [one technology leader at a top-10 US bank put it to us](https://sourcegraph.com/blog/owning-a-codebase): "Sure, Claude Code can make this change. But I have 90 thousand repositories to make it in." None of that is a model problem. The edit is easy; finding all 90,000 places it has to land is the work, and no context window holds them.

### Why naive RAG breaks on large codebases

Embedding-based retrieval is built on similarity, and code punishes similarity.

- **Chunk boundaries cut relationships.** A function and the three places calling it are semantically related and textually distant. Chunking splits them, and the definition's embedding has no idea the call sites exist.
- **Common names collapse into noise.** Every service has a handler.go, every module an **\_\_init\_\_.py**, and similarity ranking can confuse a definition with its test mock and return both without enough context to distinguish them.
- **Under a tight token budget, retrieval needs both coverage and precise selection.** Returning 50 plausible files is a failure when the budget survives five. It's why [AI code generation](https://sourcegraph.com/blog/ai-code-generation) quality tracks retrieval quality: the model is only as correct as the code it saw.

### Deterministic and semantic: the hybrid retrieval pattern

A compiler-backed index can resolve definitions and references in supported, indexed code; dynamic dispatch and incomplete indexing can still limit coverage. The hybrid pattern is deterministic lookups wherever structure exists, semantic search only where it doesn't. We've built that kind of index for 200+ enterprise engineering teams, which is a reason to take the mechanism seriously, not our numbers on faith. Structure has to be indexed to be queryable, which is what [SCIP](https://sourcegraph.com/blog/announcing-scip) does: an open Protobuf-based code intelligence format we built as an alternative to LSIF. Index-backed navigation is compiler-accurate and works across repositories; search-based navigation returns false positives and negatives. Under a token budget, that turns "here are 50 files mentioning this symbol" into "here is the definition and the twelve call sites."

Be precise about which guarantee you're buying. Code Search runs keyword and regex queries across indexed repositories, and [our query syntax docs](https://sourcegraph.com/docs/code-search/queries) explain that it "stops searching early and returns if it finds a full page of results," which suits interactive use; count:all requests all matches within the selected repositories and revisions, subject to search limits and timeouts. [Deep Search](https://sourcegraph.com/deep-search) is non-deterministic by design, as its product page explains: "Deep Search is agentic. It runs a fresh investigation each time, so asking the same question twice can produce different responses." Treating the two as interchangeable gives you a pipeline that can't reproduce its own results.

One question belongs in the same review: what the vendor retains. Our [AI Terms of Use](https://sourcegraph.com/terms/ai-terms) commit Partner LLMs to zero retention beyond the time it takes to generate the output, with a narrow abuse-detection exception, while Sourcegraph itself may persist inputs and outputs to run the product. Review retention terms for every vendor in the pipeline.

### What the benchmarks show

[CodeScaleBench](https://sourcegraph.com/blog/codescalebench-testing-coding-agents-on-large-codebases-and-multi-repo-software-engineering-tasks) is our attempt to measure this properly: 370 software engineering tasks across 40+ of the largest open source repositories in 9 languages, run as a paired comparison: the same agent attempts the same task twice, once with full local source and standard tools, once with the Sourcegraph MCP server and no local source. File recall rose from 0.127 to 0.277 across the combined dataset, and Precision@5 rose from 0.140 to 0.478; on the cross-repository suite, the baseline was effectively blind, at P@5 = 0.007 vs. 0.471. Across matched tasks, cost fell from about $0.73 to $0.51, roughly 30%, and the agent's problem-solving phase ran 38% shorter. The Kubernetes task from the opening hit its nearly two-hour timeout on the baseline; with MCP, it finished in 89 seconds at 0.90 out of 1.0.

The same data marks where the effect starts. Agents with only local tools began to struggle past roughly 400,000 lines: below that, adding code intelligence tools hurt slightly, a reward delta of −0.080, because grep was working fine; between 400,000 and 2 million lines, the same tools produced a +0.259 delta ([our research on why coding agents fail in large codebases](https://sourcegraph.com/blog/why-coding-agents-fail-large-codebases)). Read that as a benchmark result, not an architecture threshold. Our own [evaluation guidance](https://sourcegraph.com/blog/how-to-evaluate-sourcegraph-on-your-own-codebase) is that no public benchmark can answer that for your codebase, and distribution matters more than size: a 40-million-line monorepo behaves like a small repository when the answer sits in one directory, and a two-million-line estate is harder when it's scattered across four services.

Two caveats belong in the same breath, because the same write-up states both: these are directional results, not a final verdict, and better retrieval metrics don't always produce a large reward jump, since harness behavior, codebase shape, and task type still matter. The Sourcegraph MCP server provides retrieval for compatible coding agents. Stripe wires it in that way, with Alistair Gray quoted on [our MCP server page](https://sourcegraph.com/mcp) saying their agents are "connected to MCP…this is how they gather context like internal documentation, ticket details, build statuses, code intelligence via Sourcegraph search."

## Common failure modes (and how to avoid them)

There is no standard taxonomy of context failures, but five patterns recur often enough to name, and most production incidents are one of them wearing a local disguise.

**Context poisoning, distraction, confusion, and clash.** Poisoning is a false fact entering the window and then being cited by everything downstream. Distraction is irrelevant material crowding out relevant context, confusion is conflicting signals pulling the model two ways, and clash is two sources contradicting each other with no tiebreaker. All four come from dumping instead of curating; the fix is a re-ranker with a hard cap.

**Stale or irrelevant retrieval.** The index says one thing, the repository says another, and nothing raises a flag. It's what makes [AI code review](https://sourcegraph.com/blog/automated-code-review-tools) untrustworthy: a reviewer on a stale index flags correct code and passes broken code in the same confident tone. Freshness has to be a tracked property, not an assumption.

**Lost in the middle.** Covered above, and the consequence is that assembly order is a design decision: put the highest-signal material at the top or bottom of the window, not buried in retrieved chunks.

**Tool-set bloat.** Too many overlapping tools create ambiguous decision points. [Our own data](https://sourcegraph.com/blog/why-coding-agents-fail-large-codebases) adds a wrinkle: giving agents more tools sometimes made things worse, apparently because they weren't told enough about when to use which. If a human engineer can't say which tool applies, the agent won't do better.

**Context retrieval the agent won't use.** This one rarely makes the lists and shows up constantly. In [our benchmark runs](https://sourcegraph.com/blog/codescalebench-testing-coding-agents-on-large-codebases-and-multi-repo-software-engineering-tasks), agents defaulted to exact keyword search even when told outright about the semantic and agentic tools: 4,813 keyword calls against 587 natural-language calls, with Deep Search invoked in 6 tasks across 602 MCP runs. A retrieval layer the agent ignores is an expensive way to fail.

## Context engineering tools and frameworks

The toolchain sorts into six layers and most stacks use four. Naming layers beats naming products: products within a layer are largely substitutable, and the decision that matters is which layers you need.

| Layer | What it handles | Context-engineering role | Best for |
| --- | --- | --- | --- |
| Orchestration frameworks | Agent loop, state, checkpointing | Decides when context is assembled and what persists between turns | Teams that want the loop solved, not owned |
| Vector databases | Embedding storage, similarity search, filtering | Supplies semantic candidates for the retrieval pillar | Unstructured corpora: docs, tickets, transcripts |
| Re-rankers | Scoring candidates, top-k selection | Enforces the budget by choosing, not appending | Any pipeline retrieving more than it can send |
| Memory layers | Session state, summarization, persistence | Implements the memory pillar and its invalidation | Agents spanning sessions or running for hours |
| MCP servers | Exposing tools, resources, and prompts over a protocol | Standardizes the tools pillar across agents | Teams running more than one agent or client |
| Code intelligence platforms | Repository-wide index, symbol graph, cross-repo navigation | Supplies deterministic retrieval where structure exists | Work dispersed across services and repositories |

### Orchestration frameworks

[LangGraph's own documentation](https://docs.langchain.com/oss/python/langgraph/overview) calls it "a low-level orchestration framework and runtime for building, managing, and deploying long-running, stateful agents." Its context-engineering relevance is that it makes persistence and state explicit: agents resume from where they left off after a failure, state can be inspected and modified mid-run, and short term working memory stays distinct from long term memory across sessions. LangSmith, documented alongside it, is the tracing and evaluation layer, and observability is why the pair matters here: you can't debug a context problem you can't replay. Be clear on what this layer won't do, though. It tells you what entered the window, not whether that was the right material. LlamaIndex and DSPy sit alongside with different emphases, and plenty of production agents skip the layer entirely.

### Vector databases and retrieval layers

Options here are numerous and broadly similar, so the differentiation is operational: hybrid search support, filter performance at scale, and how cleanly a re-ranker plugs in. For most teams, the bottleneck isn't the database; it's the chunking and embedding strategy feeding it. Our guide to [the broader landscape of AI developer tools](https://sourcegraph.com/blog/ai-developer-tools) covers where this layer sits.

### MCP servers

MCP is the default answer for wiring a retrieval source to an agent, and the implementation details are where the context engineering happens. A tool definition includes a name, description, and input schema. This simplified example illustrates the shape; retrieve the server's actual schema with tools/list and put repository filters inside the query:

```json
{
  "name": "keyword_search",
  "description": "Perform exact keyword code searches.",
  "inputSchema": {
    "type": "object",
    "properties": { "query": { "type": "string" } },
    "required": ["query"]
  }
}
```

Our [MCP server's documented tool list](https://sourcegraph.com/docs/api/mcp) is one worked example, with tools including keyword\_search for exact matches, nls\_search for semantic matching, go\_to\_definition and find\_references for navigation, and code\_finder, an agentic tool that runs its own search loop. They're split across three endpoints so you can expose a core set rather than the full suite, which matters because every tool you expose is another decision the model has to make.

Two limits belong beside that list: the server is supported on Enterprise plans only, so there's no free tier to test the idea on, and MCP access is scoped to the repositories the requesting user can already read, so it can't widen an agent's reach past its operator. The design principle outlives our implementation: bound the output. The tools implement result limits specifically to prevent context window overflow, with pagination cursors where supported; otherwise, refine the query or filters.

### Code intelligence platforms

This is where Sourcegraph sits: a repository-wide index and symbol graph that agents query through MCP. It's our product, so weigh that accordingly; the argument for deterministic retrieval holds regardless of vendor. If you're picking the agent rather than the layer underneath, our comparison of [choosing an AI coding assistant](https://sourcegraph.com/blog/best-ai-coding-assistant) is the better starting point.

## Conclusion: build the pipeline, then pick the model

The decision this leaves you with isn't which framework to adopt. It's whether your agent's failures are model failures or retrieval failures, and you can answer that with data you can collect this week: log what entered the window on failed runs, then check whether the answer was in there. In our benchmark it usually wasn't.

What the pillars framing hides is that context engineering is a discipline of subtraction. Nearly every technique here, from compaction to re-ranking to capped tool results, removes tokens rather than adding them. Teams that keep asking what else they can fit in ship agents that get slower and less accurate. Measure native tools against retrieval tools on your own tasks; better retrieval will not fix an unclear goal.

If your agents are failing on codebase context rather than on reasoning, see how the [Sourcegraph MCP server](https://sourcegraph.com/mcp) gives them deterministic, cross-repository retrieval, or [book a demo](https://sourcegraph.com/contact/request-info) to see it running against your own code.

## FAQ

### What is context engineering for AI agents?

Designing what an agent sees on every inference call, across a whole run rather than one prompt: system prompts, retrieved files and search results, conversation history, tool definitions and tool outputs, plus the policies deciding what gets compressed or evicted as the window fills.

### What are the five layers of context engineering?

Counts differ by source, so you'll see four, five, six, or seven. The division that maps most cleanly onto implementation work is four pillars: instructions, retrieval, memory, and tools. Sources listing five usually split memory into short-term and long-term.

### How can I learn context engineering?

Instrument an agent you already run and read the traces. Log the full context sent on every inference call, then check the failed runs to see whether what the agent needed was in the window at all.

### What is the difference between context engineering and prompt engineering?

Prompt engineering optimizes one instruction string at design time. Context engineering optimizes the full token payload at runtime, every turn, including retrieved data, memory and tool outputs. The first sits inside the second: tool descriptions and compaction prompts are still prompts.

### Can larger context windows replace context engineering?

No. Larger windows relieve pressure without removing the constraint: measured recall still degrades as input length grows, and cost still scales with what you send. A bigger window changes the failure mode from truncation to dilution.

### What is intent engineering?

An emerging, not-yet-standardized term for specifying what an agent should be trying to achieve, as distinct from what it should know. Definitions vary, but the practical version is worth doing: when retrieval is good, and the agent still fails, check the goal statement and the model's reasoning.

### Do I need context engineering if I use a coding agent?

You're doing it whether you call it that or not: your agent is already deciding what to read and what to keep. It becomes deliberate work once the codebase outgrows what local search covers.