# Software architecture and design patterns

## Choose boundaries based on change and ownership
Layered architecture separates presentation, business logic and persistence. Hexagonal architecture puts domain/use cases behind ports, implemented by adapters. Clean architecture points dependencies inward. Modular monolith deploys one service with explicit module boundaries. Microservices trade independent deployability for network failures, consistency complexity and operations.
## Patterns
- Factory: centralize construction; excessive factories add indirection.
- Strategy: interchangeable algorithms; choose at runtime.
- Adapter: translate external interface; isolate vendor details.
- Repository: domain-facing data operations; avoid hiding important database semantics.
- Observer/pub-sub: notify subscribers; account for duplication/order and delivery.
- State machine: explicit valid transitions; persist state and reject illegal transitions.
- CQRS: separate read/write models when justified; creates synchronization burden.
## Diagram
```text
Browser → API adapter → Use case → Domain
                          ↓
                     Repository port
                          ↓
                     SQL adapter → DB
```
## Decision records
Context, options, decision, consequences, evidence, status and date. Example: choose modular monolith for small team and transactions; revisit if independently scaling or releasing modules becomes necessary.
