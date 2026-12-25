---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Favor Object Composition Over Class Inheritance
---

# Composition Over Inheritance

A core object-oriented design principle advising developers to reuse and extend behavior by assembling references to collaborating objects (**black-box reuse**) rather than subclassing existing implementations (**white-box reuse**). Gamma et al. (Section 1.6, p. 32) state it explicitly as "Favor object composition over class inheritance."

## Problem it addresses

Class inheritance binds a subclass tightly to its parent's internal representation and methods at compile time. When an application needs to vary along two or more independent dimensions (for example, pricing rules *and* shipping carriers), inheritance multiplies into a combinatorial explosion of subclasses (`ExpressInternationalHolidayOrder`, `StandardDomesticBulkOrder`). Changing a parent class also risks silently breaking subclasses—often called the fragile base class problem.

## Mechanism

With object composition, a host class holds a field typed to an interface or abstract class and delegates the variable responsibility to whatever collaborator is injected or assigned. Because the dependency passes through a public contract rather than internal inheritance hooks:

- Collaborators can be swapped at runtime (for example, replacing a [[Strategy]] or [[State]] object).
- Independent axes of variation combine additively instead of multiplicatively.
- Encapsulation stays intact because the host only sees the collaborator's interface.

```csharp
// Composition: payment behavior is delegated and replaceable
public sealed class Checkout
{
    private readonly IPaymentGateway _gateway;

    public Checkout(IPaymentGateway gateway) => _gateway = gateway;

    public void Pay(Money total) => _gateway.Charge(total);
}
```

## Trade-offs and when inheritance still fits

| Aspect | Object composition | Class inheritance |
| --- | --- | --- |
| Binding time | Runtime (flexible) | Compile time (fixed) |
| Coupling | Depends only on public interface | Often coupled to parent internals |
| Readability | Slightly more forwarding boilerplate | Direct, fewer objects to wire |
| Testability | Easy to substitute via [[Dependency Injection]] | Harder when base behavior is baked in |

- **Costs of composition:** More small classes, explicit wiring (or a container), and forwarding methods that add indirection when debugging.
- **When inheritance fits:** Use inheritance when there is a genuine, stable *is-a* hierarchy with a small number of fixed variants—especially inside a [[Template Method]] where the parent deliberately controls the invariant algorithm skeleton.

## Related Concepts

- [[Design Pattern]] — uses this principle throughout its object-scoped patterns.
- [[Strategy]] — replaces conditional branching or subclassing of algorithms with composed objects.
- [[Decorator]] — layers optional responsibilities dynamically instead of creating a subclass per combination.
- [[Template Method]] — the classic inheritance-based counterpoint to composition.
- [[Dependency Injection]] — the usual way composed collaborators enter an object.
- [[Seam]] — the enabling point created by depending on an interface rather than a concrete parent.

## My Understanding

Treating inheritance as a tool for **polymorphic type substitution** and composition as the default tool for **behavior reuse** resolves most hierarchy headaches early. When a subclass exists only to reuse three helper methods from an unrelated parent, extracting a composed helper is almost always the cleaner move.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Section 1.6, pp. 30-32. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
