---
type: source
status: draft
title: "Design Patterns: Elements of Reusable Object-Oriented Software"
last_updated: 2026-12-26
tags:
  - design
  - architecture
aliases:
  - GoF
  - Gang of Four
---

# Design Patterns: Elements of Reusable Object-Oriented Software

The foundational 1994 catalog by Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides (known as the Gang of Four, or GoF). The PDF held in the vault is the 1997 CD edition published by Addison-Wesley, which preserves the original two-part structure: an introductory design framework (Chapters 1-2) and a 23-pattern catalog grouped into creational, structural, and behavioral chapters (Chapters 3-5).

## Structure and key ideas

- **Introduction (Ch. 1, pp. 11-45):** Defines a design pattern as a recurring solution to a problem in a context (Section 1.1, p. 12), introduces the template used to describe every pattern (Section 1.3, p. 16), and organizes the 23 patterns by purpose and scope (Section 1.5, p. 21).
- **Two core principles (Section 1.6, pp. 23-42):** "Program to an interface, not an implementation" (p. 30) and "Favor object composition over class inheritance" (p. 32). These principles motivate most of the structural and behavioral patterns in the catalog.
- **Recommended starting subset (Guide to Readers, p. 10):** The authors suggest newcomers begin with eight widely used patterns: Abstract Factory (p. 99), Adapter (p. 157), Composite (p. 183), Decorator (p. 196), Factory Method (p. 121), Observer (p. 326), Strategy (p. 349), and Template Method (p. 360).
- **Catalog chapters:**
  - Chapter 3, Creational Patterns (p. 94): Abstract Factory (p. 99), Builder (p. 110), Factory Method (p. 121), Prototype (p. 133), Singleton (p. 144), and Discussion (p. 153).
  - Chapter 4, Structural Patterns (p. 155): Adapter (p. 157), Bridge (p. 171), Composite (p. 183), Decorator (p. 196), Facade (p. 208), Flyweight (p. 218), Proxy (p. 233), and Discussion (p. 246).
  - Chapter 5, Behavioral Patterns (p. 249): Chain of Responsibility (p. 251), Command (p. 263), Interpreter (p. 274), Iterator (p. 289), Mediator (p. 305), Memento (p. 316), Observer (p. 326), State (p. 338), Strategy (p. 349), Template Method (p. 360), Visitor (p. 366), and Discussion (p. 382).

## Articles drawn from this source

- Foundational: [[Design Pattern]], [[Composition Over Inheritance]], [[Design Pattern Relationships]].
- Creational: [[Factory Method]], [[Abstract Factory]], [[Builder]], [[Singleton]].
- Structural: [[Adapter]], [[Decorator]], [[Facade]], [[Proxy]].
- Behavioral: [[Strategy]], [[Observer]], [[State]], [[Command]], [[Template Method]].
- Comparisons: [[Strategy vs State]], [[Adapter vs Facade vs Proxy vs Decorator]], [[Factory Method vs Abstract Factory]].

## Related Concepts

- [[Design Pattern]] — the general concept this book popularized in software engineering.
- [[Composition Over Inheritance]] — one of the central principles from Section 1.6 of the catalog.
- [[Relationships between Design Patterns]] — Walter Zimmer's 1994 paper classifying and layering the links between this book's patterns.

## My Understanding

The GoF book remains the canonical reference for naming and classifying object-oriented design patterns, though the examples are heavily shaped by 1990s C++ and Smalltalk idioms. Reading each pattern as a trade-off between what varies and what extra indirection it introduces makes the catalog far more durable than treating it as a checklist to apply everywhere.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997). `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
