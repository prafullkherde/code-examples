# Java JDBC Basics: Simulating a Simple Query Builder

## Problem to solve
Developers often need to build SQL queries dynamically, but they struggle with string concatenation errors, missing parameters, and unsafe code. Without a clear pattern, the resulting queries can be buggy or vulnerable to injection.

## Learning aim
Learn how to design a tiny, type‑safe helper that mimics part of JDBC’s `PreparedStatement` workflow: constructing a query with placeholders and later filling them with values.

## Fundamentals
- **JDBC**: Java Database Connectivity, the standard API for interacting with relational databases.
- **PreparedStatement**: Allows you to write SQL with `?` placeholders and set parameters separately, avoiding manual string interpolation.
- **StringBuilder**: Efficiently builds strings in Java.

## Mental model
```
SQL template  ->  placeholder insertion  ->  final query string
    input          (setParam)               result
```

## How the code works
1. `QueryBuilder` stores a raw SQL template containing `?` placeholders.
2. `setParam(int index, Object value)` records values in a list.
3. `build()` replaces each placeholder with the string representation of the stored value, handling quoting for `String` values.
4. `Main` demonstrates building a simple SELECT statement and prints the final query.

## Code map
- **src/Main.java** – implementation of `QueryBuilder` and a demo `main` method.
- **tests/ExampleTest.java** – deterministic tests that verify placeholder substitution and edge cases.

## Evidence and sources
- Roadmap topic **Java JDBC** (https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/jdbc@9UbRG752qxJdUwmqEAjN3.md) – provides the context that JDBC helps applications send requests to databases. This lesson addresses the *building* part of that request.

## Video storyboard
### Scene 1
**Narration**: "When you need to query a database, start with a template that contains placeholders."
**Visual**: Show a text editor with `String sql = "SELECT * FROM users WHERE id = ? AND status = ?";`
**Code moment**: `new QueryBuilder(sql)`

### Scene 2
**Narration**: "Next, bind actual values to each placeholder, just like `PreparedStatement.setInt` or `setString`."
**Visual**: Highlight two lines `builder.setParam(1, 42); builder.setParam(2, "active");`
**Code moment**: Calls to `setParam` inside `Main`.

### Scene 3
**Narration**: "Finally, generate the complete query string and run it against the database."
**Visual**: Console output showing the fully rendered SQL.
**Code moment**: `System.out.println(builder.build());`

## Requirements
- Java 21 (standard library only: `java.lang`, `java.util`).
- No external dependencies.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
**Expected output**:
```
SELECT * FROM users WHERE id = 42 AND status = 'active'
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
**Expected test output**:
```
All tests passed!
```

## Expected result
The program prints a correctly interpolated SQL string, and the tests confirm that placeholder handling works for numbers, strings, and edge cases.

## Try changing it
- Add more placeholders and corresponding `setParam` calls.
- Change a parameter type to `null` and observe how the builder renders it as `NULL`.
- Experiment with a different SQL template (e.g., INSERT) to see the builder’s flexibility.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/jdbc@9UbRG752qxJdUwmqEAjN3.md)
