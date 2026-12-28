# Repository Boundary Example

## Problem to solve
Developers often need a simple way to enforce business rules (boundaries) around data access without pulling in heavy frameworks like Spring Data. Without clear boundaries, code can unintentionally store invalid data or exceed resource limits, leading to bugs and performance issues.

## Learning aim
Learn how to implement a tiny, framework‑free repository that enforces a size limit and validates entries before storing them. This demonstrates the core idea of *repository boundaries* in a beginner‑friendly way.

## Fundamentals
- **Repository** – an object that abstracts persistence operations (e.g., `add`, `findById`).
- **Boundary** – a rule that the repository enforces (e.g., maximum number of stored items, non‑null fields).
- **Domain object** – a plain Java object representing the data (here, `Item`).

## Mental model
```
input (Item) -> repository (checks boundaries) -> stored collection / result
```

## How the code works
`Main` contains a static inner class `Item` and a static class `ItemRepository`. The repository keeps an `ArrayList<Item>` and enforces two boundaries:
1. The repository cannot hold more than `MAX_CAPACITY` items.
2. An `Item` must have a non‑empty `name`.

Public methods:
- `boolean add(Item item)` – returns `true` if the item was stored, `false` otherwise.
- `Item findById(int id)` – returns the matching item or `null`.
- `int size()` – current number of stored items.

The `main` method demonstrates normal usage and boundary violations.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Spring Data documentation (https://docs.spring.io/spring-data/commons/reference/) mentions repository boundaries as a place to apply validation and limits. This lesson mirrors that idea without using Spring.

## Video storyboard
### Scene 1
- **Narration**: "We often need a place to store objects while protecting our system from bad data."
- **Visual**: Show a simple box labeled *Repository* with arrows pointing to it.
- **Code moment**: Highlight the `ItemRepository` class declaration.

### Scene 2
- **Narration**: "Our repository checks two rules: a maximum capacity and a non‑empty name."
- **Visual**: Show a checklist next to the repository.
- **Code moment**: Highlight the `add` method logic.

### Scene 3
- **Narration**: "If a rule is broken, the repository rejects the request, keeping the system safe."
- **Visual**: Show a red “X” on an invalid item.
- **Code moment**: Highlight the return values in `add` and the test assertions.

## Requirements
- Java 21 (or any Java 8+ compatible version)
- No external libraries; only `java.lang` and `java.util`

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Added item 1: true
Added duplicate id: false
Added too many items: false
Found item 2: Item{id=2, name='Second'}
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
Expected output:
```
All tests passed!
```

## Expected result
The repository stores valid items up to its capacity, rejects duplicates and oversized names, and can retrieve items by id.

## Try changing it
- Reduce `MAX_CAPACITY` and observe more rejections.
- Add a new rule, such as a maximum name length, and update the tests.

## Live source references
- Developer-roadmap topic: [selected topic](https://docs.spring.io/spring-data/commons/reference/)
