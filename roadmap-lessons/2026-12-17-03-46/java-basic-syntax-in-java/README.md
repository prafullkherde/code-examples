# Basic Syntax in Java

## Learning aim
Learn the essential Java syntax elements: classes, methods, fields, primitive types, statements, and how to compile and run a simple program.

## Fundamentals
- Every Java program starts with a class definition.
- The entry point is a `public static void main(String[] args)` method.
- Statements end with a semicolon `;`.
- Primitive types (`int`, `double`, `boolean`, `char`, etc.) are the building blocks.
- Methods can return values; they are declared with a return type before the method name.

## How the code works
`Main.java` defines a class `Main` that contains:
- A constant field `PI` demonstrating a `static final` field.
- Several static methods that each perform a tiny calculation and return a primitive value. These methods are deliberately simple so the lesson can focus on syntax rather than complex logic.
- The `main` method prints the results of those helper methods, showing how to call them and how the output looks.

## Requirements
- Java Development Kit (JDK) 21 or later.
- No external libraries; only the Java Standard Library (`java.lang` and `java.util`).

## Run the example
```bash
# Compile
javac -d build src/Main.java
# Run
java -cp build Main
```
You should see the printed results of the sample calculations.

## Run the tests
```bash
# Compile both source and test files
javac -d build src/Main.java tests/ExampleTest.java
# Execute tests with assertions enabled
java -ea -cp build ExampleTest
```
The test program will print `All tests passed!` when everything is correct.

## Expected result
When running the example program you will see output similar to:
```
Sum of 3 and 5 = 8
Product of 4 and 6 = 24
Is 10 greater than 7? true
Average of 2.0, 4.0, 6.0 = 4.0
First character of "Java" = J
```
When running the test program the console will show:
```
All tests passed!
```

## Try changing it
- Modify the arithmetic methods to use different numbers and observe the new output.
- Add another method that returns a `long` or `float` and update both `Main` and the test accordingly.
- Experiment with `if` statements inside a method to see how control flow works.

---

**Compilation commands**
- Compile source: `javac -d build src/Main.java`
- Compile tests: `javac -d build src/Main.java tests/ExampleTest.java`
- Run program: `java -cp build Main`
- Run tests: `java -ea -cp build ExampleTest`

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/basic-syntax@OlbQNB6YXZjO1J7D0lZU1.md)
