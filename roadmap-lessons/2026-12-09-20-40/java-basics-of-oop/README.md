# Basics of OOP

## Learning aim
Learn how to model real‑world concepts with classes, inheritance, and polymorphism using plain Java.

## Fundamentals
* **Class** – a blueprint that defines fields (state) and methods (behavior).
* **Encapsulation** – hide internal data behind private fields and expose it through public methods.
* **Inheritance** – a subclass re‑uses the code of a parent class.
* **Polymorphism** – a reference of the parent type can point to any subclass instance and the correct overridden method is executed at runtime.

## How the code works
The `src/Main.java` file defines three classes in the default package:

* `Animal` – the base class with a private `name` field and a `speak()` method.
* `Dog` and `Cat` – subclasses that override `speak()` to return their own sound.
* `Main` – contains a `public static String animalSound(Animal a)` helper that demonstrates polymorphic dispatch, and a `main` method that prints a few example sounds.

## Requirements
* Java 21 (or any recent JDK supporting the standard library).
* No external libraries – only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output:
```
Buddy says: Woof!
Whiskers says: Meow!
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test program prints a success message when all assertions pass.

## Expected result
When the tests finish you should see:
```
All tests passed!
```
If an assertion fails the JVM will abort with an `AssertionError`.

## Try changing it
* Add a new subclass `Bird` that returns "Tweet!" and update `Main` or the tests to use it.
* Change the `name` of an animal and observe the printed output.
* Experiment with adding another method to `Animal` (e.g., `public int age`) and see how encapsulation works.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/basics-of-oop@DZ4BX4NYeCQbjGSj56lng.md)
