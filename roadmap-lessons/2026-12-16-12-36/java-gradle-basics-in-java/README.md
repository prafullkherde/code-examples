# Gradle Basics in Java

## Learning aim
Teach beginners the core concepts of Gradle (tasks, dependencies, and build lifecycle) by implementing a tiny, self‑contained simulation in plain Java.

## Fundamentals
- **Task** – a unit of work that can be executed.
- **Dependency** – a relationship where one task must run before another.
- **Build script** – describes tasks and their dependencies.

In real projects Gradle reads a `build.gradle` file; here we model the same idea with Java classes.

## How the code works
- `Task` is a functional interface representing a piece of work.
- `BuildEngine` stores tasks and their dependencies, then runs them in the correct order.
- `Main` creates a few example tasks (`clean`, `compile`, `jar`) and demonstrates the engine.

## Requirements
- Java 21 (no external libraries).
- Only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected console output:
```
Running task: clean
Running task: compile
Running task: jar
Build finished.
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test prints:
```
All tests passed.
```

## Expected result
The build engine should execute tasks respecting their declared dependencies, and the test should confirm that the engine returns the correct execution order.

## Try changing it
- Add a new task `test` that depends on `compile`.
- Change the order of task registration and observe that the engine still respects dependencies.
- Introduce a circular dependency and see the exception message.

---

**Note:** This lesson does **not** require an actual Gradle installation; it demonstrates the ideas using plain Java code.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/gradle@rmDIm5dqtdlNfPhvpqS7-.md)
