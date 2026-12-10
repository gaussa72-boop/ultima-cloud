"""AUREALIS OS / ULTIMA read-only ChatGPT MCP bridge.

No arbitrary shell execution, no secrets returned, no cloud database mutation.
Run with AUREALIS_MCP_TOKEN set to a long random secret.
"""
from __future__ import annotations

import os
import hmac
from typing import Any

from mcp.server.fastmcp import FastMCP
from starlette.types import ASGIApp, Scope, Receive, Send
import uvicorn

mcp = FastMCP(
    "AUREALIS OS Copilot Matrix",
    instructions=(
        "AUREALIS is a permissioned assistant bridge for project status, "
        "safe diagnostics, and operational documentation. It never executes "
        "arbitrary shell commands, transfers money, or changes infrastructure."
    ),
    stateless_http=True,
    json_response=True,
)

class BearerAuth:
    """Small ASGI gate. Configure a unique high-entropy token in the host secret store."""
    def __init__(self, app: ASGIApp, token: str):
        self.app, self.token = app, token.encode()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http" and scope.get("path") not in ("/health",):
            headers = dict(scope.get("headers", []))
            supplied = headers.get(b"authorization", b"")
            expected = b"Bearer " + self.token
            if not hmac.compare_digest(supplied, expected):
                body = b'{"error":"unauthorized"}'
                await send({"type":"http.response.start","status":401,
                            "headers":[(b"content-type",b"application/json"),
                                       (b"content-length",str(len(body)).encode())]})
                await send({"type":"http.response.body","body":body})
                return
        await self.app(scope, receive, send)

@mcp.tool()
def aurealis_capabilities() -> dict[str, Any]:
    """Describe the safe capabilities currently exposed by this bridge."""
    return {
        "name": "AUREALIS OS Copilot Matrix",
        "mode": "read-only scaffold",
        "tools": ["aurealis_capabilities", "ultima_project_policy", "security_boundary"],
        "not_enabled": ["terminal execution", "email sending", "payments",
                        "database writes", "deployment", "remote device control"],
    }

@mcp.tool()
def ultima_project_policy() -> dict[str, Any]:
    """Return the conservative project operating policy."""
    return {
        "default": "local-first; free-tier only; preserve existing data",
        "database": "Do not resume paused paid databases or run migrations",
        "git": "Never force-push, overwrite user changes, or merge to main automatically",
        "project_exceptions": ["Rothshild", "Lyca Parfum", "BullRun Apparel",
                               "Sneaker", "Parfum"],
        "completion_rule": "Report success only after independently verified tests",
    }

@mcp.tool()
def security_boundary() -> dict[str, Any]:
    """Explain actions that require explicit user confirmation."""
    return {
        "confirmation_required": [
            "any write or delete operation",
            "installing software or changing system settings",
            "sending messages or emails",
            "deploying code or changing hosting",
        ],
        "never_allowed": [
            "returning secrets or access tokens",
            "unrestricted shell execution",
            "financial transfers",
            "bypassing user authentication",
        ],
    }

def main() -> None:
    token = os.environ.get("AUREALIS_MCP_TOKEN", "")
    if len(token) < 32:
        raise SystemExit("Set AUREALIS_MCP_TOKEN to a random secret of at least 32 characters.")
    app = BearerAuth(mcp.streamable_http_app(), token)
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))

if __name__ == "__main__":
    main()
