---
type: index
status: draft
tags:
  - design
  - architecture
---

# Design Patterns Index

Entry point for the object-oriented design patterns domain. It maps the foundational ideas, the first batch of high-frequency Gang of Four (GoF) patterns, and key comparisons. Written articles appear as wikilinks; planned articles remain plain text until drafted.

## Foundational concepts

- [[Design Pattern]] — what a pattern is, GoF classification by purpose and scope, and the trade-offs of applying patterns.
- [[Composition Over Inheritance]] — why delegating behavior through object references usually scales better than deep subclass hierarchies.
- [[Design Pattern Relationships]] — Walter Zimmer's three relationship categories (uses, similar to, combined with) and layered catalog view.

## Domain map

```mermaid
flowchart LR
    subgraph Found["Foundations"]
        DP["Design Pattern"]
        COI["Composition Over Inheritance"]
        DPR["Design Pattern Relationships"]
    end

    subgraph Creat["Creational"]
        FM["Factory Method"]
        AF["Abstract Factory"]
        BLD["Builder"]
        SGL["Singleton"]
    end

    subgraph Struct["Structural"]
        ADP["Adapter"]
        DEC["Decorator"]
        FAC["Facade"]
        PRX["Proxy"]
    end

    subgraph Behav["Behavioral"]
        STR["Strategy"]
        OBS["Observer"]
        ST["State"]
        CMD["Command"]
        TM["Template Method"]
    end

    subgraph Other["Other Vault Domains"]
        SEAM["Seam"]
        DI["Dependency Injection"]
        TD["Test Doubles"]
    end

    COI --> STR
    COI --> DEC
    DI --> AF
    DI --> STR
    SEAM --> FM
    SGL -.->|"hinders"| TD
    AF -->|"uses"| FM
```

## Written pattern articles

### Creational

- [[Factory Method]] — lets subclasses decide which product class to instantiate.
- [[Abstract Factory]] — creates families of related objects without naming their concrete types.
- [[Builder]] — separates complex object construction from its final representation.
- [[Singleton]] — restricts a class to one instance with a global access point, and why it often hurts testability.

### Structural

- [[Adapter]] — translates one class's interface into the interface a client expects.
- [[Decorator]] — attaches extra responsibilities to an object dynamically by wrapping it.
- [[Facade]] — provides a simplified entry point over a complex subsystem.
- [[Proxy]] — places a surrogate in front of another object to control access to it.

### Behavioral

- [[Strategy]] — encapsulates interchangeable algorithms behind a shared interface.
- [[Observer]] — notifies dependent objects automatically when a subject's state changes.
- [[State]] — lets an object swap its behavior as its internal state transitions.
- [[Command]] — turns a request into an object to support queuing, logging, and undo.
- [[Template Method]] — fixes an algorithm's skeleton while deferring selected steps to subclasses.

## Comparisons

- [[Strategy vs State]] — identical class structures driven by different intents and transition ownership.
- [[Adapter vs Facade vs Proxy vs Decorator]] — four wrapper patterns separated by whether they change the interface, simplify a subsystem, control access, or layer behavior.
- [[Factory Method vs Abstract Factory]] — single-product subclassing versus multi-product object composition.

## Planned articles

Kept as plain text rather than links until written:

- **Creational:** Prototype Pattern *(distinct filename to avoid colliding with the prototyping domain's Prototype article)*, Object Pool.
- **Structural:** Bridge, Composite, Flyweight, Private Class Data.
- **Behavioral:** Chain of Responsibility, Interpreter, Iterator, Mediator, Memento, Visitor, Null Object.
- **Comparisons:** Builder vs Abstract Factory, Template Method vs Strategy, Chain of Responsibility vs Command.

## Relationship to other domains

- `wiki/design/` supplies the structural properties patterns rely on: a [[Seam]] marks where behavior can vary, and [[Dependency Injection]] is the common way to pass concrete [[Strategy]] or factory collaborators into a client.
- `wiki/testing/` highlights the testability cost of global state: [[Singleton]] hinders substitution with [[Test Doubles]], whereas injected abstractions make substitution straightforward.
- `wiki/legacy-code/` uses wrapper ideas alongside techniques such as [[Wrap Method]] when introducing changes safely.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997). `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007). `raw/articles/Relationships between Design Patterns.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
