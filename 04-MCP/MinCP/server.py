"""Org handbook MCP server.

  python server.py                     # stdio: a desktop client launches it as a subprocess
  python server.py --transport http    # streamable HTTP at http://127.0.0.1:8000/mcp

In stdio mode stdout IS the protocol channel: never print() to it. Log to stderr.
"""
import argparse
import os
import sys

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from tools import register_all

load_dotenv()

HOST = os.getenv("MCP_HOST", "127.0.0.1")
PORT = int(os.getenv("MCP_PORT", 8000))
LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1"}


def build_server() -> FastMCP:
    mcp = FastMCP(
        "org-handbook",
        # Shown to the client/model: say what this server is for and how to use it.
        instructions=(
            "Company handbook assistant. Use search_docs to find policies, read_doc for the full "
            "text, and create_ticket only after the user confirms the details."
        ),
        host=HOST,
        port=PORT,
    )

    # FastMCP checks the Host header on localhost binds (DNS-rebinding protection) and will answer
    # 421 "Invalid Host header" for your real domain. List the hostnames you serve under here.
    allowed = [h.strip() for h in os.getenv("MCP_ALLOWED_HOSTS", "").split(",") if h.strip()]
    if allowed:
        mcp.settings.transport_security = TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=["127.0.0.1:*", "localhost:*", *allowed],  # e.g. "mcp.example.com"
        )

    register_all(mcp)
    return mcp


mcp = build_server()  # module level so `mcp dev server.py` and the tests can import it


def serve_http() -> None:
    import uvicorn

    from auth import BearerAuth

    app = mcp.streamable_http_app()  # the MCP endpoint lives at /mcp
    token = os.getenv("MCP_AUTH_TOKEN")
    if token:
        app = BearerAuth(app, token)
    elif HOST not in LOCAL_HOSTS:
        sys.exit("Refusing to listen on a network interface without MCP_AUTH_TOKEN set.")
    print(f"Serving MCP at http://{HOST}:{PORT}/mcp", file=sys.stderr)
    uvicorn.run(app, host=HOST, port=PORT)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--transport", choices=["stdio", "http"], default=os.getenv("MCP_TRANSPORT", "stdio"))
    args = parser.parse_args()
    if args.transport == "stdio":
        mcp.run()
    else:
        serve_http()


if __name__ == "__main__":
    main()
