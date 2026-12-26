# Math Operations in Java

## Problem to solve
Developers often need to perform basic arithmetic but may forget edge cases such as integer division truncation or modulus behavior. A clear, reusable implementation avoids repeated bugs and clarifies intent.

## Learning aim
Learn how to implement and test simple arithmetic functions (add, subtract, multiply, divide, modulus) using only Java's standard library.

## Fundamentals
- `int` arithmetic uses 32‑bit two's complement.
- Division by zero throws `ArithmeticException`.
- The `%` operator returns the remainder, which may be negative depending on the dividend.

## Mental model
```
input (a, b) -> operation (add, sub, mul, div, mod) -> result (int)
```

## How the code works
`Main` provides static methods for each operation. The `main` method demonstrates usage with example values and prints the results. Each method contains a brief comment describing the arithmetic rule it follows.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap topic: https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/math-operations@ziD_XwzJSFQP_3iLjq9pA.md – defines the required operations and their importance.

## Video storyboard
### Scene 1
**Narration:** "We start with addition – the simplest operation, combining two numbers." 
**Visual:** Show two integers side‑by‑side with a plus sign.
**Code moment:** `int sum = Main.add(5, 3);`

### Scene 2
**Narration:** "Next, subtraction removes one value from another, handling negative results gracefully." 
**Visual:** A number decreasing by another number.
**Code moment:** `int diff = Main.subtract(5, 8);`

### Scene 3
**Narration:** "Division and modulus are tricky – division truncates toward zero and modulus returns the remainder." 
**Visual:** A pie being split into equal parts with leftovers highlighted.
**Code moment:** `int quot = Main.divide(7, 3); int rem = Main.modulus(7, 3);`

## Requirements
- Java 21 (or any JDK supporting `java.lang` and `java.util`).
- No external libraries.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
add(5, 3) = 8
subtract(5, 8) = -3
multiply(4, 6) = 24
divide(7, 3) = 2
modulus(7, 3) = 1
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
The program prints the results of each operation, and the test suite confirms that every method returns the correct integer value for a set of representative inputs.

## Try changing it
- Use `long` instead of `int` to handle larger numbers.
- Add overflow checks using `Math.addExact` etc.
- Implement floating‑point variants with `double`.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/math-operations@ziD_XwzJSFQP_3iLjq9pA.md)
