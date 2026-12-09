# Plotly Dash – Introductory Lesson

## Learning aim
Learn the basic idea behind Plotly Dash and see a tiny, self‑contained Python example that mimics the structure of a Dash app without requiring any external dependencies.

## Fundamentals
Plotly Dash is a framework for building interactive web dashboards in pure Python. A typical Dash app consists of three parts:
1. **Layout** – the static description of the page (HTML components, graphs, controls).
2. **Callbacks** – Python functions that react to user interaction and update the layout.
3. **Server** – the WSGI server that serves the app.

Because the exercise must stay within the Python standard library, we will **simulate** these concepts with a simple script that prints the layout description and shows where callbacks would be placed.

## How the code works
`src/example.py` defines two functions:
- `build_layout()`: returns a string that represents the HTML layout of a dashboard.
- `run_app()`: prints the layout to the console and explains where the server would start in a real Dash application.

The `if __name__ == "__main__"` block calls `run_app()`, making the script executable with `python src/example.py`.

## Requirements
* Python 3.12 (or any recent 3.x version)
* No third‑party packages – only the standard library is used.

## Run the example
```bash
python src/example.py
```
You should see a textual representation of a Dash layout and a note about the missing server.

## Run the tests
```bash
python -m unittest discover -s tests -v
```
All tests must pass.

## Expected result
Running the script prints something like:
```
--- Dashboard Layout ---
<div>
  <h1>My First Dash‑Like App</h1>
  <p>Welcome to a simulated Dash layout.</p>
</div>

[NOTE] In a real Dash app this would be served by a Flask/Werkzeug server.
```
The test suite checks that `build_layout()` returns the expected string.

## Try changing it
- Modify the HTML string in `build_layout()` – add a list, a table, or another heading.
- Implement a dummy “callback” function that transforms some input and prints the result.
- Once you are comfortable, install `dash` (`pip install dash`) and replace the simulated functions with a real Dash app.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/plotly-dash@7zcpXN3krnS3tMRWVNIVe.md)
