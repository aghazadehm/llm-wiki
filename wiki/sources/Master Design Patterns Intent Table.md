---
type: source
status: draft
title: "Master Design Patterns Intent Table"
last_updated: 2026-12-26
tags:
  - design
---

# Master Design Patterns Intent Table

A compact reference note in `raw/articles/` that lists all 23 Gang of Four design patterns plus three non-GoF patterns (Object Pool, Private Class Data, and Null Object) drawn from *Design Patterns Explained Simply*.

## What it records

For each pattern grouped under Creational, Structural, and Behavioral categories, the table captures four columns:

- **Pattern** — canonical name, marking non-GoF entries explicitly.
- **Scope** — class or object (or both for Adapter).
- **Core Intent** — a concise statement of the problem the pattern addresses.
- **What Varies?** — the specific axis of change the pattern isolates (such as an algorithm, an object's interface, a family of products, or internal state).

## Articles drawn from this source

- [[Design Pattern]] — references the purpose/scope table and the "what varies" framing.
- [[Factory Method]], [[Abstract Factory]], [[Builder]], [[Singleton]] — creational intents.
- [[Adapter]], [[Decorator]], [[Facade]], [[Proxy]] — structural intents.
- [[Strategy]], [[Observer]], [[State]], [[Command]], [[Template Method]] — behavioral intents.

## Related Concepts

- [[Design Pattern]] — the conceptual overview of the catalog.
- [[Design Patterns Elements of Reusable Object-Oriented Software]] — the primary book behind the 23 GoF entries in this table.

## My Understanding

The "What Varies?" column is the most useful lens for quick recall: before picking a pattern, an engineer should be able to name the concrete axis of variation it is meant to absorb. If nothing varies along that axis, the pattern is likely premature indirection.

## Sources

- Vault reference note, *Master Design Patterns Intent Table*. `raw/articles/design-patterns-master-intent.md`
