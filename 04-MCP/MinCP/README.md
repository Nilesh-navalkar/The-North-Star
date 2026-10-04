# MCP starter: an org handbook server

A small, complete [Model Context Protocol](https://modelcontextprotocol.io) server to copy and extend.
It shows all three MCP building blocks, both transports, basic auth, tests and a container.

| Building block | Who triggers it | In this repo |
|---|---|---|
| **Tools** | The model decides to call them | `list_docs`, `search_docs`, `read_doc`, `create_ticket`, `list_tickets` |
| **Resources** | The user or app attaches them as context | `docs://{name}` |
| **Prompts** | The user picks a template | `summarize_doc` |

```
server.py        Creates the server, picks stdio or HTTP
auth.py          Bearer-token middleware for HTTP (placeholder for real SSO)
tools/           One module per tool group; docs.py is read-only, tickets.py has a side effect
docs/            Sample content (fictional company policies)
client_demo.py   ~20-line client: connect, list tools, call one
tests/           Unit tests + a check that everything is registered
```

## Try it

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env

pytest                                   # tests
python client_demo.py "parental leave"   # runs the server over stdio and calls a tool
```

Explore it interactively with the MCP Inspector (needs Node): `npx @modelcontextprotocol/inspector python server.py`

## Connect it to a client

A running server does nothing until a client is pointed at it. How you do that depends on the transport:

- **stdio:** the client launches the server itself, so you give it a launch command (use absolute paths).
- **HTTP:** you start the server yourself, so you give the client its URL.

### VS Code (GitHub Copilot agent mode)

Create `.vscode/mcp.json` in your project. For all workspaces, run **MCP: Open User Configuration** from the
Command Palette. For a guided setup, run **MCP: Add Server**. VS Code uses the key `servers` (not `mcpServers`)
and each entry needs a `type`.

**stdio** (VS Code launches the server):
```json
{
  "servers": {
    "org-handbook": {
      "type": "stdio",
      "command": "/abs/path/to/venv/bin/python",
      "args": ["/abs/path/to/server.py"]
    }
  }
}
```

**HTTP** (start it first with `python server.py --transport http` and keep that terminal open):
```json
{
  "servers": {
    "org-handbook": {
      "type": "http",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

**HTTP with `MCP_AUTH_TOKEN` set.** Have VS Code prompt for the token instead of writing it in the file, so the file is safe to commit:
```json
{
  "inputs": [
    { "type": "promptString", "id": "handbook-token", "description": "MCP auth token", "password": true }
  ],
  "servers": {
    "org-handbook": {
      "type": "http",
      "url": "http://127.0.0.1:8000/mcp",
      "headers": { "Authorization": "Bearer ${input:handbook-token}" }
    }
  }
}
```

## Add your own tool

1. Create `tools/hr_lookup.py`:
```python
from typing import Annotated
from pydantic import Field
from mcp.types import ToolAnnotations

def get_office_hours(city: Annotated[str, Field(description="City name, e.g. 'Pune'")]) -> str:
    """Return the opening hours of the office in a city. Use when asked when an office is open."""
    return call_your_internal_api(city)

def register(mcp):
    mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))(get_office_hours)
```
2. Add it to `MODULES` in `tools/__init__.py`.
3. Add a test in `tests/`.

## Guidance for taking this to production

- **Descriptions are the interface.** The model picks tools from their name, docstring and parameter descriptions. Write them for the model, and test with real prompts.
- **Authorise inside the tool.** The server acts with its own credentials. Don't assume the model or client has filtered anything, and treat tool arguments as untrusted input (see the path check in `read_doc`).
- **Confirm side effects.** Mark tools with `readOnlyHint` / `destructiveHint` so clients can ask for approval. These are hints, not security.
- **Return errors the model can act on.** Raise `ValueError("No document named 'x'. Call list_docs...")` instead of a stack trace.
- **Keep outputs small.** Tool results consume the model's context. Return snippets and let the model ask for more.
- **Secrets stay in env vars**, never in tool arguments or results.
- **HTTP needs real auth for more than a pilot.** The shared token in `auth.py` identifies nobody. Move to OAuth/SSO, put it behind TLS, and log who called what.
- **stdio servers must not print to stdout**; it carries the protocol. Use logging (stderr).
- **Host header errors (421)?** On a localhost bind FastMCP rejects unknown hostnames. Set `MCP_ALLOWED_HOSTS` to your public hostname.
- **Pin the SDK.** `requirements.txt` pins `mcp<2` because the SDK and spec are still evolving. Re-run the tests when you upgrade.

