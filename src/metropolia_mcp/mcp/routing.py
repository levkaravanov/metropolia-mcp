"""Keep clients using either MCP URL on the same SDK transport."""
from starlette.types import ASGIApp, Receive, Scope, Send


class MCPPathMiddleware:
    """Normalize the exact MCP path before routing, preserving the request."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http" and scope["path"] == "/mcp":
            scope = {**scope, "path": "/mcp/", "raw_path": b"/mcp/"}
        await self.app(scope, receive, send)
