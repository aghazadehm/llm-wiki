---
type: source
status: draft
title: "Relationships between Design Patterns"
last_updated: 2026-12-26
tags:
  - design
  - architecture
---

# Relationships between Design Patterns

A ten-page paper by Walter Zimmer (Forschungszentrum Informatik, Karlsruhe) that analyzes the mutual references in the Gang of Four catalog, classifies them into three distinct relationship types, and arranges the patterns into abstraction layers.

## Key contributions

- **Three relationship categories (Section 3.2, p. 3):**
  1. *X uses Y in its solution* — a subproblem inside X is solved by Y (for example, Abstract Factory using Factory Method).
  2. *X is similar to Y* — both patterns address a similar kind of problem, even when their mechanisms differ (for example, Prototype and Abstract Factory as object-creational patterns).
  3. *X can be combined with Y* — the two patterns work together frequently without one being part of the other's internal solution (for example, Iterator traversing a Composite tree).
- **Direction and strength (Section 3.1, p. 3):** Zimmer notes that the original GoF cross-references leave direction and coupling strength implicit; classifying the relationship clarifies both.
- **Objectifier pattern (Section 4.1, p. 4; Appendix A, pp. 9-10):** Extracts the recurring idea of turning variable behavior into a separate class (shared by Strategy, Builder, Visitor, Iterator, and Command).
- **Layered arrangement (Section 5, pp. 6-7):** Organizes patterns from a basic layer (Table 1, p. 6: Adapter, Composite, Decorator, Glue/Facade, Mediator, Memento, Objectifier, Proxy, Solitaire/Singleton, Template Method) up to patterns for typical software problems (such as Builder, Prototype, and Abstract Factory) and domain-specific patterns. Note that the paper uses the earlier GoF draft names *Solitaire* for Singleton and *Glue* for Facade.

## Articles drawn from this source

- [[Design Pattern Relationships]] — summarizes the three relationship categories and layered view.
- [[Design Pattern]] — links the pattern catalog to Zimmer's layered organization.

## Related Concepts

- [[Design Pattern Relationships]] — the wiki concept article synthesized from this paper.
- [[Design Patterns Elements of Reusable Object-Oriented Software]] — the catalog whose cross-references Zimmer reorganizes.

## My Understanding

Zimmer's three-way split is practical because developers often confuse "these patterns solve similar problems" with "one pattern calls another." Knowing whether two patterns are alternatives, building blocks, or frequent partners directly informs design reviews and refactoring choices.

## Sources

- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007). `raw/articles/Relationships between Design Patterns.pdf`
