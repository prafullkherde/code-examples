# Learning aim

Learn how to parse structured text input, aggregate data using a dictionary, and handle malformed input gracefully. This lesson implements a simple **log parser** in Python, mirroring the Go exercise from the *learngo* repository.

---

## Fundamentals

* **Reading from stdin** – the program processes a stream of lines supplied via standard input.
* **String splitting** – each line is expected to contain a domain name and an integer visit count separated by whitespace.
* **Dictionary aggregation** – we sum the visits per domain.
* **Error handling** – if a line cannot be parsed (wrong number of fields, non‑numeric or negative count), the program reports the line number and aborts.
* **Reporting** – after successful parsing we print a table with the domain, its total visits, and a final total line.

---

## How the code works

1. `parse_log(stream)` reads the supplied text stream line‑by‑line.
2. For each line it:
   * Strips whitespace and skips empty lines.
   * Splits the line into two parts. Anything else triggers a `ValueError` with a clear message.
   * Converts the second part to an integer and checks that it is non‑negative.
   * Updates a `defaultdict(int)` that stores the accumulated visits per domain.
3. When the whole input is processed, `format_report(data)` builds the textual table:
   * Columns are aligned to the longest domain name.
   * A separator line separates the header from the data.
   * A final `TOTAL` line sums all visits.
4. The `main()` function wires everything together, printing the report or the error message.

---

## Folder structure

```
.
├─ README.md          # this documentation
├─ src
│   └─ example.py     # log‑parser implementation
└─ tests
    ├─ __init__.py    # makes the folder a package
    └─ test_example.py# unit tests for the parser
```

---

## Requirements

* Python 3.11 or newer
* No external libraries – only the Python standard library is used.
* No API keys, network access, or files other than those in this repository.

---

## Run the example

```bash
# From the repository root
python -m src.example < examples/log.txt
```

Replace `examples/log.txt` with any file containing lines of the form `domain visits`.

---

## Run the tests

```bash
python -m unittest discover -s tests
```

All tests should pass.

---

## Expected result

For a valid input like:

```
blog.golang.org 30
golang.org 10
learngoprogramming.com 20
```

the program prints:

```
DOMAIN                     VISITS
-----------------------------------
blog.golang.org                 30
golang.org                      10
learngoprogramming.com          20
TOTAL                           60
```

If an invalid line is encountered, e.g. `golang.org` (missing count) on line 3, the output is:

```
wrong input: [golang.org] (line #3)
```

---

## Try changing it

* Modify the separator line style.
* Add support for comments – lines starting with `#` are ignored.
* Extend the parser to accept CSV input (comma‑separated values).

---

## Upstream reference

* Original Go exercise: https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser
* This repository provides a **new teaching implementation** in Python, independent from the upstream code.

## Phase 1 source references
- Repository: [inancgumus/learngo](https://github.com/inancgumus/learngo)
- Selected source folder: [`23-input-scanning/exercises/06-log-parser`](https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
