"""A small, allowlisted Groq tool-calling loop."""

import json
import os
import urllib.error
from urllib.request import Request, urlopen


API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"
MAX_TOOL_ROUNDS = 4
BOOKS = {
    "dune": {"title": "Dune", "author": "Frank Herbert", "year": 1965},
    "the hobbit": {"title": "The Hobbit", "author": "J. R. R. Tolkien", "year": 1937},
}
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_book",
            "description": "Look up a book's author and publication year.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "The book title."}
                },
                "required": ["title"],
                "additionalProperties": False,
            },
        },
    }
]


def lookup_book(title):
    """Look up one title in the local demonstration catalogue."""
    if not isinstance(title, str) or not title.strip():
        return {"status": "invalid_input", "message": "title must be a non-empty string"}
    book = BOOKS.get(title.strip().casefold())
    if book is None:
        return {"status": "not_found", "title": title}
    return {"status": "found", **book}


def dispatch_tool(name, arguments):
    """Run only a known tool and convert bad model arguments to tool results."""
    if name != "lookup_book":
        return {"status": "tool_error", "message": f"Unknown tool: {name}"}
    if not isinstance(arguments, dict) or set(arguments) != {"title"}:
        return {
            "status": "tool_error",
            "message": "lookup_book requires exactly one string argument: title",
        }
    if not isinstance(arguments["title"], str):
        return {"status": "tool_error", "message": "title must be a string"}
    return lookup_book(arguments["title"])


def _post_chat_completion(api_key, model, messages):
    body = json.dumps({
        "model": model,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto",
        "max_tokens": 1200,
        "reasoning_effort": "low",
    }).encode("utf-8")
    request = Request(
        API_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=60) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"Groq returned HTTP {error.code}") from error
    try:
        return payload["choices"][0]["message"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError("Groq response did not contain an assistant message") from error


def ask_agent(question, api_key, model=MODEL):
    """Ask the model a question and fulfill its allowed local tool calls."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question must not be empty")
    messages = [
        {
            "role": "system",
            "content": (
                "Answer the user's book questions using the lookup_book tool "
                "when it is useful. If the catalogue has no answer, say so."
            ),
        },
        {"role": "user", "content": question},
    ]

    for _ in range(MAX_TOOL_ROUNDS):
        assistant = _post_chat_completion(api_key, model, messages)
        tool_calls = assistant.get("tool_calls") or []
        messages.append(assistant)
        if not tool_calls:
            content = assistant.get("content")
            if not isinstance(content, str) or not content.strip():
                raise ValueError("Groq returned an empty final answer")
            return content

        for tool_call in tool_calls:
            function = tool_call.get("function", {})
            try:
                arguments = json.loads(function.get("arguments", "{}"))
            except json.JSONDecodeError:
                arguments = None
            result = dispatch_tool(function.get("name", ""), arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.get("id", ""),
                "content": json.dumps(result),
            })
    raise RuntimeError(f"Model exceeded the {MAX_TOOL_ROUNDS}-round tool limit")


def main():
    api_key = os.environ.get("GROQ_API_KEY_FOR_AUTO_EMAIL")
    if not api_key:
        raise SystemExit("Set GROQ_API_KEY_FOR_AUTO_EMAIL to call the Groq API.")
    question = input("Ask a book question: ")
    print(ask_agent(question, api_key))


if __name__ == "__main__":
    main()
