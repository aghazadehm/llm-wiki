---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Virtual Constructor
---

# Factory Method

A creational, class-scoped pattern that defines an interface for creating an object, letting subclasses decide which concrete class to instantiate (Gamma et al., p. 121). It shifts instantiation out of the core workflow so the caller depends only on the product abstraction.

## Problem it addresses

When a framework or base class knows *when* it needs a new object (for example, opening a document or dispatching a notification) but cannot know *which exact class* to construct, calling `new ConcreteProduct()` directly hard-codes a dependency. Adding a new variant then forces edits inside the base workflow instead of extending it.

## Mechanism

```mermaid
classDiagram
    class Creator {
        <<abstract>>
        +CreateProduct()* Product
        +Operation()
    }
    class ConcreteCreator {
        +CreateProduct() Product
    }
    class Product {
        <<interface>>
    }
    class ConcreteProduct
    Creator <|-- ConcreteCreator
    Product <|.. ConcreteProduct
    ConcreteCreator ..> ConcreteProduct : creates
    Creator --> Product : uses
```

A `Creator` class declares a `CreateProduct()` factory method returning a product interface or base type. Its business logic calls `CreateProduct()` instead of `new`. Concrete subclasses override the factory method to return their specific product.

- **What varies:** the concrete subclass of the object being instantiated.
- **Concrete scenario:** an export pipeline defines `RunExport()` which requests an `IReportWriter` from `CreateWriter()`. `PdfExporter` returns a `PdfWriter`; `CsvExporter` returns a `CsvWriter`. The orchestration code stays untouched when adding JSON or HTML exports.

```csharp
public abstract class ReportExporter
{
    protected abstract IReportWriter CreateWriter();

    public void Export(ReportData data)
    {
        var writer = CreateWriter();
        writer.Write(data);
    }
}
```

## Trade-offs and when not to apply

- **Benefits:** Isolates concrete class names, supports extension without modifying existing creator logic, and creates a natural [[Seam]] for substituting test doubles in subclassed tests.
- **Costs:** Requires parallel creator and product class hierarchies, which can feel heavy when only one or two variants exist.
- **When not to apply:** If a class always instantiates the same concrete type with no realistic variation, a direct constructor call is simpler and clearer. When you need to pass a creator around without subclassing, passing a factory delegate or using [[Abstract Factory]] via [[Dependency Injection]] is often cleaner.

## Related Concepts

- [[Abstract Factory]] — (*used by*) concrete abstract factories frequently implement product creation as factory methods.
- [[Factory Method vs Abstract Factory]] — contrasts single-product inheritance with multi-product composition.
- [[Template Method]] — (*combined with*) factory methods often act as primitive steps called inside a template method skeleton.
- [[Seam]] — overriding a factory method in a test subclass is a classic object seam.

## My Understanding

In modern languages with first-class functions and dependency injection containers, classic subclass-based Factory Method is used less often than a simple injected `Func<T>` or factory interface. It still shines inside base frameworks where the workflow itself owns the lifecycle and subclasses supply the product type.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Factory Method, p. 121. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
