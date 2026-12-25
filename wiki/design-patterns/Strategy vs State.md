---
type: comparison
status: draft
tags:
  - design
  - architecture
---

# Strategy vs State

[[Strategy]] and [[State]] share virtually identical class diagrams: a context holds a reference to an interface and delegates method calls to the current implementation. What separates them is **intent** and **who drives the change** (Gamma et al., pp. 338, 349).

## Side-by-side comparison

```mermaid
flowchart LR
    subgraph STR["Strategy: caller picks algorithm"]
        C1["Client"] -->|"sets"| CTX1["Context"]
        CTX1 -->|"delegates"| IS["IStrategy"]
        IS --- SA["PolicyA"]
        IS --- SB["PolicyB"]
    end

    subgraph ST["State: object transitions itself"]
        CTX2["Context"] -->|"delegates"| IST["IState"]
        IST --- S1["Draft"]
        IST --- S2["Paid"]
        S1 -->|"transitions"| S2
    end
```

| Dimension | Strategy | State |
| --- | --- | --- |
| **Core intent** | Select one interchangeable algorithm for a task | Change an object's behavior as its internal lifecycle evolves |
| **Who picks the implementation?** | Usually the **client** (or composition root) | The **context** or the **concrete state objects** themselves |
| **Awareness of siblings** | Strategies are independent and unaware of each other | States often know which next states are legal transitions |
| **Frequency of change** | Set once per context or switched explicitly by caller | Transitions repeatedly during the object's lifetime |
| **Typical example** | Tax policy, sorting rule, compression codec | Order lifecycle (`Draft` -> `Paid` -> `Shipped`), TCP connection state |

## When the distinction matters

Treating State like Strategy leaks transition logic out to callers, forcing every client to check `if (order.IsPaid)` before choosing the right object. Conversely, treating Strategy like State buries simple pluggable choices inside hidden self-switching logic that surprises callers.

## Related Concepts

- [[Strategy]] — encapsulates independent algorithms behind a shared contract.
- [[State]] — encapsulates lifecycle-dependent behavior and transitions.
- [[Design Pattern Relationships]] — categorizes this pair as *X is similar to Y* because of shared structure and divergent intent.

## My Understanding

A quick litmus test: **does the object transition itself to the next implementation?** If yes, you are modeling [[State]]. If an outside caller chooses which implementation fits the job, you are modeling [[Strategy]].

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), State, p. 338; Strategy, p. 349. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Walter Zimmer, *Relationships between Design Patterns*, Forschungszentrum Informatik, Karlsruhe, 1994 (PDF dated 2007), Section 3.2, p. 3. `raw/articles/Relationships between Design Patterns.pdf`
