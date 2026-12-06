# Hibernate‑like In‑Memory ORM Demo

## Learning aim
Understand the basic idea behind an Object‑Relational Mapping (ORM) tool such as Hibernate: mapping Java objects to a data store and providing simple CRUD operations without writing SQL.

## Fundamentals
* **Entity** – a plain Java class that represents a table row.
* **Repository** – a class that hides the persistence details. In real Hibernate this would talk to a database; here we use an in‑memory `List`.
* **Primary key** – a unique identifier (`id`) that lets the repository locate a specific entity.

## How the code works
* `User` is a simple POJO acting as an entity with `id`, `name` and `email` fields.
* `UserRepository` mimics a Hibernate `Session`/`EntityManager`. It stores `User` objects in a `List<User>` and offers:
  * `save(User u)` – adds a new user or updates an existing one (identified by `id`).
  * `findById(Long id)` – returns an `Optional<User>`.
* `Main` demonstrates creating users, persisting them with `save`, and retrieving them with `findById`.

## Requirements
* Java 21 (or any recent JDK supporting the standard library).
* No external dependencies.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected console output:
```
Saved user: User{id=1, name='Alice', email='alice@example.com'}
Found user: User{id=1, name='Alice', email='alice@example.com'}
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test program will print:
```
All tests passed!
```
if every assertion succeeds.

## Expected result
* The demo shows how an ORM abstracts persistence logic.
* The test confirms that `save` and `findById` work as intended.

## Try changing it
* Add a second entity class (e.g., `Product`) and a matching repository.
* Implement a `deleteById(Long id)` method in `UserRepository` and test it.
* Change the storage from a `List` to a `Map<Long, User>` for faster look‑ups.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/hibernate@UEiDzzodyEu5O1xFAFDly.md)
