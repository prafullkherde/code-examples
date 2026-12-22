# Array vs ArrayList

## Problem to solve
Developers often start with plain Java arrays for storing collections, then run into limitations: fixed size, manual resizing, and cumbersome element removal. This leads to bugs and wasted time when the collection needs to grow or shrink dynamically.

## Learning aim
Learn when to use a primitive array versus an `ArrayList`, understand their API differences, and see a simple example that swaps between them.

## Fundamentals
- **Array**: `T[]` fixed length, accessed via index, `length` property, cannot change size after creation.
- **ArrayList**: `java.util.ArrayList<T>` resizable, provides `add`, `remove`, `size()`, and automatic resizing.
- Autoboxing converts primitive values to wrapper types when stored in an `ArrayList`.

## Mental model
```
input (raw values) -> choose container (array or ArrayList) -> perform operations -> result (collected values)
```

## How the code works
`Main` contains two static helper methods:
1. `sumArray(int[] arr)` – iterates a fixed‑size array and returns the sum.
2. `sumList(List<Integer> list)` – iterates an `ArrayList` (or any `List`) and returns the sum.

Both methods demonstrate the same logic but with different collection types. The `main` method shows a quick demo of both.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap syllabus topic: "Array vs ArrayList" (https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/array-vs-arraylist@a-EQiBUlSgdZba1mW36op.md) – provides the conceptual difference that this lesson explains.

## Video storyboard
### Scene 1
- **Narration**: "When you need a collection with a known size, a plain array is simple and fast."
- **Visual**: Show code `int[] numbers = {1,2,3};` and a diagram of a fixed block of slots.
- **Code moment**: `int sum = Main.sumArray(new int[]{1,2,3});`

### Scene 2
- **Narration**: "If the collection size changes at runtime, switch to an ArrayList which grows automatically."
- **Visual**: Show `ArrayList<Integer> list = new ArrayList<>();` with elements being added.
- **Code moment**: `int sum = Main.sumList(java.util.Arrays.asList(1,2,3));`

### Scene 3
- **Narration**: "Both approaches give the same result for summing, but the choice affects flexibility and performance."
- **Visual**: Side‑by‑side comparison of output values.
- **Code moment**: Print statements in `Main.main` showing both sums.

## Requirements
- Java 21 (or any recent JDK) 
- No external libraries; only `java.lang` and `java.util`

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Sum using array: 6
Sum using ArrayList: 6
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
The program prints the same sum for both collection types, demonstrating interchangeable logic while highlighting the flexibility of `ArrayList`.

## Try changing it
- Modify the array size or add more elements to the list and observe the sums.
- Replace `int` with another primitive type (e.g., `double`) and adjust the methods accordingly.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/array-vs-arraylist@a-EQiBUlSgdZba1mW36op.md)
