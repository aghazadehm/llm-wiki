---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Policy
---

# Strategy

A behavioral, object-scoped pattern that defines a family of algorithms, encapsulates each one behind a common interface, and makes them interchangeable independently of the clients that use them (Gamma et al., p. 349).

## Problem it addresses

When a class supports multiple ways to perform the same task—such as pricing discounts, sorting orders, or compressing payloads—implementing all variants inside one `switch` or `if/else` block couples unrelated rules together. Every new variant requires editing the host class, increasing regression risk and making individual algorithms hard to test in isolation.

## Mechanism

```mermaid
classDiagram
    class Context {
        -strategy: Strategy
        +Execute()
    }
    class Strategy {
        <<interface>>
        +Algorithm()
    }
    class ConcreteStrategyA {
        +Algorithm()
    }
    class ConcreteStrategyB {
        +Algorithm()
    }
    Context o--> Strategy : delegates to
    Strategy <|.. ConcreteStrategyA
    Strategy <|.. ConcreteStrategyB
```

Extract each algorithm into its own class implementing a shared `IStrategy` interface. The `Context` holds a reference to `IStrategy` (supplied through [[Dependency Injection]] or a setter) and delegates the computation to it.

- **What varies:** the algorithm selected for a task.
- **Concrete scenario:** an invoice calculator accepts an `ITaxPolicy` (`UsSalesTax`, `EuVatPolicy`, `TaxExemptPolicy`). Switching tax rules for a region swaps the policy object without modifying `InvoiceCalculator`.

```csharp
public interface IDiscountPolicy
{
    decimal Apply(decimal subtotal);
}

public sealed class CartPricer
{
    private readonly IDiscountPolicy _policy;
    public CartPricer(IDiscountPolicy policy) => _policy = policy;

    public decimal Total(decimal subtotal) => _policy.Apply(subtotal);
}
```

## Trade-offs and when not to apply

- **Benefits:** Eliminates sprawling conditionals, isolates each rule for focused unit testing, and allows swapping behavior at runtime.
- **Costs:** Clients must understand the differences between strategies to choose the right one, and tiny one-line algorithms can proliferate into unnecessary classes.
- **Language note:** In languages with first-class functions (JavaScript, Python, Go, modern C#), passing a lambda or delegate frequently replaces single-method strategy classes cleanly.
- **When not to apply:** If there are only two trivial, stable branches unlikely to grow, an inline conditional is clearer than creating an interface and multiple files.

## Related Concepts

- [[Strategy vs State]] — explains how Strategy differs from State despite nearly identical diagrams.
- [[Template Method]] — (*similar to*) varies algorithm steps via inheritance rather than swapping the entire algorithm via composition.
- [[Composition Over Inheritance]] — the underlying principle enabling runtime algorithm replacement.
- [[State]] — (*similar structure*) swaps behavior driven by internal lifecycle transitions.
- [[Dependency Injection]] — commonly delivers the active strategy to its context.

## My Understanding

Strategy is often the highest-value pattern to reach for when refactoring a growing `switch` statement. Starting with a single function parameter (or delegate) and promoting it to a full interface only when algorithms carry dependencies or multiple operations avoids over-engineering while keeping the exact same decoupling.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Strategy, p. 349. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
