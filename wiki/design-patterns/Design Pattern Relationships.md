---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Pattern Relationships
---

# Design Pattern Relationships

Design patterns rarely exist in isolation. Rather than forming a flat checklist, the Gang of Four catalog is a graph of cross-references where patterns build on, substitute for, or collaborate with one another. Walter Zimmer's 1994 paper organizes those links into three categories and arranges the catalog into abstraction layers (Zimmer, Sections 3.2 and 5, pp. 3, 6-7).

## Problem it addresses

The original GoF catalog includes informal "Related Patterns" sections, but Zimmer points out that those notes mix very different concepts: implementation details, structural similarity, and runtime collaboration. They also leave **direction** and **strength** implicit (Zimmer, Section 3.1, p. 3). Without a clearer taxonomy, learners struggle to tell whether two linked patterns are alternatives to choose between or building blocks meant to work together.

## Three relationship categories

Zimmer (Section 3.2, p. 3) classifies every pair `(X, Y)` into one of three categories:

1. **X uses Y in its solution** — while implementing `X`, one subproblem matches the problem `Y` solves, so `Y` becomes part of `X`'s structure. Example: [[Abstract Factory]] often uses [[Factory Method]] to create its products.
2. **X is similar to Y** — both address a related kind of problem, even if their mechanisms differ. Example: [[Strategy]] and [[State]] share a similar delegation shape while addressing different intents.
3. **X can be combined with Y** — the two patterns are commonly paired in real designs, though neither is required inside the other's implementation. Example: [[Command]] paired with Memento (planned) to support multi-level undo.

## Layered view and the Objectifier pattern

Zimmer (Section 5, pp. 6-7) groups the GoF patterns into three layers so developers can read them either bottom-up or top-down:

- **Basic design patterns & techniques** (Table 1, p. 6): fundamental building blocks such as [[Adapter]], [[Decorator]], [[Facade]] (called *Glue* in Zimmer's paper), [[Proxy]], [[Singleton]] (called *Solitaire*), [[Template Method]], Composite, Mediator, Memento, and **Objectifier**.
- **Patterns for typical software problems**: higher-level reusable solutions built atop the basic layer, such as [[Abstract Factory]] and [[Builder]].
- **Domain-specific patterns**: patterns tied more tightly to particular application areas.

From the similarity cluster around [[Strategy]], [[Builder]], [[Command]], Iterator, and Visitor, Zimmer extracts **Objectifier** (Section 4.1, p. 4; Appendix A, pp. 9-10)—a general pattern that turns variable behavior into a standalone class so clients can swap it at runtime.

## Trade-offs and limits

- **Benefits:** Clarifies retrieval (pick among *similar* patterns), speeds comprehension (follow *uses* links), and highlights proven design building blocks (*combined with*).
- **Limits:** Zimmer notes that classifying a link as *uses* versus *combined with* still involves subjective judgment (Section 4.2, p. 5), and the layered model is a conceptual aid rather than a rigid rule.

## Related Concepts

- [[Design Pattern]] — the broader definition and GoF classification axes.
- [[Factory Method vs Abstract Factory]] — a concrete example of the *uses* and *similar to* relationships.
- [[Strategy vs State]] — a concrete example of *similar to* patterns with distinct intents.
- [[Adapter vs Facade vs Proxy vs Decorator]] — a family of structural wrapper patterns often confused because of similar shapes.
- [[Relationships between Design Patterns]] — the source summary for Zimmer's paper.

## My Understanding

Asking "is this a *uses*, *similar to*, or *combined with* relationship?" is a fast sanity check during code review. When two patterns are *similar to* each other, introducing both usually signals duplication or over-engineering; when they are *combined with* each other, each keeps a single clear responsibility.

## Sources

- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007), Sections 3.1-3.2, p. 3; Section 4.1-4.2, pp. 4-5; Section 5, pp. 6-7; Appendix A, pp. 9-10. `raw/articles/Relationships between Design Patterns.pdf`
- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997). `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
