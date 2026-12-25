---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Surrogate
---

# Proxy

A structural, object-scoped pattern that provides a surrogate or placeholder for another object in order to control access to it (Gamma et al., p. 233).

## Problem it addresses

Sometimes a client should not talk directly to a real object—because creating it is expensive (virtual initialization), it lives on a remote machine (RPC/network boundary), callers need permission checks (protection), or repeated queries should be intercepted before touching the real resource.

## Mechanism

```mermaid
classDiagram
    class Client
    class Subject {
        <<interface>>
        +Request()
    }
    class RealSubject {
        +Request()
    }
    class Proxy {
        -realSubject: RealSubject
        +Request()
    }
    Client --> Subject : uses
    Subject <|.. RealSubject
    Subject <|.. Proxy
    Proxy --> RealSubject : controls access
```

The proxy implements the exact same interface as the real subject and forwards authorized requests to it. GoF (Gamma et al., p. 233) highlights common proxy roles:

- **Virtual proxy:** defers creating an expensive object until its first actual use (lazy loading).
- **Remote proxy:** represents an object running in another process or over a network.
- **Protection proxy:** enforces access-control rules before delegating.
- **Smart reference:** adds housekeeping such as reference counting or locking on access.

- **What varies:** how and where an object is accessed.
- **Concrete scenario:** an `ImageGallery` holds `LazyImageProxy` instances for 500 thumbnails; each proxy reads disk bytes and decodes pixels only when `Render()` is called while the tile is on screen.

## Trade-offs and when not to apply

- **Benefits:** Keeps access control, laziness, and network plumbing transparent to clients while preserving the subject's contract.
- **Costs:** Extra latency and indirection; remote proxies in particular can hide network failures behind local-looking method calls, leading callers to ignore timeouts and retries.
- **When not to apply:** If you do not need gated access or deferred creation, call the real object directly. If the goal is stacking flexible, caller-chosen behavioral layers, [[Decorator]] expresses that intent more accurately.

## Related Concepts

- [[Adapter vs Facade vs Proxy vs Decorator]] — separates Proxy's access-control intent from Decorator, Adapter, and Facade.
- [[Decorator]] — (*similar to*) uses the same wrapper structure, but is usually composed dynamically by the client rather than hiding or managing the real subject.
- [[Adapter]] — (*distinct per Zimmer*) changes the interface, whereas Proxy keeps the interface unchanged.

## My Understanding

The line between Proxy and Decorator blurs in code because both implement and wrap the same interface. The practical tell is **lifecycle and intent**: a Proxy typically controls *whether, when, or where* the real subject is reached (often creating or owning it), while a Decorator receives an already-built collaborator to enrich its behavior.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Proxy, p. 233. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
