# URL domain extraction

Learning aim
============
Teach beginners how to **extract the domain name from a URL** and return it in a structured Python dictionary. This demonstrates basic string manipulation, use of the standard library's `urllib.parse`, and simple error handling.

Fundamentals
============
* `urllib.parse.urlparse` splits a URL into scheme, network location, path,
  and other components.
* The network location (`netloc`) contains the hostname and may include a
  port; it is distinct from the URL path.
* Validation rejects inputs without a network location rather than returning
  an empty domain.
* A dictionary provides a small structured result containing both the
  original URL and extracted domain.

How the code works
==================
The module `src/example.py` provides a single public function `extract_domain(url: str) -> dict`.
1. It receives a string that should represent a URL.
2. Using `urlparse` it extracts the network location (`netloc`).
3. If the netloc is empty, the function raises a `ValueError` because the input is not a valid URL.
4. On success it returns a dictionary with two keys:
   * ``original`` – the original URL string supplied by the caller.
   * ``domain``   – the extracted domain (netloc) in lower‑case.

Folder structure
================
```
project_root/
├─ src/
│  └─ example.py          # implementation
├─ tests/
│  ├─ __init__.py        # makes the folder a package
│  └─ test_example.py    # unit tests
└─ README.md              # this file
```

Requirements
============
* Python 3.11 or newer
* No third‑party packages – only the Python standard library is used.

Run the example
===============
```bash
# From the project root
python - <<PY
from src.example import extract_domain
print(extract_domain('https://docs.python.org/3/library/urllib.parse.html'))
PY
```
Expected output (formatted by `print`):
```
{'original': 'https://docs.python.org/3/library/urllib.parse.html', 'domain': 'docs.python.org'}
```

Run the tests
==============
```bash
python -m unittest discover -s tests
```
All tests should pass.

Expected result
===============
* Valid URLs return a dictionary with the correct domain.
* Invalid URLs raise a `ValueError`, which the test suite verifies.

Try changing it
================
* Modify `extract_domain` to also return the URL scheme (e.g., ``https``).
* Add support for URLs that omit the scheme by prefixing ``http://`` before parsing.
* Write additional tests for URLs containing ports (e.g., ``example.com:8080``).

Upstream reference
===================
The original example comes from the Firecrawl repository, which shows a complex multi‑agent workflow for web extraction:
* Repository: https://github.com/firecrawl/firecrawl
* Selected example: https://github.com/firecrawl/firecrawl/tree/main/examples/openai_swarm_firecrawl_web_extractor

Our teaching implementation is **independent** of that code – it only illustrates the basic idea of turning a URL into a structured response without external services or API keys.

## Phase 1 source references
- Repository: [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- Selected source folder: [`examples/openai_swarm_firecrawl_web_extractor`](https://github.com/firecrawl/firecrawl/tree/main/examples/openai_swarm_firecrawl_web_extractor)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
