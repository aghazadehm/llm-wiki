---
type: comparison
status: draft
tags:
  - design
  - architecture
---

# Adapter vs Facade vs Proxy vs Decorator

Four structural patterns all place a wrapper object in front of existing code. Reading only their class diagrams makes them look interchangeable; comparing **interface changes** and **wrapping intent** cleanly separates them (Gamma et al., pp. 157, 196, 208, 233).

## Side-by-side comparison

| Pattern | Interface change? | Wraps how many objects? | Core intent | Who creates/wires the inner object? |
| --- | --- | --- | --- | --- |
| [[Adapter]] | **Yes** — converts to an *existing* expected interface | Usually one | Make incompatible interfaces collaborate | Client or composition root |
| [[Facade]] | **Yes** — defines a *new*, simpler interface | Usually many (a subsystem) | Reduce complexity and coupling to a subsystem | Often created or coordinated internally |
| [[Proxy]] | **No** — keeps the same interface | One real subject | Control *access* (lazy, remote, protection) | Often created or managed by the proxy itself |
| [[Decorator]] | **No** — keeps the same interface | One (often nested recursively) | Dynamically *add responsibilities* | Passed in by the caller / composition root |

## Quick mental test

```mermaid
flowchart TB
    A["Adapter"] -->|"new expected interface"| A1["1 incompatible class"]
    F["Facade"] -->|"new simpler interface"| F1["Many subsystem classes"]
    P["Proxy"] -->|"same interface"| P1["Controls access to 1 subject"]
    D["Decorator"] -->|"same interface"| D1["Adds stackable behavior"]
```

- **Adapter:** "This class has the right behavior but the *wrong shape*."
- **Facade:** "This subsystem has too many moving parts; give me *one simple doorway*."
- **Proxy:** "Control *when, where, or whether* callers reach this object."
- **Decorator:** "Keep the same contract, and *layer extra behavior* around it."

## Related Concepts

- [[Adapter]] — translates an incompatible contract into the target contract.
- [[Facade]] — simplifies access across a multi-class subsystem.
- [[Proxy]] — mediates access to a real subject.
- [[Decorator]] — attaches stackable responsibilities without subclassing.
- [[Design Pattern Relationships]] — places all four in Zimmer's basic structural layer.

## My Understanding

Because Proxy and Decorator look identical in code, naming conventions matter: naming a class `CachingProductRepositoryDecorator` vs `LazyProductRepositoryProxy` tells the next reader whether it is meant to be stacked freely or to own access lifecycle.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Adapter, p. 157; Decorator, p. 196; Facade, p. 208; Proxy, p. 233. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
