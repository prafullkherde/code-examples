# Spring Data JPA‑like Repository Pattern in Plain Java

## Learning aim
Learn how to emulate the core idea of Spring Data JPA – a repository interface that Spring implements automatically – using only Java’s standard library. You will create a simple generic `CrudRepository` interface, an in‑memory implementation, and see how to use it.

## Fundamentals
- **Repository interface** – defines CRUD operations.
- **Automatic implementation** – in Spring this is generated at runtime; here we write a tiny manual implementation that works for any entity type.
- **Entity** – a plain Java object with an `id` field.

## How the code works
1. `CrudRepository<T, ID>` declares `save`, `findById`, `findAll`, `deleteById`.
2. `InMemoryCrudRepository<T, ID>` stores entities in a `Map<ID,T>`.
3. `User` is a sample entity with `Long id` and `String name`.
4. `Main` creates a repository for `User`, performs a few operations, and prints the results.
5. `ExampleTest` validates that the repository behaves as expected.

## Requirements
- Java 21 (or any recent JDK). No external dependencies.

## Run the example
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -cp build Main
```
You should see the list of stored users printed to the console.

## Run the tests
```bash
java -ea -cp build ExampleTest
```
The test will print `All tests passed!` if everything works.

## Expected result
```
All users in repository:
User{id=1, name='Alice'}
User{id=2, name='Bob'}
All tests passed!
```

## Try changing it
- Add another field to `User` (e.g., `email`) and adjust the `toString` method.
- Replace the `Map` with a `List` and implement `findById` by searching the list.
- Create a second entity type (e.g., `Product`) and use the same repository implementation.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/spring-data-jpa@WzWOxBUKKg6LeuBmVesc2.md)
