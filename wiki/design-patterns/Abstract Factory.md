---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Kit
---

# Abstract Factory

A creational, object-scoped pattern that provides an interface for creating families of related or dependent objects without specifying their concrete classes (Gamma et al., p. 99). Clients interact solely through abstract factory and abstract product interfaces.

## Problem it addresses

Systems that support multiple environments, themes, or storage backends often construct groups of objects that must match each other. Mixing a dark-mode button with a light-mode scrollbar, or a Postgres connection with a SQLite command builder, causes subtle bugs. Scattering `if (theme == ...)` checks around every `new` call duplicates platform logic across the codebase.

## Mechanism

```mermaid
classDiagram
    class AbstractFactory {
        <<interface>>
        +CreateProductA() AbstractProductA
        +CreateProductB() AbstractProductB
    }
    class ConcreteFactory1 {
        +CreateProductA() AbstractProductA
        +CreateProductB() AbstractProductB
    }
    class AbstractProductA {
        <<interface>>
    }
    class AbstractProductB {
        <<interface>>
    }
    class Client
    AbstractFactory <|.. ConcreteFactory1
    ConcreteFactory1 ..> AbstractProductA : creates
    ConcreteFactory1 ..> AbstractProductB : creates
    Client --> AbstractFactory : uses
    Client --> AbstractProductA : uses
    Client --> AbstractProductB : uses
```

An `IAbstractFactory` declares one creation method per product type in the family (`CreateButton()`, `CreateMenu()`, `CreateDialog()`). Each concrete factory (`DarkThemeFactory`, `LightThemeFactory`) implements those methods to return compatible concrete products. The application receives one factory instance—typically via [[Dependency Injection]]—and passes it where products are needed.

- **What varies:** entire families of collaborating product objects.
- **Concrete scenario:** a cross-platform desktop app injects an `IWidgetFactory`. On startup it picks either a macOS factory or a Windows factory, guaranteeing every window control created by the app belongs to the same visual toolkit.

## Trade-offs and when not to apply

- **Benefits:** Enforces consistency across related products, isolates concrete classes from clients, and makes swapping whole families trivial.
- **Costs:** Adding a **new product kind** to the family requires modifying the abstract factory interface and *every* concrete factory subclass. That rigidity is the pattern's main cost.
- **When not to apply:** Avoid it if you only create a single product (use [[Factory Method]] or a plain constructor) or if the set of products in the family keeps changing rapidly.

## Related Concepts

- [[Factory Method]] — (*uses*) concrete abstract factories often implement each creation operation as a factory method.
- [[Factory Method vs Abstract Factory]] — compares scope, intent, and extension trade-offs.
- [[Builder]] — (*similar to*) constructs one complex object step by step rather than returning a family of separate products immediately.
- [[Dependency Injection]] — the usual way a chosen concrete factory is supplied to application code.
- [[Singleton]] — (*combined with*) stateless concrete factories are often scoped as singletons.

## My Understanding

Abstract Factory pays off when **compatibility constraints** bind multiple objects together. If the objects can be mixed and matched freely, separate smaller factories or direct constructor injection keep the API much easier to evolve.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Abstract Factory, p. 99. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
