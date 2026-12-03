import json
import unittest
from unittest import mock

from src import example


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self):
        return self.payload


def completion(message):
    return {"choices": [{"message": message}]}


class ToolDispatchTests(unittest.TestCase):
    def test_lookup_returns_known_book(self):
        self.assertEqual(
            example.dispatch_tool("lookup_book", {"title": "Dune"}),
            {
                "status": "found",
                "title": "Dune",
                "author": "Frank Herbert",
                "year": 1965,
            },
        )

    def test_unknown_tool_and_invalid_arguments_are_rejected(self):
        self.assertEqual(
            example.dispatch_tool("run_shell", {}),
            {"status": "tool_error", "message": "Unknown tool: run_shell"},
        )
        self.assertEqual(
            example.dispatch_tool("lookup_book", {"title": "Dune", "extra": True})[
                "status"
            ],
            "tool_error",
        )
        self.assertEqual(
            example.dispatch_tool("lookup_book", {"title": 42})["status"],
            "tool_error",
        )


class ToolCallingLoopTests(unittest.TestCase):
    @mock.patch("src.example.urlopen")
    def test_model_tool_request_is_fulfilled_before_final_answer(self, urlopen):
        urlopen.side_effect = [
            FakeResponse(completion({
                "role": "assistant",
                "content": None,
                "tool_calls": [{
                    "id": "call-1",
                    "type": "function",
                    "function": {
                        "name": "lookup_book",
                        "arguments": '{"title": "Dune"}',
                    },
                }],
            })),
            FakeResponse(completion({
                "role": "assistant",
                "content": "Dune was written by Frank Herbert.",
            })),
        ]

        answer = example.ask_agent("Who wrote Dune?", "test-key")

        self.assertEqual(answer, "Dune was written by Frank Herbert.")
        self.assertEqual(urlopen.call_count, 2)
        second_request = urlopen.call_args_list[1].args[0]
        second_messages = json.loads(second_request.data)["messages"]
        tool_result = json.loads(second_messages[-1]["content"])
        self.assertEqual(tool_result["author"], "Frank Herbert")

    @mock.patch("src.example.urlopen")
    def test_empty_question_is_rejected_without_an_api_call(self, urlopen):
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            example.ask_agent("  ", "test-key")
        urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
