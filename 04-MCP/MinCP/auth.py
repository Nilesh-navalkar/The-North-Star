"""Shared-secret bearer auth for the HTTP transport.

A placeholder: fine for a pilot behind a VPN or reverse proxy. For real multi-user deployments use
OAuth/SSO (the MCP spec's authorization flow) so every call is tied to a person.
"""
import hmac

from starlette.responses import JSONResponse


class BearerAuth:
    """Pure ASGI middleware, so it doesn't interfere with streaming responses."""

    def __init__(self, app, token: str):
        self.app = app
        self.expected = f"Bearer {token}".encode()

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            supplied = dict(scope["headers"]).get(b"authorization", b"")
            if not hmac.compare_digest(supplied, self.expected):
                response = JSONResponse({"error": "unauthorized"}, status_code=401,
                                        headers={"WWW-Authenticate": "Bearer"})
                await response(scope, receive, send)
                return
        await self.app(scope, receive, send)
