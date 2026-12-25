# Master Design Patterns Intent Table

*Combines all 23 Gang of Four (GoF) patterns plus 3 additional patterns from Design Patterns Explained Simply (Object Pool, Private Class Data, and Null Object).*

---

## Creational Patterns
Focus: How objects are created, composed, and represented.

| Pattern | Scope | Core Intent | What Varies? |
| :--- | :--- | :--- | :--- |
| Abstract Factory | Object | Provide an interface for creating families of related or dependent objects without specifying their concrete classes. | Families of product objects |
| Builder | Object | Separate the construction of a complex object from its representation so the same construction process can create different representations. | How a composite object gets created |
| Factory Method | Class | Define an interface for creating an object, but let subclasses decide which class to instantiate. | Subclass of object that is instantiated |
| Prototype | Object | Specify the kinds of objects to create using a prototypical instance, and create new objects by copying it. | Class of object that is instantiated |
| Singleton | Object | Ensure a class has only one instance, and provide a global point of access to it. | The sole instance of a class |
| Object Pool (non-GoF) | Object | Recycle expensive-to-initialize objects that are no longer in use instead of creating and destroying them repeatedly. | Which pooled instance is checked out |

---

## Structural Patterns
Focus: How classes and objects are composed into larger structures.

| Pattern | Scope | Core Intent | What Varies? |
| :--- | :--- | :--- | :--- |
| Adapter | Class / Object | Convert the interface of a class into another interface clients expect so incompatible classes can work together. | Interface to an object |
| Bridge | Object | Decouple an abstraction from its implementation so the two can vary independently. | Implementation of an object |
| Composite | Object | Compose objects into tree structures to represent part-whole hierarchies, letting clients treat individuals and compositions uniformly. | Structure and composition of an object |
| Decorator | Object | Attach additional responsibilities to an object dynamically as a flexible alternative to subclassing. | Responsibilities of an object without subclassing |
| Facade | Object | Provide a unified, higher-level interface to a set of interfaces in a subsystem to make it easier to use. | Interface to a subsystem |
| Flyweight | Object | Use sharing to support large numbers of fine-grained objects efficiently. | Storage costs of objects |
| Proxy | Object | Provide a surrogate or placeholder for another object to control access to it. | How an object is accessed; its location |
| Private Class Data (non-GoF) | Object | Restrict write access to class attributes by extracting them into a separate data object initialized once. | Visibility / mutability of internal class data |

---

## Behavioral Patterns
Focus: How objects interact, communicate, and distribute responsibility.

| Pattern | Scope | Core Intent | What Varies? |
| :--- | :--- | :--- | :--- |
| Chain of Responsibility | Object | Avoid coupling the sender of a request to its receiver by giving multiple objects a chance to handle it along a chain. | Object that can fulfill a request |
| Command | Object | Encapsulate a request as an object to parameterize clients, queue/log requests, and support undoable operations. | When and how a request is fulfilled |
| Interpreter | Class | Given a language, define a representation for its grammar along with an interpreter to evaluate sentences in that language. | Grammar and interpretation of a language |
| Iterator | Object | Provide a way to access elements of an aggregate object sequentially without exposing its underlying representation. | How an aggregate's elements are traversed |
| Mediator | Object | Define an object that encapsulates how a set of objects interact, promoting loose coupling. | How and which objects interact |
| Memento | Object | Without violating encapsulation, capture and externalize an object's internal state so it can be restored later. | What private state is stored outside, and when |
| Observer | Object | Define a one-to-many dependency so that when one object changes state, all its dependents are notified and updated automatically. | Number of dependent objects and how they stay updated |
| State | Object | Allow an object to alter its behavior when its internal state changes; it appears to change its class. | States of an object |
| Strategy | Object | Define a family of algorithms, encapsulate each one, and make them interchangeable independently from clients. | An algorithm |
| Template Method | Class | Define the skeleton of an algorithm in an operation, deferring some steps to subclasses. | Steps of an algorithm |
| Visitor | Object | Represent an operation to be performed on elements of an object structure without changing the element classes. | Operations applied without changing element classes |
| Null Object (non-GoF) | Object | Encapsulate the absence of an object with a substitutable default "do-nothing" alternative to eliminate null checks. | Handling of missing/optional collaborators |