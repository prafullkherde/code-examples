# Angular Module Federation – Conceptual TypeScript Lesson

## Learning aim
Understand how a host application and remote micro‑frontend define a contract and share dependencies using a pure TypeScript model that mirrors Angular Module Federation.

## Fundamentals
* **Host** – loads one or more remotes and provides shared services.
* **Remote** – exports a component (or any value) that the host can render.
* **Shared scope** – a set of symbols that both sides agree to use the same instance of (e.g., a `Logger` service).
* The lesson models these ideas with interfaces, classes and a tiny registry – no real Angular runtime is involved.

## How the code works
* `Component<T>` – a generic interface representing a renderable unit that receives `props`.
* `Logger` – a simple shared service.
* `RemoteModule` – describes what a remote exports (`component` and optional `providers`).
* `Host` – a class that can register remotes and instantiate their component, injecting shared services from its own container.
* The `main` function demonstrates a host loading a remote and printing the rendered string.

## Requirements
* Node 18+ with `tsx` for running TypeScript directly.
* The scripts defined in the supplied `package.json` (start, typecheck, test).

## Run the example
```bash
npm run start
```
You should see the rendered output in the console.

## Run the tests
```bash
npm test
```
All tests are deterministic and must pass.

## Expected result
Running the program prints:
```
[Host] Rendering RemoteWidget with message: Hello from Remote!
```
The test suite checks that the host correctly resolves the remote component and that the shared `Logger` instance is the same for both host and remote.

## Try changing it
* Add another remote with a different component.
* Introduce a second shared service (e.g., `Config`) and see how it is injected.
* Modify the `props` shape and observe TypeScript type‑checking in action.
