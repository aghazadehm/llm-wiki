---
type: concept
status: draft
tags:
  - design
  - architecture
  - testing
aliases:
  - Solitaire
---

# Singleton

A creational, object-scoped pattern that ensures a class has only one instance and provides a global point of access to it (Gamma et al., p. 144). Walter Zimmer's 1994 paper refers to the same pattern under its earlier GoF draft name, *Solitaire* (Zimmer, Table 1, p. 6).

## Problem it addresses

Some resources are inherently shared or expensive to coordinate across multiple instances—for example, a hardware device handle, a centralized configuration snapshot, or a single in-process registry. Allowing arbitrary callers to construct duplicates risks conflicting writes or wasted resources.

## Mechanism

```mermaid
classDiagram
    class Singleton {
        -instance: Singleton
        -Singleton()
        +Instance()$ Singleton
        +Operation()
    }
    Singleton --> Singleton : holds sole instance
```

The class hides its constructor (`private`), stores the single instance in a static field, and exposes a static accessor (`Instance`) that lazily or eagerly creates and returns that instance. In multithreaded runtimes, initialization must be synchronized (for example, via `Lazy<T>` in C# or a static initializer).

- **What varies:** the sole instance of a class (and sometimes a subclass chosen at startup).
- **Concrete scenario:** a CLI utility caches immutable parsed startup flags in one shared instance accessible during the process lifetime.

## Trade-offs and testability costs

Singleton is one of the most controversial GoF patterns because its global access point hides dependencies and couples callers directly to a concrete class:

- **Hidden dependencies:** Callers reach for `Cache.Instance` inside method bodies, so their constructor signatures lie about what they depend on.
- **Testability hazard:** Shared mutable state leaks across tests, forcing fragile reset hooks and preventing parallel test execution. Because callers bypass interfaces, substituting [[Test Doubles]] requires workarounds instead of a clean [[Seam]].
- **Violates separation of concerns:** The class mixes domain logic with instance-lifetime management.
- **When not to apply:** Almost everywhere in application logic. If you genuinely want one shared instance at runtime, register a normal class with a singleton lifetime in your [[Dependency Injection]] composition root. That preserves the single-instance guarantee without turning the class into hidden global state.

## Related Concepts

- [[Dependency Injection]] — separates lifetime management (one instance per app) from class design.
- [[Test Doubles]] — explains why hidden global singletons resist substitution during unit testing.
- [[Seam]] — highlights why static `Instance` calls close off clean object seams.
- [[Abstract Factory]] — (*combined with*) stateless concrete factories are sometimes registered as single instances.

## My Understanding

Most real-world needs attributed to Singleton are actually **lifetime needs**, not **global-access needs**. Passing a single shared instance via constructor injection gives you the exact same memory profile while keeping tests fast, isolated, and parallelizable.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Singleton, p. 144. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007), Table 1, p. 6. `raw/articles/Relationships between Design Patterns.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
