---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Glue
---

# Facade

A structural, object-scoped pattern that provides a unified, higher-level interface to a set of interfaces inside a subsystem, making the subsystem easier to use (Gamma et al., p. 208). Walter Zimmer's 1994 paper refers to it by its earlier GoF draft name, *Glue* (Zimmer, Table 1, p. 6).

## Problem it addresses

Most applications accumulate subsystems composed of several coordinating classes (parsers, validators, HTTP clients, formatters, loggers). Forcing every caller to instantiate, order, and synchronize those internals directly creates wide coupling: when one internal class changes, dozens of callers break.

## Mechanism

```mermaid
classDiagram
    class Client
    class Facade {
        +SimpleOperation()
    }
    class SubsystemA
    class SubsystemB
    class SubsystemC
    Client --> Facade : calls
    Facade --> SubsystemA : coordinates
    Facade --> SubsystemB : coordinates
    Facade --> SubsystemC : coordinates
```

A facade class exposes a small set of task-oriented methods tailored to common client workflows. Internally, it delegates to the appropriate subsystem objects in the right sequence. Crucially, Facade does not necessarily lock away the subsystem—advanced callers can still reach lower-level classes directly if they genuinely need fine-grained control.

- **What varies:** the interface exposed for an entire subsystem.
- **Concrete scenario:** `CheckoutFacade.PlaceOrder(cart)` coordinates `InventoryService`, `PaymentGateway`, `TaxCalculator`, and `ReceiptMailer`, so web controllers depend on one entry point instead of four.

## Trade-offs and when not to apply

- **Benefits:** Shrinks the coupling surface between modules, documents the intended workflow clearly, and simplifies incremental refactoring of [[Legacy Code]] by fencing off tangled subsystems.
- **Costs:** If developers keep piling unrelated methods onto a single facade, it degrades into a bloated **God Object** that knows too much about the entire system.
- **When not to apply:** If the subsystem already has one simple entry class, adding a pass-through facade only creates useless indirection.

## Related Concepts

- [[Adapter vs Facade vs Proxy vs Decorator]] — distinguishes Facade's simplified multi-class interface from single-object wrappers.
- [[Adapter]] — conforms one incompatible class to an existing expected interface, whereas Facade invents a new, simpler interface over many classes.
- [[Legacy Code]] — facades are frequently introduced as boundaries around aging subsystems before replacing internals.

## My Understanding

A good facade reflects a **business capability** (`PlaceOrder`, `PublishArticle`), not a grab-bag of forwarded CRUD methods. When a facade grows past a handful of cohesive operations, splitting it into domain-focused facades keeps it from becoming the bottleneck it was meant to hide.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Facade, p. 208. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007), Table 1, p. 6. `raw/articles/Relationships between Design Patterns.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
