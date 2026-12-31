# Programming fundamentals and internals

## Core mental models
A program transforms input into output while preserving invariants. Values, references and lifetime matter: assigning a reference may alias mutable data; copying can be shallow or deep. Stack frames represent calls; heap allocations can outlive calls. Garbage collection does not prevent retaining unused references.
### Learning sequence
- Types, literals, control flow, functions, arrays, maps, sets, exceptions and modules.
- Scope, lexical bindings, closure, recursion, call stack, prototypes/classes, generics and interfaces.
- Pure functions vs effects, composition, error values, dependency injection, immutability.
- Concurrency: threads share memory; processes isolate it; async tasks interleave. Shared mutable state requires synchronization.
- Debugging: reproduce, minimize, inspect stack and local values, form hypothesis, test, fix, add regression.
### Practice
Implement a CSV parser, CLI inventory tool and in-memory key/value store. Test invalid input, duplicates, empty data and scale. Explain O(n) scanning versus O(1) expected hash lookup. Profile before optimizing.
### Languages
Python: iterators, generators, context managers, dataclasses, typing. JavaScript/TS: closures, event loop, promises, structural types, narrowing, modules. Java/C#: managed runtimes, generics, interfaces, thread pools. C/C++: pointers, lifetime, compiler, linker, RAII, ownership; Rust: ownership, borrowing, traits, Result. Choose for project constraints, not trends.
