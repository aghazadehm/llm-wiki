---
type: concept
status: draft
tags:
  - design
  - architecture
aliases:
  - Action
  - Transaction
---

# Command

A behavioral, object-scoped pattern that encapsulates a request as a standalone object, allowing clients to parameterize operations, queue or log requests, and support undoable actions (Gamma et al., p. 263).

## Problem it addresses

Direct method calls execute immediately and vanish: you cannot easily place them on a background queue, retry them after failure, serialize them to an audit log, or undo them later. In UI frameworks and job schedulers, the component that triggers an action (a button or toolbar) should not be hard-wired to the receiver that carries out the domain work.

## Mechanism

```mermaid
classDiagram
    class Client
    class Invoker {
        -command: Command
        +Run()
    }
    class Command {
        <<interface>>
        +Execute()
        +Undo()
    }
    class ConcreteCommand {
        -receiver: Receiver
        +Execute()
        +Undo()
    }
    class Receiver {
        +Action()
    }
    Client ..> ConcreteCommand : creates
    Invoker o--> Command : invokes
    Command <|.. ConcreteCommand
    ConcreteCommand --> Receiver : delegates to
```

Define an `ICommand` interface (typically `Execute()`, and optionally `Undo()`). Each concrete command stores its receiver reference and any parameters needed to perform the request. An *invoker* (menu item, worker loop, dispatcher) stores or triggers command objects without knowing what concrete work they perform.

- **What varies:** when, where, and how a request is executed.
- **Concrete scenario:** a text editor represents `InsertText`, `DeleteSelection`, and `ApplyBold` as command objects pushed onto a history stack, enabling clean multi-step undo/redo and macro playback.

```csharp
public interface ICommand
{
    void Execute();
    void Undo();
}
```

## Trade-offs and when not to apply

- **Benefits:** Decouples request sender from receiver, enables queuing, batching, scheduling, logging, and undo/redo stacks cleanly.
- **Costs:** Proliferates small command classes—one per operation—and implementing reliable `Undo()` often requires capturing extra prior state (snapshots) carefully.
- **Language note:** When you only need delayed execution without undo or serialization, a closure or callback function achieves the same decoupling with less code.
- **When not to apply:** Do not wrap straightforward synchronous method calls in command classes if you have no need for queuing, history, undo, or decoupled invocation.

## Related Concepts

- [[Design Pattern Relationships]] — highlights how Command can be combined with Memento (planned) for undo support or Composite (planned) for macros.
- [[Strategy]] — (*similar to*) both encapsulate behavior as objects; Strategy represents *how* to compute a result, while Command represents *a request to do something*.
- [[Observer]] — (*combined with*) listeners can enqueue commands to defer side effects outside notification loops.

## My Understanding

Command is the conceptual ancestor of modern task queues, CQRS command handlers, and Redux-style action objects. Whenever an operation needs to survive beyond the current call stack—to be retried, audited, or reversed—reifying the call into data is worth the extra type.

## Sources

- Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994 (CD edition, August 1997), Command, p. 263. `raw/books/DesignPatterns - Elements of Reusable Object-Oriented Software.pdf`
- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
