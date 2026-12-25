# Streams in Java

## Problem to solve
Developers often need to process collections (filter, map, reduce) with verbose loops, leading to error‑prone and hard‑to‑read code. This lesson shows how to replace such loops with the Java Stream API.

## Learning aim
Learn how to create a stream from a `List`, apply intermediate operations (`filter`, `map`), and collect or reduce results using only the Java standard library.

## Fundamentals
- **Stream**: a sequence of elements supporting aggregate operations.
- **Intermediate operation**: returns a new stream (e.g., `filter`, `map`).
- **Terminal operation**: produces a non‑stream result (e.g., `collect`, `sum`).
- The Stream API lives in `java.util.stream`.

## Mental model
```
input List<Integer> -> stream pipeline (filter -> map -> collect) -> result List<Integer> or int
```

## How the code works
`Main` provides two static helper methods:
1. `getEvenNumbers(List<Integer>)` creates a stream, filters even numbers, and collects them back into a `List`.
2. `sum(List<Integer>)` creates an `IntStream` from the list and uses `sum()` as a terminal operation.
The `main` method demonstrates these helpers with a sample list.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap topic: **Streams** – https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/stream-api@WHxAwfdKHQSOg0TLX05EG.md – provides the definition of the Stream API and its basic operations, supporting the problem statement and the solution approach.

## Video storyboard
### Scene 1
**Narration**: "We start with a plain `List<Integer>` that we want to filter for even numbers."
**Visual**: Show a list `[1, 2, 3, 4, 5, 6]` and a crossed‑out loop.
**Code moment**: `List<Integer> evens = Main.getEvenNumbers(list);`

### Scene 2
**Narration**: "The `getEvenNumbers` method turns the list into a stream, applies `filter(i -> i % 2 == 0)`, and collects the result back to a list."
**Visual**: Diagram of the stream pipeline: list → stream → filter → collect → new list.
**Code moment**: `return numbers.stream().filter(i -> i % 2 == 0).toList();`

### Scene 3
**Narration**: "Finally we sum the even numbers using `IntStream` and `sum()`."
**Visual**: Show the even list `[2, 4, 6]` collapsing into the total `12`.
**Code moment**: `int total = Main.sum(evens);`

## Requirements
- Java 21 (or any Java 8+ runtime)
- No external libraries

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Original list: [1, 2, 3, 4, 5, 6]
Even numbers: [2, 4, 6]
Sum of evens: 12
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
The program prints the original list, the filtered even numbers, and their sum. The test suite validates the helper methods return the correct values.

## Try changing it
- Modify `getEvenNumbers` to filter numbers greater than 3 instead of even numbers.
- Change `sum` to compute the average using `average()` and observe the new output.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/stream-api@WHxAwfdKHQSOg0TLX05EG.md)
