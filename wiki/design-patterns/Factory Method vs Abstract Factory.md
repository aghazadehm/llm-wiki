---
type: comparison
status: draft
tags:
  - design
  - architecture
---

# Factory Method vs Abstract Factory

Both [[Factory Method]] and [[Abstract Factory]] decouple callers from concrete `new` expressions, and Zimmer explicitly uses this pair as an example of *X uses Y in its solution* (Zimmer, Section 3.2, p. 3): concrete abstract factories frequently implement their creation methods as factory methods.

## Side-by-side comparison

```mermaid
flowchart LR
    subgraph FM["Factory Method (inheritance)"]
        CR["Creator"] <|-- CC["ConcreteCreator"]
        CC -->|"creates 1"| PR["Product"]
    end

    subgraph AF["Abstract Factory (composition)"]
        CL["Client"] -->|"uses"| IF["IAbstractFactory"]
        IF -->|"creates family"| PA["ProductA + ProductB"]
    end
```

| Dimension | Factory Method | Abstract Factory |
| --- | --- | --- |
| **GoF scope** | Class (uses inheritance) | Object (uses composition) |
| **What it creates** | One product | A family of related, compatible products |
| **Primary mechanism** | Subclass overrides a creation method | Client holds a factory object implementing an interface |
| **Easy extension** | Adding a new concrete creator/product pair | Adding a whole new product family |
| **Hard extension** | Changing the base workflow signature | Adding a new product *type* to the family (touches every factory) |

## How they evolve together

Many systems start with a single [[Factory Method]] inside a base class. Once a second and third related product must match the first (for example, a button, dialog, and menu sharing a UI theme), those methods are commonly extracted into a dedicated [[Abstract Factory]] object passed in via [[Dependency Injection]].

## Related Concepts

- [[Factory Method]] — single-product creation deferred to subclasses.
- [[Abstract Factory]] — multi-product family creation delegated to a composed factory object.
- [[Builder]] — another object-creational pattern focused on multi-step assembly of one complex object.
- [[Design Pattern Relationships]] — highlights *uses* and *similar to* links between creational patterns.

## My Understanding

Choose [[Factory Method]] when a base class workflow needs one pluggable object created by subclasses; choose [[Abstract Factory]] when unrelated client code needs a **matched set** of objects without knowing which concrete family is active.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Abstract Factory, p. 99; Factory Method, p. 121. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007), Section 3.2, p. 3. `raw/articles/Relationships between Design Patterns.pdf`
