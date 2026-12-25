---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Dependents
  - Publish-Subscribe
---

# Observer

A behavioral, object-scoped pattern that defines a one-to-many dependency between objects so that when one object (the *subject*) changes state, all registered dependents (*observers*) are notified and updated automatically (Gamma et al., p. 326).

## Problem it addresses

When a change in one piece of state must update several unrelated components—for example, refreshing a UI chart, sending an audit log, and updating a badge count—hard-coding direct calls inside the subject tightly couples it to every consumer. Adding or removing a consumer then forces edits to the core producer.

## Mechanism

```mermaid
classDiagram
    class Subject {
        -observers: List~Observer~
        +Attach(o: Observer)
        +Detach(o: Observer)
        +Notify()
    }
    class Observer {
        <<interface>>
        +Update()
    }
    class ConcreteObserver {
        +Update()
    }
    Subject o--> Observer : notifies
    Observer <|.. ConcreteObserver
```

The subject maintains a subscriber collection and exposes subscribe/unsubscribe operations. When its state changes, it iterates through subscribers and invokes a common notification contract. Two data-delivery models are common:

- **Push model:** the subject sends detailed change data in the notification arguments.
- **Pull model:** the subject sends a minimal signal, and observers query back for only the fields they care about.

- **What varies:** which objects depend on a subject and how many listen at runtime.
- **Concrete scenario:** an order service publishes an `OrderPlaced` event; inventory reservation, email confirmation, and analytics listeners react independently without the order service referencing them.

## Trade-offs and when not to apply

- **Benefits:** Decouples producers from consumers and supports dynamic subscription at runtime.
- **Costs:** **Lapsed listener memory leaks** if observers forget to unsubscribe; hidden, unpredictable notification order; cascading update chains that are difficult to trace during debugging; and error-handling complexity if one observer throws mid-broadcast.
- **When not to apply:** If exactly one consumer always reacts synchronously and needs a return value, a direct method call is simpler, easier to debug, and type-safe.

## Related Concepts

- [[Design Pattern Relationships]] — notes how Observer frequently partners with other patterns in event-driven architectures.
- [[Command]] — (*combined with*) observers are sometimes triggered by commands, or queue commands to handle notifications asynchronously.
- [[State]] — (*combined with*) state transitions often emit observer notifications to external views.

## My Understanding

Observer shines at module boundaries where the producer genuinely should not know who cares. Inside a single tightly cohesive module, overuse turns readable top-to-bottom control flow into "action at a distance" that is painful to debug—especially in UI frameworks with tangled event loops.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Observer, p. 326. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
