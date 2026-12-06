# Introduction to Quarkus Concepts in Plain Java

## Learning aim
Understand the core ideas behind Quarkus—fast startup, low memory usage, and build‑time metadata—by implementing a tiny, pure‑Java example that mimics a service class and manual dependency injection.

## Fundamentals
* **Fast startup** – In Quarkus most configuration is processed at build time. In plain Java we can simulate this by creating objects once and reusing them.
* **Dependency injection** – Quarkus injects beans automatically. Here we will wire objects manually to illustrate the pattern.
* **Low memory footprint** – By avoiding reflection and heavy frameworks we keep the memory usage small.

## How the code works
* `GreetingService` provides a simple `greet(String name)` method.
* `Main` creates a single instance of `GreetingService` (simulating build‑time wiring) and uses it in `runGreeting`.
* The `main` method demonstrates the usage by printing a greeting.
* `ExampleTest` contains a deterministic test that checks the returned greeting string and prints a success message.

## Requirements
* Java 21 (or any recent JDK supporting the standard library).
* No external dependencies.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Hello, Alice!
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test will print:
```
All tests passed!
```

## Expected result
The program prints a greeting and the test confirms that the greeting logic works correctly.

## Try changing it
* Modify `GreetingService` to return a different language.
* Add another method in `Main` that formats the greeting differently and update the test accordingly.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/quarkus@w-kcKPh8U0P_jtT90_1Xy.md)
