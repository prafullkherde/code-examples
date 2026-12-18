# Angular Native Federation Boundaries Lesson

## Learning aim
Understand how a conceptual native federation contract can be modeled in TypeScript without relying on Angular or React runtime APIs.

## Fundamentals
- A *remote module* is represented by a plain TypeScript object that follows a contract (`RemoteModule`).
- The *host* loads a remote by name using a deterministic registry.
- No bundler or runtime magic is used – the example is pure TypeScript and runs in Node.

## How the code works
1. `RemoteModule` interface defines the shape of a federated module.
2. Two concrete implementations (`UserModule` and `ProductModule`) are created.
3. `registry` maps module names to their implementations.
4. `loadRemote(name)` looks up the name in the registry and returns the matching module or `undefined`.
5. The host can call `getData()` on the returned module to get module‑specific data.

## Requirements
- Node ≥ 18
- The provided `package.json` includes TypeScript, ts-node (`tsx`) and Jest for testing.

## Run the example
```bash
npm run start
```
The script will load the `user` remote and log its data.

## Run the tests
```bash
npm test
```
All Jest tests are deterministic and verify the contract behavior.

## Expected result
Running the example prints:
```
User data: Alice
```
The test suite passes with zero failures.

## Try changing it
- Add a new remote module (e.g., `order`) and update the registry.
- Modify `loadRemote` to throw an error for unknown names and adapt the tests accordingly.
