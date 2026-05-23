from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
import json

class FirebaseAuthMiddleware:
    """
    Dummy Firebase Auth middleware for Phase 1.
    In a real app, this would use firebase_admin.auth.verify_id_token().
    """
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] not in ["http", "websocket"]:
            await self.app(scope, receive, send)
            return

        if scope["type"] == "websocket":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive=receive)
        path = request.url.path

        # Bypass auth for public routes, websockets, or CORS preflight
        if path.startswith("/ws") or path == "/" or path.startswith("/api/navigation") or request.method == "OPTIONS":
            await self.app(scope, receive, send)
            return

        # Simple mock token check for API routes
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            response = JSONResponse(status_code=401, content={"detail": "Missing or invalid token"})
            await response(scope, receive, send)
            return
            
        token = auth_header.split(" ")[1]
        if token != "mock_admin_token":
            response = JSONResponse(status_code=403, content={"detail": "Insufficient permissions"})
            await response(scope, receive, send)
            return

        await self.app(scope, receive, send)
