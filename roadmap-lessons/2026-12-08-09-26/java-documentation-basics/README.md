# Documentation Basics

## Learning aim
Understand how to provide clear, programmatic documentation for a simple Java utility and how to test it.

## Fundamentals
* Documentation is human‑readable text that explains what code does.
* In Java we often expose a `String getHelp()` method that returns usage information.
* Keeping the documentation in code ensures it stays in sync with the implementation.

## How the code works
`Main` contains a static method `getHelp()` that builds a multi‑line help message describing the program. The `main` method prints this help text when the program is run without arguments, otherwise it echoes the first argument. The help text is deliberately kept simple so beginners can see how to construct and return documentation strings.

## Requirements
* Java 21 (no external libraries)
* Only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output (when no arguments are given):
```
Usage: java Main [message]
If a message is provided, it will be printed back.
```
If you run `java -cp build Main Hello` you will see:
```
Hello
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test program will print `All tests passed!` when everything works.

## Expected result
The program prints the help text or echoes the supplied argument, and the test suite confirms that `getHelp()` returns exactly the expected string.

## Try changing it
* Modify the help message in `Main.getHelp()` and re‑run the program.
* Add another static method that returns a short description and write a test for it.
* Experiment with different command‑line arguments.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/documentation@vRZAtylN3zfHIv3SidYkA.md)
