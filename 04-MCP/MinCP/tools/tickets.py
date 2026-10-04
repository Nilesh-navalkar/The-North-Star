"""Example tool group WITH a side effect. Stubbed in memory.

Replace the bodies with calls to your real ticketing/HR/IT API. Remember that the tool runs with
the SERVER's credentials: check inside the tool that the caller is allowed to do this.
"""
import itertools
from datetime import datetime, timezone
from typing import Literal

from mcp.types import ToolAnnotations

_tickets: list[dict] = []
_ids = itertools.count(1)


def create_ticket(
    title: str,
    description: str,
    priority: Literal["low", "medium", "high"] = "medium",
) -> dict:
    """Create a support ticket and return it. Confirm the title and description with the user first."""
    ticket = {
        "id": next(_ids),
        "title": title,
        "description": description,
        "priority": priority,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    _tickets.append(ticket)
    return ticket


def list_tickets() -> list[dict]:
    """List the tickets created since the server started."""
    return _tickets


def register(mcp) -> None:
    # Annotations are hints for clients (for example, ask for confirmation before non-read-only tools).
    # They are not enforcement; clients should not trust them from servers they don't control.
    mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False))(create_ticket)
    mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))(list_tickets)
