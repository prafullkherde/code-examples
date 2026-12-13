"""Minimal multi‑source MCP client demo.

This module defines three small classes:
- :class:`MockMCPServer` – a stand‑in for a real MCP server. It holds a
  dictionary of tool names to callables and can list them.
- :class:`ToolRegistry` – a global registry that stores tools from all
  connected servers using a ``{server}.{tool}`` prefix.
- :class:`MCPClient` – connects to a :class:`MockMCPServer`, registers its
  tools in the shared registry, and provides :meth:`call_tool` to invoke a
  tool by its fully‑qualified name.

The implementation is intentionally simple: no networking, no async code,
and no external dependencies.  It demonstrates the core idea of *multiple
MCP servers* working together.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict


class MCPError(RuntimeError):
    """Raised for any problem interacting with the MCP client/registry."""


@dataclass
class Tool:
    """A tiny wrapper representing an MCP tool.

    Attributes
    ----------
    name: str
        The tool name as exposed by the server.
    func: Callable[[Dict[str, Any]], Any]
        Callable that implements the tool logic. It receives a dictionary of
        arguments and returns any JSON‑serialisable value.
    """

    name: str
    func: Callable[[Dict[str, Any]], Any]

    def call(self, args: Dict[str, Any]) -> Any:
        return self.func(args)


class MockMCPServer:
    """A lightweight mock of an MCP server.

    Parameters
    ----------
    server_name: str
        Identifier used when registering tools (e.g. ``"gmail"``).
    tools: Dict[str, Callable[[Dict[str, Any]], Any]]
        Mapping from tool name to implementation.
    """

    def __init__(self, server_name: str, tools: Dict[str, Callable[[Dict[str, Any]], Any]]):
        self.server_name = server_name
        self._tools = {name: Tool(name, func) for name, func in tools.items()}

    def list_tools(self) -> Dict[str, Tool]:
        """Return the dictionary of available tools."""
        return self._tools


class ToolRegistry:
    """Global registry for tools discovered from all MCP servers.

    The registry stores tools under a *prefixed* name ``{server}.{tool}`` to
    avoid collisions when different servers expose a tool with the same short
    name.
    """

    def __init__(self) -> None:
        self._registry: Dict[str, Tool] = {}

    def register(self, server_name: str, tools: Dict[str, Tool]) -> None:
        for name, tool in tools.items():
            prefixed = f"{server_name}.{name}"
            self._registry[prefixed] = tool

    def get(self, full_name: str) -> Tool:
        try:
            return self._registry[full_name]
        except KeyError as exc:
            raise MCPError(f"Tool '{full_name}' not found") from exc

    def clear(self) -> None:
        self._registry.clear()


# A single shared registry instance used by all clients in this demo.
_registry = ToolRegistry()


class MCPClient:
    """Client for a single mock MCP server.

    Usage
    -----
    >>> server = MockMCPServer('demo', {'echo': lambda args: args['msg']})
    >>> client = MCPClient(server)
    >>> client.connect()
    >>> client.call_tool('demo.echo', msg='hi')
    'hi'
    """

    def __init__(self, server: MockMCPServer):
        self.server = server
        self.connected = False

    def connect(self) -> None:
        """Discover tools from the server and register them globally.

        Raises
        ------
        MCPError
            If the client is already connected.
        """
        if self.connected:
            raise MCPError("Client already connected")
        tools = self.server.list_tools()
        _registry.register(self.server.server_name, tools)
        self.connected = True
        print(f"Connected to server '{self.server.server_name}'. Discovered {len(tools)} tools.")

    def disconnect(self) -> None:
        """Simple disconnect that only clears the ``connected`` flag.

        In a real implementation this would close sockets, etc.
        """
        self.connected = False
        # For the demo we keep the tools registered – they remain usable.

    def call_tool(self, full_name: str, **kwargs: Any) -> Any:
        """Invoke a tool by its fully‑qualified name.

        Parameters
        ----------
        full_name: str
            Must be of the form ``"{server}.{tool}"``.
        **kwargs:
            Arguments passed to the underlying tool callable.
        """
        if '.' not in full_name:
            raise MCPError("Invalid tool name format. Expected 'server.tool'")
        tool = _registry.get(full_name)
        return tool.call(kwargs)


def _demo():
    # Define two mock servers with simple behaviours.
    gmail_server = MockMCPServer(
        "gmail",
        {
            "send_email": lambda args: f"Email sent to {args.get('to')}",
            "search_emails": lambda args: [f"email-{i}" for i in range(1, 3)],
        },
    )

    fs_server = MockMCPServer(
        "filesystem",
        {
            "write_file": lambda args: f"Wrote {len(args.get('content', ''))} bytes to {args.get('path')}",
            "read_file": lambda args: "Hello World" if args.get('path') == "demo.txt" else "",
        },
    )

    # Connect both servers.
    gmail_client = MCPClient(gmail_server)
    fs_client = MCPClient(fs_server)
    gmail_client.connect()
    fs_client.connect()

    # Example calls.
    print(gmail_client.call_tool("gmail.send_email", to="alice@example.com"))
    print(fs_client.call_tool("filesystem.read_file", path="demo.txt"))


if __name__ == "__main__":
    _demo()
