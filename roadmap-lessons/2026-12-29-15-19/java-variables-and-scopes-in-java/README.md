# Variables and Scopes in Java

## Problem to solve
Developers often confuse where a variable can be accessed, leading to bugs such as `Variable not initialized` or accidental shadowing. This lesson shows how to declare variables with the correct scope and how Java enforces it.

## Learning aim
By the end of the lesson you will be able to:
- Declare local, instance, and class (static) variables.
- Understand block scope and variable shadowing.
- Predict where a variable is visible in code.

## Fundamentals
- **Primitive types** (`int`, `double`, `boolean`, `char`, etc.) store raw values.
- **Reference types** store object references.
- **Scope** is the region of the program where a name is visible.
  - **Class scope** – static fields.
  - **Instance scope** – non‑static fields.
  - **Method (local) scope** – variables declared inside a method.
  - **Block scope** – variables inside `{}` such as loops or `if` statements.
- A variable declared in an inner block can **shadow** a variable with the same name in an outer block.

## Mental model
```
input   ->   Java compiler determines scope rules   ->   result (compile‑time errors or successful access)
```

## How the code works
`Main` contains three groups of methods that demonstrate each kind of variable:
1. `classVariableDemo` works with a static field.
2. `instanceVariableDemo` works with an instance field.
3. `localAndBlockScopeDemo` shows local variables, block scope, and shadowing.
Each method returns a `String` describing what happened, which the tests verify.

## Code map
- **Implementation**: `src/Main.java`
- **Tests**: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap topic: *Variables and Scopes* – explains the concepts we teach.
- Java Language Specification (section 6.3) – defines scope rules (used as reference for correctness).

## Video storyboard
### Scene 1
- **Narration**: "Let's start with a class (static) variable and see how it lives for the whole program."
- **Visual**: Code editor shows `static int counter` and a method that increments it.
- **Code moment**: `Main.classVariableDemo()` is called and prints the counter value.

### Scene 2
- **Narration**: "Now an instance variable – each object gets its own copy."
- **Visual**: Two `Main` objects are created, each calling `instanceVariableDemo()`.
- **Code moment**: Output shows different instance field values.

### Scene 3
- **Narration**: "Finally, local and block scope – watch shadowing happen inside an if‑statement."
- **Visual**: A method with a local `int x` and an inner block that redeclares `int x`.
- **Code moment**: The method returns a string explaining the values before and after the block.

## Requirements
- Java 21 (or any recent JDK supporting `java.lang` and `java.util`).
- No external libraries.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output (example):
```
Class variable demo: counter = 1
Instance variable demo: id = 1
Local and block scope demo: outer=5, inner=10, after block=5
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
Expected result: the test prints `All tests passed!`.

## Expected result
The program compiles, runs, and the tests confirm that the demonstrated scopes behave as described.

## Try changing it
- Modify the static field and observe the change across multiple calls.
- Add another block that shadows a variable and see how the value differs.
- Change the instance field to `final` and note the compilation error when trying to modify it.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/variables-and-scopes@VBNcAO0STaZJ1iV9A7utv.md)
