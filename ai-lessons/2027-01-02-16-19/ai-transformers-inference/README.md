## Problem to solve
Explain how tokenization, model inputs, and generated outputs interact, and illustrate provenance of model versions without relying on external services.

## Mental model
A tokenizer converts text to integer IDs; the model consumes those IDs and produces new IDs which are detokenized back to text. The contract between tokenizer and model must be clear.

## Code map
- `src/example.py` – public function `process(prompt: str) -> dict`
- `tests.py` – unit tests for valid/invalid inputs
- `case_study.md` – narrative of applying the lesson

## Run
```bash
python -m src.example
```

## Validation
Run `python -m unittest tests.py` – all tests should pass.

## Trade-offs
Using a static fixture keeps the lesson self‑contained but cannot cover all real‑world tokenization edge cases.

## Limitations
Only demonstrates a toy tokenizer; real models have sub‑word tokenization, padding, attention masks, etc.

## Video storyboard
### Scene 1
**Narration:** "We start with a plain sentence and show how a tokenizer turns it into IDs."
**Visual:** Diagram of text → tokenizer → list of numbers.
**Code moment:** `process("hello world")` prints token IDs.
### Scene 2
**Narration:** "The model receives the IDs and generates new IDs, here we simply reverse them."
**Visual:** Arrow from IDs to new IDs.
**Code moment:** Generated IDs displayed.
### Scene 3
**Narration:** "Finally, the IDs are detokenized back to text, completing the inference loop."
**Visual:** Numbers → detokenizer → text.
**Code moment:** Final output shown.
