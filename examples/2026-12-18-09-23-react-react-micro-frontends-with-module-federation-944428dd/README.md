# React Module Federation – In‑Memory Lesson

## Learning aim
Understand how a host application can dynamically consume a remote module using a pure TypeScript representation of Webpack Module Federation.

## Fundamentals
- **Remote**: an object that exports a function or value.
- **Host**: loads the remote at runtime via a simple registry.
- **Federation contract**: a shared TypeScript interface that both sides agree on.

## How the code works
`src/index.ts` defines:
1. An interface `CounterApi` that describes a remote feature – a `getValue` getter and an `increment` method.
2. A `RemoteRegistry` that mimics the runtime container used by Webpack.
3. A `registerRemote` helper that a remote calls to expose its implementation.
4. A `loadRemote` helper that a host calls to retrieve the remote implementation.
5. A tiny *remote* implementation (`counterRemote`) that follows `CounterApi` and registers itself under the name `"counter"`.
6. A *host* function `runHost` that loads the remote, uses the API and returns the final value.

All of this runs in‑memory, no network, no DOM, and no real bundler.

## Requirements
- Node 20+ (or any recent version supporting ES2022).
- The scripts defined in `package.json` (provided by the generator).
- No additional dependencies are required beyond the allowed list.

## Run the example
```bash
npm run start
```
The command executes `tsx src/index.ts` which prints the final counter value (`2`).

## Run the tests
```bash
npm test
```
The Jest suite validates that the host can load the remote, that the contract is honoured, and that state is isolated per remote instance.

## Expected result
Running the program prints:
```
Final counter value: 2
```
The test suite passes with 3 successful tests.

## Try changing it
- Add another method to `CounterApi` (e.g. `reset`).
- Implement a second remote with a different initial value.
- Modify the host to call the new method and observe the output.
