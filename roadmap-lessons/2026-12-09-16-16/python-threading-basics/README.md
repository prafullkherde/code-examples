# Threading Basics

## Learning aim
Understand how to create and start threads using Python's standard `threading` module, synchronize their execution, and collect results.

## Fundamentals
- The **GIL** (Global Interpreter Lock) means threads cannot execute Python bytecode in true parallel on multiple cores, but they are excellent for I/O‑bound tasks.
- `threading.Thread` represents a single thread of control.
- Use `thread.start()` to begin execution and `thread.join()` to wait for completion.
- To retrieve results from threads, share a mutable container (e.g., a list) or use `queue.Queue`.

## How the code works
`src/example.py` defines a helper function `worker` that sleeps for a short time and records its identifier. `run_threads` creates a configurable number of threads, starts them, waits for them to finish, and returns the list of identifiers in the order they completed.

## Requirements
- Python **3.12** (or any 3.x version).
- Only the Python standard library; no external packages.

## Run the example
```bash
python src/example.py
```
You should see output similar to:
```
Thread 0 finished
Thread 1 finished
Thread 2 finished
All threads completed: [0, 1, 2]
```
(The order may vary because threads finish independently.)

## Run the tests
```bash
python -m unittest discover -s tests -v
```
All tests should pass.

## Expected result
The script prints each thread’s completion message and finally prints the list of identifiers returned by `run_threads`. The unit tests verify that the function returns the correct number of results and that each identifier is present exactly once.

## Try changing it
- Adjust the `num_threads` argument in `run_threads` to see how many threads are created.
- Increase the `sleep_time` inside `worker` to make the threads take longer.
- Replace the shared list with a `queue.Queue` to explore thread‑safe communication.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/threading@UIx0XYaOgXXlYbbQtjiPq.md)
