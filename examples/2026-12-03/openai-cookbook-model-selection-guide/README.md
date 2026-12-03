# Tool calling: connect a model response to a safe local function

## Learning aim

This lesson studies the tool-calling pattern from the selected
[Model Selection Guide example](https://github.com/openai/openai-cookbook/tree/main/examples/partners/model_selection_guide).
The small implementation sends a question to a chat model, lets the model
request an allowed function, runs that function locally, and sends the result
back so the model can answer.

The upstream folder demonstrates model/tool orchestration and mock
domain-specific tools. The report found no tests in that folder, so this
standalone lesson includes small offline tests for its own implementation.
This is original teaching code informed by the linked concept; it does not
copy the upstream files.

## Fundamentals

A language model does not directly run a Python function. Instead, it returns
a structured request containing a tool name and JSON arguments. The
application:

1. Advertises available tools and their input shapes to the model.
2. Receives the model's requested tool name and arguments.
3. Checks the name against a local allowlist and validates the arguments.
4. Calls the local function and serializes its result.
5. Sends that result back to the model in a tool message.
6. Repeats until the model produces a normal answer.

The application stays in control of which functions can run. This example has
one harmless local lookup function and a four-round limit; it does not allow
the model to execute arbitrary code or access the network through a tool.

## How the code works

`src/example.py` contains both the tool and the orchestration loop.
`lookup_book` searches a tiny in-memory catalogue. `dispatch_tool` is the
allowlist boundary: it rejects unknown names and invalid JSON arguments.
`ask_agent` sends the tool schema to Groq, handles any tool-call requests,
appends their results to the conversation, and returns the final text answer.

The loop is bounded to prevent an unexpected model response from calling tools
forever. API failures are surfaced rather than silently turned into a
success-shaped answer.

## Folder structure

```text
openai-cookbook-model-selection-guide/
├── README.md
├── source.json
├── src/
│   └── example.py
└── tests/
    ├── __init__.py
    └── test_tool_agent.py
```

## Requirements

- Python 3.11 or newer.
- A Groq API key to run the live model interaction.
- No third-party Python packages.

Set the environment variable used by the linked Groq integration before
running the live example:

```bash
export GROQ_API_KEY_FOR_AUTO_EMAIL="your-groq-api-key"
```

## Run the example

From this example's directory:

```bash
python src/example.py
```

Enter a question such as `Who wrote Dune?` or `What year was Dune published?`.
The model may request `lookup_book`; the local function returns the matching
author and year, which the model can use to form its answer.

## Run the tests

The tests mock the HTTP responses, so they make no network calls and need no
API key:

```bash
python -m unittest discover -s tests -v
```

They cover a successful tool dispatch, unknown or invalid tool arguments, and
the complete request → tool result → final response cycle.

## Expected result

For a question about Dune, the model can request the local lookup and then
respond with the catalogue's author (Frank Herbert) or year (1965). The exact
wording is model-generated and can vary.

## Try changing it

- Add a second harmless local tool and its JSON schema.
- Ask a question about an item that is not in the catalogue and inspect the
  structured not-found result.
- Change `MAX_TOOL_ROUNDS` and observe how the loop limit affects the
  interaction.
- Read the tests while changing the dispatcher to see how allowlisting and
  argument validation affect behavior.

## Source and attribution

Discovery source: [openai/openai-cookbook](https://github.com/openai/openai-cookbook),
selected folder [`examples/partners/model_selection_guide`](https://github.com/openai/openai-cookbook/tree/main/examples/partners/model_selection_guide).
The finder identified `agent_utils.py` and `tools.py` as the implementation
files and reported that the folder had no test file. Consult the upstream
repository's license for its own materials. This lesson is newly written and
does not include copied upstream source.
