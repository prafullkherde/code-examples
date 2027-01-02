Problem
A developer needs to illustrate transformer inference boundaries without pulling in heavy models.

Context
The team works in an environment without internet or GPU access, so only pure Python fixtures can be used.

Decision
Create a tiny tokenizer fixture and a deterministic “model” that reverses token IDs. This keeps the lesson self‑contained and deterministic.

Implementation
`src/example.py` provides `process` which tokenizes, runs the toy model, and detokenizes. An `if __name__ == '__main__'` block prints a JSON example.

Validation
Unit tests in `tests.py` confirm correct handling of known words, unknown words, and type errors. Running the demo shows the full pipeline.

Trade-offs
The example is easy to understand but omits real complexities like sub‑word tokenization, attention masks, and probabilistic generation.

Limitations
Only whitespace tokenization, fixed vocabulary, and a reversible model; not suitable for production inference.
