# Play Framework Basics (Conceptual Introduction)

## Learning aim
Learn the core ideas behind the Play Framework—its MVC pattern, routing, and how a controller method processes a request—using plain Java without any external libraries.

## Fundamentals
- **Model‑View‑Controller (MVC)**: Separates an application into three parts.
  - *Model*: the data structures.
  - *View*: how data is presented (usually HTML). In this lesson we will just return a string.
  - *Controller*: the code that receives a request, interacts with the model, and returns a view.
- **Routing**: Play matches an HTTP request (method + path) to a controller method. We will simulate this with a simple `Router` class.

## How the code works
- `Main` contains a static inner class `Router` that stores a map of routes ("GET /hello" → a `Handler`).
- A `Handler` is a functional interface that returns a `String` (the response body).
- `Main.handleRequest(method, path)` looks up the appropriate handler and returns its result, or a 404 message.
- The `main` method demonstrates a few example requests.

## Requirements
- Java 21 (or any recent JDK).
- Only standard library classes (`java.util` and `java.lang`).

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
You should see output similar to:
```
GET /hello -> Hello, Play!
GET /goodbye -> Goodbye, Play!
GET /unknown -> 404 Not Found
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test prints `All tests passed!` when successful.

## Expected result
The program prints the simulated request handling results. The test validates that known routes return the correct strings and that an unknown route returns the 404 message.

## Try changing it
- Add a new route, e.g., `"POST /submit"`, with a custom handler.
- Modify a handler to return JSON‑like text.
- Change the 404 message.

---

**Note**: This lesson demonstrates Play Framework concepts using plain Java without any actual web server or Play dependencies. It is safe, self‑contained, and suitable for beginners.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/play-framework@kN-mXxqUPNJNsJGQ0U_7J.md)
