Problem
The learner needs a concrete example of how to enforce a prompt schema and stay inside a model's context window.

Context
Prompt‑engineering tools often concatenate user, system, and assistant messages. Exceeding the context window causes runtime errors. Existing libraries either rely on heavy tokenizers or external validation schemas.

Decision
Implement a tiny, pure‑standard‑library helper that:
1. Validates each message dict contains ``role`` and ``content``.
2. Approximates token usage with ``len(content)``.
3. Stops before the budget is exceeded, raising ``ValueError``.

Implementation
See **src/example.py** – the public ``build_prompt`` function performs schema checks via ``_validate_message`` and tracks used tokens. The demo in ``__main__`` shows successful building and error handling.

Validation
Unit tests in **tests/test_example.py** cover:
* Successful prompt creation within budget.
* Raising on budget overflow.
* Raising on malformed messages.
All tests pass with ``python -m unittest discover``.

Trade-offs
* Token count is approximated with character length, which is faster but less accurate than a true tokenizer.
* Manual schema validation avoids extra dependencies but cannot express complex constraints.
* Using a single ``ValueError`` type simplifies handling but requires message inspection for specific failure reasons.

Limitations
* No support for nuanced tokenisation or multi‑modal messages.
* Only string ``role`` and ``content`` are allowed; additional metadata is ignored.
* The budget check is linear and does not consider token‑level compression techniques.
