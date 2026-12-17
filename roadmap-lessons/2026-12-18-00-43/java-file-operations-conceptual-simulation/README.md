# File Operations (Conceptual Simulation)

## Learning aim
Learn how to design methods that *represent* file operations such as reading, writing, and checking existence, using only the Java standard library classes `java.lang` and `java.util`. The lesson shows how to structure code, handle edge cases, and test the logic without accessing the real file system.

## Fundamentals
- In real programs file handling is done with `java.io` or `java.nio.file`. Here we simulate those actions with in‑memory data structures.
- A `Map<String,String>` will act as a virtual file system where the key is a file path and the value is the file content.
- Operations we will cover:
  1. `readFile(String path)` – return the stored content or `null` if the file does not exist.
  2. `writeFile(String path, String content)` – store or replace content for a path.
  3. `fileExists(String path)` – check whether a path is present in the virtual store.
- The simulation keeps the data static so that the state is shared between calls, just like a real file system.

## How the code works
`Main` contains a private static `Map<String,String>` called `VIRTUAL_FS`. The public static methods manipulate this map:
- `writeFile` puts the content into the map.
- `readFile` fetches the value; if the key is missing it returns `null`.
- `fileExists` checks `VIRTUAL_FS.containsKey`.
The `main` method demonstrates a typical workflow: write a file, read it back, and report whether it exists.

## Requirements
- Java 21 (or any recent JDK supporting the standard library). 
- No external dependencies; only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
You should see output similar to:
```
Writing to /tmp/example.txt
Read content: Hello, virtual file!
File '/tmp/example.txt' exists: true
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test program prints a single line when all checks pass.

## Expected result
```
All tests passed!
```
If any assertion fails, the JVM will abort with an `AssertionError` because the tests are run with `-ea` (enable assertions).

## Try changing it
- Modify `writeFile` to reject `null` content and observe the test failure.
- Add a new method `deleteFile(String path)` that removes an entry from `VIRTUAL_FS` and write a test for it.
- Change the simulated file path format and see how the logic adapts.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/file-operations@NowpzyPVFcX082j5YS5i8.md)
