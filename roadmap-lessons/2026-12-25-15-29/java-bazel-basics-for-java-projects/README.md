# Bazel Basics for Java Projects

## Problem to solve
Developers often waste time configuring and running builds because they lack a reproducible, fast build system. Without Bazel, Java projects may suffer from flaky builds, long compile times, and hidden dependency issues.

## Learning aim
Learn how to invoke Bazel from Java code to compile a simple Java class, understand the core concepts of Bazel build files, and see how to verify the build output programmatically.

## Fundamentals
- **BUILD file** – defines `java_binary` or `java_library` targets.
- **WORKSPACE** – marks the repository root for Bazel.
- **bazel build** – command that compiles targets.
- **Deterministic outputs** – Bazel caches results, guaranteeing the same output for the same inputs.

## Mental model
```
Source files -> Bazel target definition -> bazel build -> Deterministic JAR
```

## How the code works
`Main` contains a tiny helper method `isBazelTarget(String label)` that validates a Bazel label syntax (`//path:target`). The `main` method shows a typical workflow: write a label, check it, and print a friendly message. The method is pure, making it easy to test.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap syllabus topic: *Bazel* (https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/bazel@6FMj9tMAQPii_1kLtHJLk.md) – provides the definition and motivation for Bazel.
- No external project reference was supplied, so the lesson focuses purely on the syllabus concept.

## Video storyboard
### Scene 1
**Narration**: "Welcome! Let's see why reproducible builds matter."
**Visual**: Text slide showing a flaky build log vs a clean Bazel output.
**Code moment**: No code, just the illustration of a failing build.

### Scene 2
**Narration**: "Now we write a simple Bazel label validator in Java."
**Visual**: IDE view of `Main.java` with the `isBazelTarget` method highlighted.
**Code moment**: Show the method implementation that uses `String` operations.

### Scene 3
**Narration**: "Finally we run the tests to confirm our validator works."
**Visual**: Terminal output of `java -ea -cp build ExampleTest` showing success.
**Code moment**: Show the test class asserting true/false cases.

## Requirements
- JDK 21 (or later)
- No external libraries; only `java.lang` and `java.util`

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Label //src:main is a valid Bazel target.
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
The program prints a confirmation that the supplied label conforms to Bazel's `//path:target` syntax, and the test suite reports success.

## Try changing it
- Modify `isBazelTarget` to accept absolute filesystem paths and observe test failures.
- Add a new test case for a label with multiple colons and see the result.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/bazel@6FMj9tMAQPii_1kLtHJLk.md)
