---
type: concept
status: draft
tags:
  - design
  - architecture
---

# Builder

A creational, object-scoped pattern that separates the construction of a complex object from its final representation, allowing the same step-by-step construction process to produce different representations (Gamma et al., p. 110).

## Problem it addresses

Objects with many optional parts, ordering rules, or validation steps produce unreadable "telescoping constructors" (`new Query(a, b, null, true, false, 10, null)`) or half-initialized objects built through mutable setters. When the same assembly sequence must also emit multiple output formats (such as HTML, PDF, or plain text), coupling construction logic to one concrete class prevents reuse.

## Mechanism

```mermaid
classDiagram
    class Director {
        -builder: Builder
        +Construct()
    }
    class Builder {
        <<interface>>
        +BuildPartA()
        +BuildPartB()
    }
    class ConcreteBuilder {
        +BuildPartA()
        +BuildPartB()
        +GetResult() Product
    }
    class Product
    Director --> Builder : directs
    Builder <|.. ConcreteBuilder
    ConcreteBuilder ..> Product : builds
```

In the GoF formulation, a `Builder` interface defines discrete construction steps (`AddHeader`, `AddRow`, `AddFooter`), concrete builders assemble a specific product representation, and an optional `Director` runs those steps in a prescribed sequence before the caller retrieves the finished result. In everyday application code, the Director is often omitted in favor of a fluent builder (`new HttpRequestBuilder().WithMethod("POST").WithTimeout(5).Build()`).

- **What varies:** how a composite object is constructed and represented.
- **Concrete scenario:** a test suite creates domain fixtures with a fluent `OrderBuilder` that supplies valid defaults and exposes `WithDiscount(...)` or `WithCurrency(...)`, keeping tests readable without repeating 12-argument constructors.

```csharp
var order = new OrderBuilder()
    .ForCustomer(vipCustomer)
    .WithItem(book, quantity: 2)
    .Build();
```

## Trade-offs and when not to apply

- **Benefits:** Finer control over multi-step construction, readable call sites for optional configuration, clean immutability once `Build()` returns, and reuse of assembly sequences across representations.
- **Costs:** Doubles the number of types when every domain class gets its own builder; mutable builder state can surprise callers if reused across builds.
- **When not to apply:** If an object has only two or three required fields, a regular constructor (or named arguments / record syntax in languages like C#, Kotlin, or Python) is shorter and avoids unnecessary boilerplate.

## Related Concepts

- [[Abstract Factory]] — (*similar to*) returns product families immediately, whereas Builder assembles one complex result across steps.
- [[Factory Method]] — (*similar to*) simpler single-call creation when no multi-step assembly is involved.
- [[Design Pattern]] — places Builder among the object-creational patterns.

## My Understanding

It helps to distinguish two styles: the **classic GoF Builder** (focused on multiple representations driven by a Director) and the **fluent/test-data Builder** (focused on ergonomic, immutable construction with defaults). In modern codebases the second form is far more common, and it should compete honestly with named parameters before earning a dedicated class.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Builder, p. 110. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
