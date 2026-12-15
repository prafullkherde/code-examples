# Simple Logging Facade Example

## Learning aim
Learn how to create a very small logging facade similar to SLF4J using only the Java standard library. The facade hides the concrete logging implementation so the rest of the code depends only on an interface.

## Fundamentals
- **Facade pattern** – provide a simple unified interface to a set of interfaces in a subsystem.
- **Abstraction** – code should depend on an abstract type (`Logger`) rather than a concrete logger implementation.
- **Java standard library** – we will use `java.util.logging.Logger` as the concrete implementation because we cannot add external dependencies.

## How the code works
`Main` defines a `Logger` interface with three methods (`info`, `warn`, `error`). Two implementations are provided:
- `JULLogger` wraps `java.util.logging.Logger` (JUL = Java Util Logging).
- `ConsoleLogger` writes messages directly to `System.out`.

`Main` contains a static factory method `createLogger(String type)` that returns the requested implementation. The `main` method demonstrates logging through the facade.

## Requirements
- Java 21 (or any recent JDK).
- No external libraries – only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output (exact wording may differ slightly because of the JUL formatter):
```
[INFO] Application started
[WARN] This is a warning
[ERROR] Something went wrong
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test program prints:
```
All tests passed!
```
if everything works.

## Expected result
The program runs without throwing exceptions, prints the three log lines, and the test program reports success.

## Try changing it
- Switch the logger type in `Main.main` from `"jul"` to `"console"` to see a different output format.
- Add a new method `debug(String msg)` to the `Logger` interface and implement it in both concrete classes.
- Change the log level filter in `JULLogger` to ignore `INFO` messages.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/slf4j@LGlZHKqyQ-aWtHnhklhgn.md)
