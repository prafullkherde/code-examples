# Java Modules (Beginner Lesson)

## Learning aim
Understand the basic idea of Java modules—how they group related code, expose a public API, and hide internal implementation. This lesson uses a simple class to illustrate the concept without requiring the full module system.

## Fundamentals
- **Modules** are a higher‑level way to organize code than packages.
- A module defines what it **exports** (public API) and what it **requires** (dependencies).
- At compile‑time and run‑time the Java module system enforces these boundaries.
- For beginners, we can mimic the idea by using a class with public methods (the API) and private helper methods (the hidden implementation).

## How the code works
`src/Main.java` contains a `Main` class that represents a tiny module named **calc**. It provides a public method `add(int a, int b)` that callers can use. Internally it uses a private method `multiply(int a, int b)` which is **not** visible outside the class, just like a module’s internal packages.

The `main` method demonstrates the public API by printing the sum of two numbers.

## Requirements
- Java 21 (or any recent JDK supporting `javac` and `java`).
- No external libraries; only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
**Expected output**
```
3 + 4 = 7
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
**Expected output**
```
All tests passed!
```

## Expected result
The program prints the correct addition result, and the test confirms that the public method works while the private helper remains inaccessible.

## Try changing it
- Modify `add` to also use `multiply` (e.g., compute `a * b + a + b`).
- Add another public method `subtract(int a, int b)` and test it.
- Observe that private methods cannot be called from `ExampleTest`—the compiler will reject such attempts, illustrating encapsulation.

---

**Note:** This lesson demonstrates the *spirit* of modules using access modifiers. Real Java modules involve a `module-info.java` file and the `java.base` module, which are beyond the scope of this beginner example.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/modules@kdxy8Zssnc5lJjdmjUyMc.md)
