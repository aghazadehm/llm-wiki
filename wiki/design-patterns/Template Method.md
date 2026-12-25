---
type: concept
status: draft
tags:
  - design
  - refactoring
---

# Template Method

A behavioral, class-scoped pattern that defines the skeleton of an algorithm in a base class operation, deferring selected steps to subclasses without altering the overall structure (Gamma et al., p. 360).

## Problem it addresses

Two or more workflows frequently share the exact same outer sequence—validate input, open resource, process data, close resource—while differing in one or two middle steps. Copy-pasting the workflow across classes duplicates the invariant control flow, so fixing a bug or changing ordering requires patching every copy.

## Mechanism

```mermaid
classDiagram
    class AbstractClass {
        <<abstract>>
        +TemplateMethod()
        #StepOne()*
        #StepTwo()
    }
    class ConcreteClassA {
        #StepOne()
        #StepTwo()
    }
    class ConcreteClassB {
        #StepOne()
    }
    AbstractClass <|-- ConcreteClassA
    AbstractClass <|-- ConcreteClassB
```

The abstract base class implements a fixed public method (the *template method*) that calls abstract operations (required subclass steps) and optional *hook* methods (empty or default virtual steps subclasses may override). This follows the Hollywood Principle: "don't call us, we'll call you"—the base class controls flow, while subclasses plug in details.

- **What varies:** individual steps inside a fixed algorithm skeleton.
- **Concrete scenario:** `DataImporter.Import(path)` always runs `Open()`, `Parse()`, `Validate()`, `Save()`, and `Close()`. `CsvImporter` and `XmlImporter` override only `Parse()`.

```csharp
public abstract class DataImporter
{
    public void Import(string path)
    {
        var raw = ReadFile(path);
        var records = Parse(raw);
        Validate(records);
        Save(records);
    }

    protected abstract IReadOnlyList<Record> Parse(string raw);
    protected virtual void Validate(IReadOnlyList<Record> records) { }
}
```

## Trade-offs and when not to apply

- **Benefits:** Eliminates duplicate workflow scaffolding and guarantees invariant steps run in the right order across subclasses.
- **Costs:** Uses inheritance, which fixes the variant at compile time, splits understanding across parent and child classes, and gets awkward when subclasses must also honor the Liskov Substitution Principle if a step does not apply to them.
- **When not to apply:** If variants must be swapped at runtime or combined along multiple axes, prefer [[Strategy]] or passing step delegates into a single concrete class ([[Composition Over Inheritance]]).

## Related Concepts

- [[Composition Over Inheritance]] — explains why Template Method's inheritance binding is a deliberate trade-off against Strategy.
- [[Strategy]] — (*similar to*) swaps the entire algorithm via composition at runtime instead of overriding steps in a subclass.
- [[Factory Method]] — (*combined with*) often called as one of the deferred steps inside a template method.
- [[Design Pattern Relationships]] — places Template Method in Zimmer's basic layer alongside Objectifier.

## My Understanding

Template Method works cleanly when the inheritance hierarchy is shallow (one base class, a few concrete subclasses) and the invariant lifecycle truly must be enforced. In deeper hierarchies, "yo-yo" jumping between parent and child methods becomes hard to follow, and passing callback functions or a Strategy object is usually easier to read.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Template Method, p. 360. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
