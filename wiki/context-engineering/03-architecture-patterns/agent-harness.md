---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - tooling
aliases:
  - Agent Harness
  - Harness
---

# Agent Harness

**Agent Harness** is the system infrastructure that wraps an LLM to make it useful for autonomous work. As LangChain defines it: **Agent = Model + Harness**. The model contains the intelligence; the harness makes that intelligence useful by providing durable state, execution environments, verification loops, and context management.

## Why Harnesses Exist

Models (mostly) take in data and output text. Out of the box they cannot:
- Maintain durable state across interactions
- Execute code
- Access real-time knowledge
- Set up environments and install packages
- Verify their own work

These are all **harness-level features**. The harness is the machinery that converts a desired agent behavior into an actual capability.

## Core Harness Primitives

| Primitive | Purpose | Key Capability |
|-----------|---------|----------------|
| **Filesystem** | Durable storage, context offloading, collaboration surface | Read/write workspace, persist state across sessions, multi-agent coordination |
| **Bash/Code Exec** | General-purpose problem solving | Model writes & executes code as tools on the fly |
| **Sandbox** | Safe, isolated, scalable execution | Pre-installed runtimes, network isolation, on-demand environments |
| **Verification Tools** | Self-correction loops | Lint, type-check, test, mutation testing, browser automation |
| **Context Management** | Battling context rot | Compaction, tool call offloading, progressive skill disclosure |

## Filesystem as Foundational Primitive

The filesystem is arguably the most foundational harness primitive because:
- Agents get a workspace to read data, code, documentation
- Work can be incrementally added/offloaded instead of holding everything in context
- **Natural collaboration surface** — multiple agents and humans coordinate through shared files
- Git adds versioning: track work, rollback errors, branch experiments

## Sandboxes and Verification

Sandboxes give agents safe operating environments with:
- Pre-installed language runtimes, packages, CLIs
- Browsers for web interaction and verification
- Test runners for self-verification loops

The model doesn't configure its own execution environment. Deciding where the agent runs, what tools are available, what it can access, and how it verifies its work are **harness-level design decisions**.

## Context Rot Mitigation in Harnesses

Harnesses today are largely **delivery mechanisms for good context engineering**:

| Strategy | Mechanism |
|----------|-----------|
| **Compaction** | Intelligently offload/summarize context when window fills |
| **Tool call offloading** | Keep head/tail tokens of large outputs; full output to filesystem |
| **Progressive skill disclosure** | Load skill front-matter only when needed, not at startup |

## Long-Horizon Autonomous Execution

| Challenge | Harness Solution |
|-----------|------------------|
| Early stopping | **Ralph Loop**: intercept exit, reinject prompt in clean context |
| Complex decomposition | Planning via prompt + plan file in filesystem |
| Incoherence across windows | Filesystem + git for durable state tracking |
| Correctness | Self-verification: run tests, inspect logs, fix errors |

## Model-Harness Co-Evolution

Today's agent products (Claude Code, Codex) are **post-trained with harnesses in the loop**. This creates a feedback loop:
1. Useful primitives discovered → added to harness
2. Harness used when training next model generation
3. Models become more capable within their training harness

**But**: the best harness for your task is not necessarily the one the model was post-trained with. Opus 4 in Claude Code scores far below Opus 4 in other harnesses on Terminal Bench. Harness optimization has significant leverage.

## Future of Harnesses

As models improve, some harness functions absorb into the model (planning, self-verification, long-horizon coherence). But harness engineering will remain valuable — well-configured environment, right tools, durable state, and verification loops make any model more effective.

Open problems:
- Orchestrating hundreds of agents on shared codebase
- Agents analyzing their own traces to fix harness-level failures
- Dynamic tool/context assembly JIT for a given task

## Related Concepts

- [[Context Rot]] — the problem harnesses battle via compaction/offloading
- [[JIT and Subagents]] — progressive disclosure as context management
- [[Verifiers and MCP]] — verification as harness primitive
- [[MCP Protocol]] — tool standardization for harnesses
- [[Harness Engineering]] — the discipline of designing feedforward/feedback controls

## My Understanding

The harness is not incidental infrastructure — it's the **system that makes model intelligence useful**. The distinction between "model capability" and "harness capability" is crucial: a model trained with one harness may underperform in another. Harness engineering is where the leverage is for building reliable agents today.

## Sources

- LangChain, [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness), 2026.
- Vivek Trivedy, [The Anatomy of an Agent Harness](https://blog.langchain.com/the-anatomy-of-an-agent-harness/), 2026.