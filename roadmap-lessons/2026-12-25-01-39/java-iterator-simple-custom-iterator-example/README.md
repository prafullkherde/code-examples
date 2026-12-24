# Iterator – Simple Custom Iterator Example

## Problem to solve
Developers often need to loop over a collection without exposing its internal representation. Writing a loop each time is repetitive and error‑prone, especially when the collection is a custom data structure. A clean, reusable way to traverse elements is to implement the `Iterator` interface.

## Learning aim
Learn how to create a minimal, standards‑compliant iterator for a custom container, understand the required methods (`hasNext`, `next`, `remove`), and see how to use it in a `for‑each`‑style loop.

## Fundamentals
* `java.util.Iterator<T>` defines three methods:
  * `boolean hasNext()` – true if another element exists.
  * `T next()` – returns the next element, throws `NoSuchElementException` if none.
  * `default void remove()` – optional operation; we will leave it unsupported.
* An `Iterable<T>` provides an `iterator()` method, enabling the enhanced `for` loop.

## Mental model
```
int[] data -> CustomIntCollection -> iterator() -> IntArrayIterator
               ^                                   |
               |                                   v
          for‑each loop                      hasNext() / next()
```

## How the code works
1. `CustomIntCollection` stores an `int[]` and implements `Iterable<Integer>`.
2. Its `iterator()` method returns a new instance of the inner class `IntArrayIterator`.
3. `IntArrayIterator` tracks a cursor index, implements `hasNext()` and `next()` according to the `Iterator` contract.
4. The `Main` class demonstrates usage by printing all numbers and also provides a static method `sumAll` that uses the iterator to compute the sum – this method is unit‑tested.

## Code map
* `src/Main.java` – implementation of `CustomIntCollection`, its iterator, and demo `main`.
* `tests/ExampleTest.java` – tests for `Main.sumAll` and basic iterator behavior.

## Evidence and sources
* Roadmap syllabus topic: https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/iterator@-17LFO72I8RKjJRMXct9k.md – defines what an iterator is and mentions `hasNext()` / `next()`.
* Java SE 21 standard library (`java.util.Iterator`, `java.util.Iterable`).

## Video storyboard
### Scene 1
**Narration**: "We start with a plain `int[]` that we want to iterate without exposing the array directly."
**Visual**: Show an array graphic with numbers 1‑5 and a lock icon over it.
**Code moment**: `int[] data = {1,2,3,4,5};`

### Scene 2
**Narration**: "We wrap the array in `CustomIntCollection` which implements `Iterable` and returns our custom iterator."
**Visual**: Diagram of `CustomIntCollection` containing the array and pointing to an `IntArrayIterator` object.
**Code moment**: `CustomIntCollection col = new CustomIntCollection(data);`

### Scene 3
**Narration**: "Using the enhanced for‑loop, the iterator walks through each element, and we sum them up."
**Visual**: Animated loop arrow moving over array elements, accumulating a total.
**Code moment**: `int total = Main.sumAll(col);`

## Requirements
* Java 21 (no external libraries).
* Only `java.lang` and `java.util` packages are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Iterating over collection: 1 2 3 4 5 
Sum computed by iterator: 15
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
The program prints each element followed by the correct sum (15). The test suite confirms that `sumAll` returns the correct total and that the iterator behaves according to the contract.

## Try changing it
* Modify `CustomIntCollection` to store `String[]` and update the iterator accordingly.
* Implement the optional `remove()` method to allow element deletion during iteration.
* Use the iterator directly instead of the enhanced for‑loop to see the raw `hasNext`/`next` calls.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/iterator@-17LFO72I8RKjJRMXct9k.md)
