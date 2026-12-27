## Problem to solve
Explain how to build deterministic prompts while respecting a context window and ensuring each message follows a required schema.

## Mental model
Think of the prompt as a list of messages that must fit inside a token budget. Each message is a dict with `role` and `content`. The builder validates the shape and stops when the budget would be exceeded.

## Code map
- **src/example.py** – public `build_prompt` and demo.
- **tests/test_example.py** – unit tests using `unittest`.

## Run
```bash
python -m src.example
``` 
Runs the demo.

## Validation
```bash
python -m unittest discover -s tests
``` 
All tests must pass.

## Trade-offs
- Simple token count (`len(content)`) is a proxy, not exact tokenisation.
- Manual schema check avoids extra dependencies but is less expressive.
- Raises `ValueError` for both schema and budget errors – callers must inspect the message.

## Limitations
- No real tokenisation, so budget is approximate.
- Only supports the minimal schema required for the lesson.
- No support for system messages or other metadata.

## Video storyboard
### Scene 1
**Narration:** "We need a way to assemble a prompt that never exceeds the model's context window."
**Visual:** Diagram of a list of message bubbles filling a container labeled *max tokens*.
**Code moment:** `def build_prompt(messages, max_tokens):`
### Scene 2
**Narration:** "Each message must have a role and content – a tiny schema we enforce ourselves."
**Visual:** Highlight of a dict with `role` and `content` keys.
**Code moment:** `if not isinstance(msg, dict) or 'role' not in msg or 'content' not in msg:`
### Scene 3
**Narration:** "We add messages until adding another would overflow the budget, then raise an error."
**Visual:** Counter ticking up and stopping at the limit.
**Code moment:** `if used + len(msg['content']) > max_tokens: raise ValueError('budget exceeded')`
