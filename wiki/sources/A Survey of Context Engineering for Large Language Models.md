---
type: source
status: draft
title: "A Survey of Context Engineering for Large Language Models"
tags:
  - llm
  - rag
  - agents
  - evaluation
last_updated: 2026-12-06
---

# A Survey of Context Engineering for Large Language Models

**"A Survey of Context Engineering for Large Language Models"** (Mei et al., arXiv:2507.13334v2, July 2025) is the first comprehensive academic treatment of context engineering as a formal discipline. It synthesizes over 1400 research papers into a single taxonomy and argues that the field has outgrown prompt engineering: the context an LLM receives is not a static string but a dynamically assembled, structured payload that must be optimized under hard constraints. The survey is the source of the vault's formal definition and its two-axis taxonomy.

## What it says

The survey's central move is to re-conceptualize the context `C` from a monolithic prompt into a structured assembly of typed components — `C = A(c₁, c₂, …, cₙ)` — where the components are instructions, retrieved knowledge, tool definitions, memory, system state, and the user query, and `A` is a high-level assembly function. Context engineering is then posed as a formal optimization problem: find the set of context-generating functions `F*` that maximizes expected output reward across a task distribution, subject to the context-length limit `|C| ≤ Lmax`. The formalization is sharpened with three theoretical lenses: dynamic context orchestration (the assembly pipeline), information-theoretic optimality (retrieve the context that maximizes mutual information with the target answer), and Bayesian context inference (infer the optimal context posterior rather than constructing it deterministically).

The body organizes the field into **Foundational Components** and **System Implementations**. The foundational components are Context Retrieval and Generation (prompt engineering, external knowledge retrieval, dynamic assembly), Context Processing (long-sequence processing, self-refinement, multimodal and structured context), and Context Management (fundamental constraints, memory hierarchies, compression). The system implementations build on these: Retrieval-Augmented Generation (modular, agentic, graph-enhanced), Memory Systems, Tool-Integrated Reasoning (function calling, agent-environment interaction), and Multi-Agent Systems (communication protocols, orchestration, coordination). The survey closes with evaluation frameworks and benchmarks, and a research agenda.

Its headline finding is an **asymmetry**: current models, augmented by context engineering, are remarkably good at *understanding* complex contexts but markedly weaker at *generating* equally sophisticated long-form output. The authors call this comprehension-generation gap one of the field's defining open problems.

## Related Concepts

- [[Context Engineering Formal Definition]] — the mathematical formalization this survey introduces.
- [[Context Engineering Taxonomy]] — the survey's components-and-implementations map of the whole field.
- [[Context Engineering]] — the practitioner-oriented definition the formal one complements.
- [[RAG]] — the system implementation the survey treats in most depth.
- [[Context Rot]] — a foundational constraint the survey's "current limitations" section motivates.

## My Understanding

The survey's durable contribution for the vault is not any single technique but the reframing: context engineering is information logistics and system optimization, not prose tuning. The formal definition and the taxonomy are worth keeping as separate articles because they are the load-bearing abstractions other context-engineering articles lean on, while the 1400-paper survey itself is too broad to restate. The comprehension-generation asymmetry is the most useful forward-looking claim: it predicts that context work will keep paying off on the input side faster than on the output side, which is a testable stance rather than a settled fact.

## Sources

- Lingrui Mei et al., *A Survey of Context Engineering for Large Language Models*, arXiv:2507.13334v2, July 2025. `raw/papers/A Survey of Context Engineering for Large.pdf`