# Multi‑Source MCP Client Demo

## Learning aim
Teach how a **Multi‑Source MCP (Model Context Protocol) client** can discover tools from multiple MCP servers, register them under unique names, and invoke them safely.  The example shows the core pattern without any real network or external MCP servers.

## Fundamentals
- **MCP server** – exposes a set of *tools* (functions) that can be called via a simple request/response protocol.
- **MCP client** – connects to a server, asks for the list of tools, and registers them locally.
- **Multi‑source** – when more than one server is used, tool names are prefixed with the server name (`{server}.{tool}`) to avoid naming collisions.
- **Error handling** – the client validates the tool name format and reports missing servers or tools.

The implementation below follows these ideas using plain Python objects, making it easy to understand and test.

## How the code works
1. `MockMCPServer` mimics a real MCP server. It stores a mapping of tool names to callables and provides a `list_tools` method.
2. `MCPClient` represents a client for a single server. `connect()` registers the server’s tools with a shared `ToolRegistry`.
3. `ToolRegistry` holds all discovered tools, keyed by the prefixed name (`{server}.{tool}`).
4. `call_tool(full_name, **kwargs)` looks up the prefixed tool in the registry, validates the name, and executes the underlying function, returning its result or raising a clear `MCPError`.
5. The demo in `example.py` creates two mock servers ("gmail" and "filesystem"), registers them, and calls a couple of tools.

## Folder structure
```
.
├─ README.md               # lesson description (this file)
├─ src/
│   └─ example.py          # minimal multi‑source MCP client implementation
└─ tests/
    ├─ __init__.py        # makes the folder a package
    └─ test_example.py    # unit tests using unittest
```

## Requirements
- Python 3.11 or newer
- No external libraries; only the standard library is used.

## Run the example
```bash
python -m src.example
```
The script will print the discovery of tools from both mock servers and the results of a few sample calls.

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Expected result
When running the example you will see output similar to:
```
Connecting to server 'gmail'...
Discovered tools: ['send_email', 'search_emails']
Connecting to server 'filesystem'...
Discovered tools: ['write_file', 'read_file']
Calling gmail.send_email -> Email sent to alice@example.com
Calling filesystem.read_file -> File content: Hello World
```
The unit tests verify that:
- Valid prefixed tool names succeed.
- An unknown server name raises `MCPError`.
- A malformed tool name (missing a dot) raises `MCPError`.

## Try changing it
- Add a new mock server with additional tools and observe the prefixed registration.
- Modify a tool to raise an exception and see how `call_tool` propagates the error as `MCPError`.
- Remove the prefixing logic and notice the name‑collision problem when two servers expose a tool with the same name.

---
**Upstream repository:** https://github.com/bojieli/ai-agent-book
**Selected folder:** https://github.com/bojieli/ai-agent-book/tree/main/chapter9/browser-use-rpa/browser-use/examples/mcp

The code here is a distilled teaching version of the multi‑MCP‑server pattern demonstrated in the upstream examples, but it runs completely offline and is safe for beginners.

## Phase 1 source references
- Repository: [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book)
- Selected source folder: [`chapter9/browser-use-rpa/browser-use/examples/mcp`](https://github.com/bojieli/ai-agent-book/tree/main/chapter9/browser-use-rpa/browser-use/examples/mcp)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
