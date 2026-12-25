---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Design Patterns
  - GoF Patterns
---

# Design Pattern

A design pattern names, abstracts, and identifies the key aspects of a recurring object-oriented design structure so it can be reused to solve a general design problem in a particular context (Gamma et al., Section 1.1, p. 12). Patterns are not ready-made libraries or copy-paste code; they are shared design templates describing interacting classes and objects, their responsibilities, and the trade-offs of adopting them.

## Problem it addresses

Experienced designers rarely solve every problem from scratch. Without a shared vocabulary, teams re-derive the same collaborations repeatedly and spend meetings explaining low-level class wiring. A named pattern condenses a proven design structure into a single term that communicates intent, variation points, and consequences.

## Classification by purpose and scope

The Gang of Four (GoF) catalog organizes its 23 patterns along two axes (Gamma et al., Section 1.5, p. 21):

| Axis | Categories | Focus |
| --- | --- | --- |
| **Purpose** | Creational | How objects are instantiated and assembled |
| | Structural | How classes and objects compose into larger structures |
| | Behavioral | How responsibilities and communication flow between objects |
| **Scope** | Class | Static relationships set through inheritance at compile time |
| | Object | Dynamic relationships set through composition at runtime |

The vault's [[Master Design Patterns Intent Table]] adds a practical fourth column, **What Varies?**, alongside three non-GoF extensions from *Design Patterns Explained Simply* (Object Pool, Private Class Data, and Null Object).

## Two core principles behind the catalog

Most patterns in the catalog build on two design rules stated in Gamma et al. (Section 1.6):

1. **Program to an interface, not an implementation** (p. 30) — clients depend on abstract types rather than concrete classes, which lets implementations swap without rewriting callers.
2. **[[Composition Over Inheritance]]** (p. 32) — assemble new behavior by delegating to composed objects rather than deepening class inheritance hierarchies.

## Essential elements

Gamma et al. (Section 1.1, pp. 12-13) identify four essential elements in every pattern: the **pattern name**, the **problem** (when to apply it), the **solution** (the abstract arrangement of elements), and the **consequences** (the benefits and costs). In practice, the consequences section is what separates informed engineering from pattern-driven bloat.

## Trade-offs and when not to apply patterns

- **Benefits:** Shared vocabulary, explicit separation of what varies from what stays fixed, and cleaner extension points.
- **Costs:** Extra classes, deeper indirection, harder-to-trace control flow, and upfront abstraction effort.
- **When not to apply:** Avoid introducing a pattern for a hypothetical future requirement when nothing currently varies along that axis. A straightforward conditional or direct method call is often easier to read and refactor later than premature indirection.
- **Language note:** Classic GoF patterns target class-based, statically typed object-oriented languages (C++, Java, C#). Languages with first-class functions, closures, or structural typing absorb some patterns—such as [[Strategy]] or [[Command]]—directly as language features.

## Related Concepts

- [[Composition Over Inheritance]] — the foundational OO principle motivating most object-scoped patterns.
- [[Design Pattern Relationships]] — how patterns use, resemble, or combine with one another across abstraction layers.
- [[Seam]] — the structural property in `wiki/design/` that makes swapping a pattern's collaborator possible.
- [[Dependency Injection]] — the common mechanism for supplying concrete collaborators to a pattern at runtime.

## My Understanding

Design patterns work best as a **refactoring target and shared vocabulary**, not as a design-time checklist. Starting with the simplest code that works and introducing a named pattern only when a concrete axis of variation creates friction avoids the most common failure mode: accidental complexity disguised as "good architecture."

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Section 1.1, pp. 12-13; Section 1.5, p. 21; Section 1.6, pp. 30, 32. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
