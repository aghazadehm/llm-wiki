---
type: index
status: draft
tags:
  - process
---

# Index

The vault's single entry point. It does not restate each domain's article list — that belongs to the domain index — but it records what each domain covers, where its index lives, and a few articles that are worth starting from. A reader who knows nothing about the vault can reach any knowledge area from here in one hop.

## Domain map

| Domain        | What it covers                                                                                                                            | Index                       |
| ------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| `testing`     | How a test establishes correctness, which substitute can stand in for a real collaborator, and how that choice is made.                   | `wiki/testing/index.md`     |
| `design`      | The properties of a design that let behavior be changed from outside the code — the property tests depend on.                             | `wiki/design/index.md`      |
| `design-patterns` | Classic object-oriented design patterns (GoF and key extensions), foundational principles, pattern relationships, and comparisons.       | `wiki/design-patterns/index.md` |
| `prototyping` | How representations of a design idea are built to answer design questions before the product exists, and how they communicate across audiences. | `wiki/prototyping/index.md` |
| `legacy-code` | What makes code hard to change, how to pin down behavior nobody has written down, and the techniques that make such code testable at all. | `wiki/legacy-code/index.md` |
| `llm`         | 模型、提示、工具、检索与安全 (Persian; the domain is written in the language of the source material it synthesizes).                                    | `wiki/llm/index.md`         |
| `discovery`   | Outcome-focused discovery, visual planning (Impact/User Story Mapping), collaborative specification (BDD/SBE/Example Mapping), and underlying principles. | `wiki/discovery/index.md`  |
| `sources`     | One summary page per raw source: what it says, where, and what the articles drew from it.                                                 | `wiki/sources/index.md`     |
| `synthesis`   | Questions answered across the vault, filed back so the vault compounds from its own exploration, not only from its sources.               | `wiki/synthesis/index.md`   |
| `context-engineering` | The discipline of curating what an LLM sees on every inference call. Covers: **foundations** (context rot, lost-in-the-middle, attention budget), **pipeline steps** (static rules, task formulation, JIT retrieval, verifiers, LLM judges, maintainability sensors), **architecture patterns** (MCP protocol, maturity pyramid, agent harness, harness engineering), and **case studies** (Spotify Honk/Minions). | `wiki/context-engineering/index.md` |

The `sources` and `synthesis` domains are the two that let the wiki grow from more than its books: `sources` records what each raw document actually contributed, and `synthesis` files an answer back into the vault instead of letting it disappear into chat.

## Start here

- [[Test Doubles]] — the entry point to the testing domain and the question most of it exists to answer.
- [[Seam]] — the design property that makes a system testable in the first place.
- [[Legacy Code]] — where testing and design meet code that cannot yet be changed safely.
- [[RAG]] — the retrieval pattern the llm domain treats most, and the pattern this whole vault is an alternative to.
- [[Context Rot]] — the fundamental constraint that makes context engineering a discipline.
- [[Static Rules]] — the cacheable foundation of every production context pipeline.

## Sources

- Andrej Karpathy, [LLM Wiki: a pattern for building personal knowledge bases using LLMs](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), 2026.
