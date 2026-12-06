---
type: concept
status: draft
tags:
  - llm
  - rag
  - agents
  - architecture
aliases:
  - Context Engineering Taxonomy
  - Survey Taxonomy of Context Engineering
---

# Context Engineering Taxonomy

**The Context Engineering taxonomy** is Mei et al.'s two-axis map of the field, synthesizing over 1400 papers. One axis is the pipeline of **Foundational Components** — Context Retrieval and Generation, Context Processing, and Context Management. The other axis is the **System Implementations** that integrate those components into working systems — Retrieval-Augmented Generation, Memory Systems, Tool-Integrated Reasoning, and Multi-Agent Systems. It is the organizing structure the survey contributes, and it sits on top of the formal definition in [[Context Engineering Formal Definition]].

## Axis One: Foundational Components

The foundational components are the stages any context pipeline passes through, and they map onto the assembly function `A` of the formal definition.

| Component | Concern | Representative techniques |
|-----------|---------|---------------------------|
| **Context Retrieval and Generation** | Sourcing and constructing context | Prompt engineering (zero/few-shot, chain-of-thought, tree/graph-of-thoughts), external knowledge retrieval, dynamic context assembly |
| **Context Processing** | Transforming acquired information | Long-sequence processing (FlashAttention, StreamingLLM, YaRN), self-refinement (Self-Refine, Reflexion), multimodal context, relational/structured context (knowledge-graph integration) |
| **Context Management** | Organizing and using context under constraint | Fundamental constraints, memory hierarchies and storage, context compression (KV-cache management, activation refilling) |

## Axis Two: System Implementations

The implementations compose the foundational components into architectures that connect the model to external reality.

| Implementation | What it integrates | Representative techniques |
|----------------|--------------------|---------------------------|
| **Retrieval-Augmented Generation** | Retrieval + generation | Modular RAG, agentic RAG (Self-RAG, Adaptive-RAG), graph-enhanced RAG (GraphRAG, LightRAG, HippoRAG) |
| **Memory Systems** | Context management + persistence | MemoryBank, MemGPT, MemOS, hierarchical short/long-term memory, memory-enhanced agents |
| **Tool-Integrated Reasoning** | Tool definitions + interaction | Toolformer, Gorilla, ToolLLM, function calling, agent-environment interaction |
| **Multi-Agent Systems** | State + orchestration | KQML/FIPA ACL, MCP/A2A/ACP/ANP protocols, AutoGen, MetaGPT, CAMEL, CrewAI, orchestration and coordination strategies |

The two axes are not independent: each implementation is a particular composition of foundational components. RAG is retrieval plus processing; a memory system is management plus persistence; a multi-agent system is state plus orchestration layered over tool use.

## The Comprehension-Generation Asymmetry

The survey's headline finding is a **fundamental asymmetry** between what context engineering achieves on input and on output. Augmented by advanced context engineering, current models are remarkably proficient at *understanding* complex, long, multi-source contexts, but they remain markedly weaker at *generating* equally sophisticated long-form output. The authors name this comprehension-generation gap one of the most critical open problems in the field, and argue that generation-side planning mechanisms are under-invested relative to input-side context work.

## Two Further Cross-Cutting Observations

Beyond the asymmetry, the survey draws two structural conclusions from the 1400-paper map:

- **Synergistic integration** — the strongest systems combine multiple techniques so the whole exceeds the parts, rather than relying on a single mechanism.
- **Modularity and compositionality** — the field is trending toward composable architectures that stay coherent while adapting to diverse applications, which is the same force that makes the two-axis taxonomy possible.

## Related Concepts

- [[Context Engineering Formal Definition]] — the optimization the components serve.
- [[Context Engineering]] — the practitioner definition.
- [[RAG]] — the most developed system implementation.
- [[MCP Protocol]] — the standard underlying tool-integrated reasoning and multi-agent protocols.
- [[Agent Harness]] — an engineering instance of a multi-agent/tool implementation.
- [[Context Rot]] — a foundational constraint under Context Management.

## My Understanding

The taxonomy's usefulness is that it refuses to treat RAG, memory, tools, and multi-agent systems as separate research silos — the survey's stated motivation is that they are usually studied in isolation. Read as a composition map, it predicts where the next gains are: not in a new component but in better assembly of existing ones. The comprehension-generation asymmetry is the sharpest claim here and the most falsifiable: if generation-side capability catches up, the gap the survey treats as defining will close. Until then it is a reasonable prior that input-side context work will keep outrunning output-side work, which is a bet an engineer can plan around rather than a fact to rely on.

## Sources

- Lingrui Mei et al., *A Survey of Context Engineering for Large Language Models*, arXiv:2507.13334v2, 2025, §1, §4 (Foundational Components), §5 (System Implementations), and §8 (Conclusion). `raw/papers/A Survey of Context Engineering for Large.pdf`