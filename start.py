"""Start smartschool-mcp en accepteer de sleutel ook in de header X-API-Key.

Claude weigert een eigen header met de naam "Authorization". Dit bestand zet
een meegestuurde X-API-Key om naar "Authorization: Bearer <sleutel>". De
controle van de sleutel (MCP_API_KEY) gebeurt daarna gewoon door de server zelf.
"""

import uvicorn

from smartschool_mcp.__main__ import main


class _ApiKeyHeader:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = list(scope.get("headers", []))
            names = {name.lower() for name, _ in headers}
            if b"authorization" not in names:
                key = next((v for k, v in headers if k.lower() == b"x-api-key"), b"")
                if key.strip():
                    headers.append((b"authorization", b"Bearer " + key.strip()))
                    scope = dict(scope, headers=headers)
        await self.app(scope, receive, send)


_run = uvicorn.run


def _run_with_api_key_header(app, *args, **kwargs):
    return _run(_ApiKeyHeader(app), *args, **kwargs)


uvicorn.run = _run_with_api_key_header

if __name__ == "__main__":
    main()
