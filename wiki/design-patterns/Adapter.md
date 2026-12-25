---
type: concept
status: draft
tags:
  - design
  - refactoring
aliases:
  - Wrapper
---

# Adapter

A structural pattern (class- or object-scoped) that converts the interface of an existing class into another interface clients expect, enabling otherwise incompatible classes to collaborate (Gamma et al., p. 157).

## Problem it addresses

You frequently need to integrate a third-party SDK, legacy module, or external service whose method signatures, types, or units do not match your domain interface. Modifying the external library is impossible, and polluting your core business code with translation calls spreads vendor coupling everywhere.

## Mechanism

```mermaid
classDiagram
    class Client
    class Target {
        <<interface>>
        +Request()
    }
    class ObjectAdapter {
        -adaptee: Adaptee
        +Request()
    }
    class Adaptee {
        +SpecificRequest()
    }
    Client --> Target : uses
    Target <|.. ObjectAdapter
    ObjectAdapter o--> Adaptee : translates to
```

Two forms exist in GoF (Gamma et al., p. 157):

- **Object adapter (preferred):** implements the target interface and holds a composed reference to the *adaptee*, translating incoming calls and return values. Works even when the adaptee is sealed or subclassed independently.
- **Class adapter:** inherits from both target and adaptee to translate via overrides. Requires multiple inheritance (available in C++), which restricts its use in single-inheritance languages like C# or Java.

- **What varies:** the interface presented for an object.
- **Concrete scenario:** your application depends on `IEmailSender.Send(Message)`. A vendor library provides `SmtpVendorClient.DispatchRaw(string mime)`. `VendorEmailAdapter` implements `IEmailSender`, formats the MIME payload, and delegates to `DispatchRaw`.

```csharp
public sealed class VendorEmailAdapter : IEmailSender
{
    private readonly SmtpVendorClient _client;
    public VendorEmailAdapter(SmtpVendorClient client) => _client = client;

    public void Send(Message message) => _client.DispatchRaw(ToMime(message));
}
```

## Trade-offs and when not to apply

- **Benefits:** Keeps third-party types out of core domain logic, makes swapping vendors easier, and provides a clean boundary for [[Test Doubles]] in unit tests.
- **Costs:** Adds an extra wrapper class and minimal translation overhead.
- **When not to apply:** If you own both the caller and the callee and can change the interface directly, refactor the mismatch away instead of stacking adapters. For wrapping an entire multi-class subsystem with a simpler API, use [[Facade]].

## Related Concepts

- [[Adapter vs Facade vs Proxy vs Decorator]] — separates Adapter from other wrapper patterns by intent.
- [[Facade]] — defines a new, simplified interface over a whole subsystem rather than adapting one class to an existing interface.
- [[Decorator]] — (*distinct per Zimmer*) keeps the same interface while adding behavior.
- [[Proxy]] — (*distinct per Zimmer*) keeps the same interface while controlling access.
- [[Composition Over Inheritance]] — explains why object adapters are favored over class adapters.

## My Understanding

Adapters are the workhorse of hexagonal and clean architectures: every time an application defines its own port interface and wraps a database driver, payment SDK, or clock library behind it, it is applying the Object Adapter pattern to contain external churn.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Adapter, p. 157. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
