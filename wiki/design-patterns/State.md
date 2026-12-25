---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Objects for States
---

# State

A behavioral, object-scoped pattern that allows an object to alter its behavior when its internal state changes, making the object appear as if it changed its class (Gamma et al., p. 338).

## Problem it addresses

Workflow entities such as orders, documents, network connections, or media players behave differently depending on their lifecycle stage (`Draft`, `PendingReview`, `Published`, `Archived`). Repeating `if (status == ...)` checks across every method scatters transition rules and makes it easy to allow illegal transitions or forget a branch when adding a new state.

## Mechanism

```mermaid
classDiagram
    class Context {
        -state: State
        +Request()
        +SetState(s: State)
    }
    class State {
        <<interface>>
        +Handle(ctx: Context)
    }
    class ConcreteStateA {
        +Handle(ctx: Context)
    }
    class ConcreteStateB {
        +Handle(ctx: Context)
    }
    Context o--> State : delegates to
    State <|.. ConcreteStateA
    State <|.. ConcreteStateB
    ConcreteStateA ..> ConcreteStateB : transitions to
```

Each lifecycle state becomes a separate class implementing a common `IState` interface. The host object (*context*) keeps a reference to its current state object and delegates state-dependent requests to it. Transitions occur by replacing the context's current state reference—either inside the concrete state objects themselves or inside the context using transition rules.

- **What varies:** the internal states of an object and the behavior valid in each state.
- **Concrete scenario:** an `Order` delegates `Cancel()`, `Ship()`, and `Refund()` to its current `IOrderState`. `PaidState.Ship()` transitions to `ShippedState`; `ShippedState.Cancel()` rejects cancellation with a clear domain error instead of scattering guard clauses everywhere.

## Trade-offs and when not to apply

- **Benefits:** Groups all behavior for one state in one cohesive class, eliminates duplicated conditional checks, and makes illegal transitions explicit.
- **Costs:** Increases class count; if concrete states directly instantiate and transition to each other, states become coupled to their neighbors, making the overall transition graph harder to see in one place.
- **When not to apply:** If an entity has only two or three states with minimal behavior differences, an enum plus a concise `switch` expression (with exhaustiveness checking) is easier to read and maintain than a hierarchy of state classes.

## Related Concepts

- [[Strategy vs State]] — contrasts State's internal lifecycle transitions with Strategy's externally selected algorithms.
- [[Strategy]] — (*similar structure*) shares the delegation shape, though Zimmer treats State as using Objectifier internally.
- [[Observer]] — (*combined with*) external components often subscribe to state transitions.
- [[Composition Over Inheritance]] — replacing conditional state flags with composed state objects.

## My Understanding

The State pattern works best when **every method** on the entity behaves differently per state. When only a single property differs or transitions are rare, keeping a centralized transition table or exhaustive `switch` expression makes the entire lifecycle readable at a glance without hunting across five files.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), State, p. 338. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
