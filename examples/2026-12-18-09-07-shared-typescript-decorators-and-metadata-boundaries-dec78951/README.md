# TypeScript Decorators and Metadata Boundaries

## Learning aim
Understand how to create a simple class decorator, how it can add metadata, and how to keep the decorated class type‑safe.

## Fundamentals
- Decorators are functions applied to classes, methods, accessors, properties, or parameters.
- The `reflect-metadata` library is often used for storing metadata, but here we implement a tiny in‑memory metadata store without external packages.
- A decorator should preserve the original type of the class so that consumers get proper typings.

## How the code works
- `metadataStore` is a plain `Map` that holds arbitrary key/value pairs per class constructor.
- `LogCreation` is a class decorator that:
  1. Stores a friendly name in `metadataStore`.
  2. Wraps the original constructor with a new class that logs when an instance is created and then forwards all arguments to the original constructor.
- `getMetadata` is a helper to retrieve stored metadata for a given class.
- `Greeter` is a sample class decorated with `LogCreation`.

## Requirements
- Node.js with the `tsx` runner (provided by the package contract).
- No external runtime dependencies; everything runs in plain TypeScript.

## Run the example
```bash
npm run start
```
The script will create a `Greeter` instance and output log messages.

## Run the tests
```bash
npm test
```
The Jest suite checks that:
- The decorator logs exactly once per instantiation.
- Metadata can be retrieved correctly.
- The returned instance is still of type `Greeter`.

## Expected result
Running the program prints:
```
[LogCreation] Creating instance of Greeter
Hello, World!
```
The tests all pass.

## Try changing it
- Modify `LogCreation` to store additional metadata (e.g., a timestamp).
- Create another decorated class and verify its metadata.
- Change the log message format and observe the test update.
