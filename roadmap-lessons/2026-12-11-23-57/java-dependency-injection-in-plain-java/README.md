# Dependency Injection in Plain Java

## Learning aim
Teach beginners how to implement manual dependency injection using constructors and interfaces, improving loose coupling and testability.

## Fundamentals
- **Dependency Injection (DI)**: Providing a class its required collaborators from outside rather than creating them internally.
- **Constructor injection**: Dependencies are passed via a constructor.
- **Interface abstraction**: Code depends on abstractions, not concrete implementations.
- No external libraries; only `java.lang` and `java.util`.

## How the code works
- `MessageService` is an interface defining a contract.
- `ConsoleMessageService` implements `MessageService` and prints messages to the console.
- `Greeter` depends on `MessageService`; it receives the implementation through its constructor (constructor injection).
- `Main` creates the concrete service, injects it into `Greeter`, and calls `greet`.
- `ExampleTest` verifies that the injection works by using a test double (`FakeMessageService`).

## Requirements
- Java 21 (or any recent JDK). No external dependencies.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
**Expected output**
```
Hello, Dependency Injection!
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
The program prints a greeting using the injected service, and the test confirms the `Greeter` uses the provided `MessageService` correctly.

## Try changing it
- Implement another `MessageService` that writes to a `StringBuilder` and observe the different behaviour.
- Switch to setter injection by adding a `setMessageService` method in `Greeter` and modify `Main` accordingly.

---

**File list**
- `src/Main.java`
- `tests/ExampleTest.java`

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/dependency-injection@zItXmuluDtl6HkTYQ7qMh.md)
