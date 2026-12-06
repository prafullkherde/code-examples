# Testing in Java

## Learning aim
Learn how to write simple unit tests in Java using the built‑in `assert` statement and how to structure code so that it is easy to test.

## Fundamentals
- **Assertions** (`assert condition : message;`) can be enabled at runtime with the `-ea` flag.
- Keep logic in separate methods that return values – this makes them easy to test.
- A test class can contain a `main` method that runs the tests and reports success or failure.

## How the code works
`Main` provides two small utility methods:
1. `isPalindrome(String s)` – checks if a string reads the same forwards and backwards.
2. `sum(int a, int b)` – returns the arithmetic sum of two integers.

The `main` method demonstrates these utilities with example output.

`ExampleTest` contains a `main` method that runs a handful of assertions against the methods in `Main`. The test suite is executed with assertions enabled (`-ea`). If any assertion fails, the JVM throws an `AssertionError` and the program stops. If all pass, a success message is printed.

## Requirements
- Java 21 (or any recent JDK supporting `assert`).
- No external libraries; only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Testing utilities:
"radar" is a palindrome: true
"hello" is a palindrome: false
Sum of 3 and 4 is 7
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
When the tests are run with assertions enabled, the program should terminate with the message `All tests passed!`. If a test fails, an `AssertionError` with the provided message will be thrown.

## Try changing it
- Modify `isPalindrome` to ignore case and non‑alphabetic characters, then update the tests accordingly.
- Add a new method, e.g., `factorial(int n)`, and write tests for it.

---

**Note:** Assertions are disabled by default. Always run tests with the `-ea` flag (`java -ea …`).

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/testing@LgpsnXV0CTvTspjnsd0Rd.md)
