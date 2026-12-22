# Volatile Keyword in Java

## Problem to solve
Developers often encounter subtle bugs when multiple threads read and write a shared variable. Without proper visibility guarantees, one thread may never see updates made by another, leading to infinite loops or stale data.

## Learning aim
Understand how the `volatile` keyword guarantees visibility of changes across threads and learn to apply it safely in simple concurrent scenarios.

## Fundamentals
- `volatile` can only be applied to instance fields.
- Reads and writes of a `volatile` variable go directly to main memory.
- It prevents the JVM from caching the variable in a thread‑local cache.
- It does **not** provide atomicity for compound actions (e.g., `x++`).

## Mental model
```
Thread A writes volatile flag -> main memory
          |
          v
Thread B reads volatile flag <- main memory
```
Input → **volatile write** → Result visible to all threads.

## How the code works
`Main` contains a `volatile boolean running` flag shared between two threads. One thread (`worker`) runs a loop until the flag becomes `true`. The other thread (`setter`) sleeps briefly and then sets the flag. Because the flag is volatile, the worker thread sees the change and exits the loop promptly.

## Code map
- Implementation: `src/Main.java`
- Tests: `tests/ExampleTest.java`

## Evidence and sources
- Roadmap syllabus topic: https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/volatile-keyword@U4Wx3MH3LgJLa0n9Ne0Br.md – explains the visibility guarantees of `volatile`.

## Video storyboard
### Scene 1
**Narration:** "When two threads share a plain boolean, one may never notice the other's update."
**Visual:** Two side‑by‑side thread diagrams with a normal `boolean` field.
**Code moment:** `private boolean running = false;`

### Scene 2
**Narration:** "Marking the field as `volatile` forces each read to fetch the latest value from main memory."
**Visual:** Highlight the `volatile` keyword and a memory arrow.
**Code moment:** `private volatile boolean running = false;`

### Scene 3
**Narration:** "Now the worker thread stops as soon as the setter flips the flag."
**Visual:** Animation of the worker thread exiting the loop.
**Code moment:** `while (!running) {}`

## Requirements
- Java 21 (or any recent JDK)
- No external libraries

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
Expected output (order may vary):
```
Worker started
Setter toggling flag
Worker detected flag change, exiting.
```

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
Expected output:
```
All tests passed!
```

## Expected result
The program terminates cleanly, demonstrating that the worker thread observed the volatile write without busy‑waiting indefinitely.

## Try changing it
- Remove `volatile` and observe the worker sometimes never exits.
- Change the flag type to `int` and experiment with atomicity.
- Use `AtomicBoolean` for compound actions.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/volatile-keyword@U4Wx3MH3LgJLa0n9Ne0Br.md)
