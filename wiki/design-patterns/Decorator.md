---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Decorator Wrapper
---

# Decorator

A structural, object-scoped pattern that attaches additional responsibilities to an object dynamically, offering a flexible alternative to subclassing for extending functionality (Gamma et al., p. 196).

## Problem it addresses

Cross-cutting enhancements—such as caching, retries, logging, compression, or encryption—often apply in arbitrary combinations to a core component. Using inheritance forces a separate subclass for every combination (`LoggedCachedCompressedStream`), which explodes quickly and cannot be toggled at runtime.

## Mechanism

```mermaid
classDiagram
    class Component {
        <<interface>>
        +Operation()
    }
    class ConcreteComponent {
        +Operation()
    }
    class Decorator {
        <<abstract>>
        -component: Component
        +Operation()
    }
    class ConcreteDecorator {
        +Operation()
        +AddedBehavior()
    }
    Component <|.. ConcreteComponent
    Component <|.. Decorator
    Decorator o--> Component : wraps
    Decorator <|-- ConcreteDecorator
```

Both the core component and every decorator implement the same interface. A decorator wraps an inner instance of that interface, performs extra work before and/or after forwarding the call, and returns the result. Because decorators share the component's type, callers remain unaware of how many layers are stacked.

- **What varies:** responsibilities layered onto an object without subclassing.
- **Concrete scenario:** an `IOrderRepository` is wrapped in a `CachingOrderRepository`, which is in turn wrapped in a `LoggingOrderRepository`. Each class stays small and focused on one concern.

```csharp
public sealed class LoggingOrderRepository : IOrderRepository
{
    private readonly IOrderRepository _inner;
    private readonly ILogger _logger;

    public LoggingOrderRepository(IOrderRepository inner, ILogger logger)
    {
        _inner = inner;
        _logger = logger;
    }

    public Order? Find(Guid id)
    {
        _logger.Info($"Loading order {id}");
        return _inner.Find(id);
    }
}
```

## Trade-offs and when not to apply

- **Benefits:** Composes behaviors additively at runtime, keeps each enhancement cohesive (Single Responsibility), and leaves the core class untouched.
- **Costs:** Deeply nested stacks complicate debugging and stack traces; **ordering matters** (caching outside logging logs only cache misses, while logging outside caching logs every call). Also breaks code that checks concrete runtime types or object identity.
- **When not to apply:** If an enhancement always applies together with the core logic, keep it inside the class. If you need to swap the entire algorithm rather than layer around it, use [[Strategy]].

## Related Concepts

- [[Adapter vs Facade vs Proxy vs Decorator]] — contrasts Decorator with structurally similar wrappers.
- [[Proxy]] — (*similar to*) shares the same interface-preserving wrapper shape, but controls access rather than composing behavioral layers.
- [[Strategy]] — (*similar to*) changes the core algorithm inside an object ("changing the guts"), whereas Decorator wraps the outside ("changing the skin").
- [[Composition Over Inheritance]] — the exact principle Decorator applies to avoid subclass explosion.
- [[Wrap Method]] — a smaller-scale legacy-code refactoring that echoes Decorator at method level.

## My Understanding

Decorator pairs naturally with [[Dependency Injection]]: wiring `Logging -> Metrics -> Caching -> SqlRepository` in the composition root keeps infrastructure concerns completely out of domain code while making each layer independently unit-testable.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Decorator, p. 196. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
