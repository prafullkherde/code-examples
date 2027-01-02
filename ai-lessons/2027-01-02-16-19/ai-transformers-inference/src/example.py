import json

# Simple static tokenizer fixture
_TOKENIZER_FIXTURE = {
    "hello": 1,
    "world": 2,
    "!": 3,
    "<unk>": 0,
}

# Reverse lookup for detokenization
_ID_TO_TOKEN = {v: k for k, v in _TOKENIZER_FIXTURE.items()}

def _tokenize(text: str) -> list[int]:
    """Convert whitespace‑separated words to token IDs.
    Unknown words map to <unk> (0).
    """
    return [_TOKENIZER_FIXTURE.get(tok, 0) for tok in text.split()]

def _detokenize(ids: list[int]) -> str:
    """Convert token IDs back to a string, joining with spaces."""
    return " ".join(_ID_TO_TOKEN.get(i, "<unk>") for i in ids)

def _model_generate(input_ids: list[int]) -> list[int]:
    """Toy model: returns the input IDs reversed.
    In real inference this would be a neural network producing new IDs.
    """
    return list(reversed(input_ids))

def process(prompt: str) -> dict:
    """Public API.
    Takes a raw prompt, tokenizes it, runs the toy model, detokenizes the result.
    Returns a dict with the intermediate and final values.
    """
    if not isinstance(prompt, str):
        raise TypeError("prompt must be a string")
    tokens = _tokenize(prompt)
    generated_ids = _model_generate(tokens)
    generated_text = _detokenize(generated_ids)
    return {
        "prompt": prompt,
        "input_ids": tokens,
        "generated_ids": generated_ids,
        "output": generated_text,
    }

if __name__ == "__main__":
    example = "hello world !"
    result = process(example)
    print(json.dumps(result, indent=2))
