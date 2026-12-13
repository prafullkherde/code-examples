import unittest
from src.example import MCPClient, MockMCPServer, MCPError, _registry

class TestMultiSourceMCP(unittest.TestCase):
    def setUp(self):
        # Ensure a clean registry for each test.
        _registry.clear()
        # Simple servers for testing.
        self.gmail = MockMCPServer(
            "gmail",
            {
                "send_email": lambda args: f"sent:{args.get('to')}",
                "search": lambda args: ["e1", "e2"],
            },
        )
        self.fs = MockMCPServer(
            "filesystem",
            {
                "read_file": lambda args: "data" if args.get('path') == "a.txt" else "",
            },
        )
        self.gmail_client = MCPClient(self.gmail)
        self.fs_client = MCPClient(self.fs)
        self.gmail_client.connect()
        self.fs_client.connect()

    def test_successful_calls(self):
        result = self.gmail_client.call_tool("gmail.send_email", to="bob@example.com")
        self.assertEqual(result, "sent:bob@example.com")
        result2 = self.fs_client.call_tool("filesystem.read_file", path="a.txt")
        self.assertEqual(result2, "data")

    def test_invalid_tool_name_format(self):
        with self.assertRaises(MCPError) as cm:
            self.gmail_client.call_tool("invalidformat", to="x")
        self.assertIn("Invalid tool name format", str(cm.exception))

    def test_unknown_tool(self):
        with self.assertRaises(MCPError) as cm:
            self.gmail_client.call_tool("gmail.unknown_tool", foo="bar")
        self.assertIn("Tool 'gmail.unknown_tool' not found", str(cm.exception))

    def test_missing_server_prefix(self):
        # The client checks format first, so we get the format error before
        # checking existence of a server.
        with self.assertRaises(MCPError):
            self.gmail_client.call_tool("send_email", to="x")

if __name__ == "__main__":
    unittest.main()
