# Learning aim

Teach beginners how to parse structured text input (a simple log file) using Python's standard library, reinforcing concepts of input scanning, error handling, and aggregating data.

## Fundamentals

- **Reading from stdin** – `sys.stdin` provides a file‑like object for piped input.
- **Splitting strings** – `str.split()` separates a line into fields.
- **Maps / dictionaries** – Collect counts per domain.
- **Error handling** – Detect malformed lines and report the line number.
- **Formatting output** – Align columns with `str.ljust` / f‑strings.

## How the code works

1. The script reads each line from standard input.
2. Each line is expected to contain a domain and a positive integer visit count separated by whitespace.
3. The line is split; if the split does not yield exactly two parts, or the count is not a non‑negative integer, the program prints an error message of the form `wrong input: <problem> (line #N)` and exits with a non‑zero status.
4. Valid entries are aggregated in a dictionary `visits[domain]`.
5. After processing all lines, the domains are printed in alphabetical order together with their total visits, followed by a line showing the grand total.

## Folder structure

```
lesson-
│   README.md               # this file
│
└───src
│   │   example.py          # the log‑parser implementation
│
└───tests
    │   __init__.py         # makes the folder a package
    │   test_example.py     # unit tests for the parser
```

## Requirements

- Python 3.11 or newer (standard library only).
- No external services, API keys, or network access are required.

## Run the example

```bash
# Save a sample log to a file (log.txt)
cat > log.txt <<'EOF'
blog.golang.org 30
golang.org 10
learngoprogramming.com 20
EOF

# Pipe it into the program
python -m src.example < log.txt
```

## Run the tests

```bash
python -m unittest discover -s tests
```

## Expected result

Running the example with the provided `log.txt` prints:

```
DOMAIN                             VISITS
---------------------------------------------
blog.golang.org                        30
golang.org                             10
learngoprogramming.com                 20
TOTAL                                  60
```

Running the tests should report all tests passing:

```
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s
OK
```

## Try changing it

- Modify the input format (e.g., use a comma separator) and adapt the parser.
- Add support for duplicate domain entries and verify the aggregation.
- Introduce a command‑line flag to output JSON instead of a table.

---

**Upstream repository**: https://github.com/inancgumus/learngo (Go examples)

**Selected upstream folder**: https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser

The implementation here is a fresh Python version created for teaching purposes and does **not** copy the upstream Go source code.

## Phase 1 source references
- Repository: [inancgumus/learngo](https://github.com/inancgumus/learngo)
- Selected source folder: [`23-input-scanning/exercises/06-log-parser`](https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
