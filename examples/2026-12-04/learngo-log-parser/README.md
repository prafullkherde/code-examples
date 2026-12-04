# Learning aim

Teach beginners how to parse structured text input (a simple log file) with Go's standard library, practicing input scanning, error handling, and data aggregation.

## Fundamentals

- **Reading from stdin** – `os.Stdin` supplies piped input to the scanner.
- **Splitting strings** – `strings.Fields` separates each line into fields.
- **Maps** – A Go map collects visit counts by domain.
- **Error handling** – Malformed lines and invalid counts return line-numbered errors.
- **Formatting output** – `fmt.Fprintf` aligns columns, and `sort.Strings` makes row order stable.

## How the code works

1. The program scans standard input one line at a time; blank lines are ignored.
2. Each non-empty line must contain a domain and a non-negative integer visit count separated by whitespace. Zero is accepted.
3. A line with the wrong number of fields, a non-integer count, or a negative count returns a line-numbered error. Input read errors are also reported.
4. Valid entries are aggregated in a `map[string]int`, so repeated domains are added together.
5. After input is parsed, domains are printed in alphabetical order with their visit totals and a grand total.

## Folder structure

```text
learngo-log-parser/
├── README.md
├── go.mod
├── main.go
└── main_test.go
```

## Requirements

- Go 1.22 or newer (standard library only).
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
go run . < log.txt
```

## Run the tests

```bash
go test ./...
```

## Expected result

Running the example with the provided `log.txt` prints:

```
DOMAIN                             VISITS
---------------------------------------------
blog.golang.org                    30
golang.org                         10
learngoprogramming.com             20
TOTAL                              60
```

The tests cover aggregation, blank lines, malformed input, invalid and negative counts, input errors, and deterministic output. A successful test run ends with:

```
ok  example.com/learngo-log-parser 0.003s
```

The test duration varies by machine.

## Try changing it

- Modify the input format (e.g., use a comma separator) and adapt the parser.
- Decide whether duplicate domain entries should be aggregated or rejected.
- Introduce a command‑line flag to output JSON instead of a table.

---

**Upstream repository**: https://github.com/inancgumus/learngo (Go examples)

**Selected upstream folder**: https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser

The implementation here is an original Go teaching version and does **not** copy the upstream source code.

## Phase 1 source references
- Repository: [inancgumus/learngo](https://github.com/inancgumus/learngo)
- Selected source folder: [`23-input-scanning/exercises/06-log-parser`](https://github.com/inancgumus/learngo/tree/master/23-input-scanning/exercises/06-log-parser)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
