"""A small practice REST API for 1.6 (Python standard library only). Run it in its own terminal:

    python3 mock_api.py          # listens on http://127.0.0.1:8080

It has: token login, pagination, rate limiting (5 requests per 10 s) and normal HTTP errors.
Its documentation: http://127.0.0.1:8080/docs (a page) and http://127.0.0.1:8080/openapi.json (OpenAPI 3.1).
You do not need to read this file to do the lab.
"""
import json, secrets, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

USER, PASSWORD = "netops", "lab123"          # the practice login
TOKEN_LIFE = 30                              # seconds a token is valid
LIMIT, WINDOW = 5, 10                        # at most 5 requests per 10 seconds
DEVICES = [{"name": f"rtr{n:02d}", "site": ["SYD", "MEL", "BNE"][n % 3], "ip": f"10.0.0.{n}"} for n in range(1, 13)]
tokens, hits = {}, []                        # token -> expiry time; times of recent requests

# The API's own documentation, OpenAPI 3.1 (served at /openapi.json; /docs shows it as a page)
def _err(text):
    return {"application/json": {"schema": {"type": "object", "properties": {"error": {"type": "string"}}},
                                 "example": {"error": text}}}


SPEC = {
    "openapi": "3.1.0",
    "info": {"title": "1.6 offline practice API", "version": "1.0.0",
             "description": "Log in with username and password, send the token on every GET, page through the "
                            f"devices, and respect the limit of {LIMIT} requests per {WINDOW} seconds."},
    "servers": [{"url": "http://127.0.0.1:8080/api"}],
    "security": [{"bearerAuth": []}],
    "paths": {
        "/login": {"post": {
            "summary": "Log in: username and password give a token", "security": [],
            "requestBody": {"required": True, "content": {"application/json": {
                "schema": {"type": "object", "required": ["username", "password"],
                           "properties": {"username": {"type": "string"}, "password": {"type": "string"}}},
                "example": {"username": "netops", "password": "lab123"}}}},
            "responses": {"200": {"description": f"A token that lives {TOKEN_LIFE} s", "content": {"application/json": {
                              "example": {"token": "<token>", "expires_in": TOKEN_LIFE}}}},
                          "400": {"description": "Body is not JSON", "content": _err("body is not JSON")},
                          "401": {"description": "Wrong username or password", "content": _err("bad username or password")}}}},
        "/devices": {"get": {
            "summary": "List the 12 devices, one page at a time",
            "parameters": [{"name": "page", "in": "query", "schema": {"type": "integer", "default": 1}},
                           {"name": "per_page", "in": "query", "schema": {"type": "integer", "default": 5}}],
            "responses": {"200": {"description": "One page; follow next until it is null", "content": {"application/json": {
                              "example": {"page": 1, "total": 12, "items": [DEVICES[0]],
                                          "next": "/api/devices?page=2&per_page=5"}}}},
                          "401": {"description": "No token, or it expired", "content": _err("token missing or expired: log in again")},
                          "429": {"description": "Over the rate limit: wait Retry-After seconds",
                                  "headers": {"Retry-After": {"schema": {"type": "integer"}}},
                                  "content": _err("too many requests")}}}},
        "/devices/{name}": {"get": {
            "summary": "One device",
            "parameters": [{"name": "name", "in": "path", "required": True, "schema": {"type": "string"}, "example": "rtr01"}],
            "responses": {"200": {"description": "The device", "content": {"application/json": {"example": DEVICES[0]}}},
                          "401": {"description": "No token, or it expired", "content": _err("token missing or expired: log in again")},
                          "404": {"description": "No such device", "content": _err("no device rtr99")},
                          "429": {"description": "Over the rate limit", "content": _err("too many requests")}}}},
    },
    "components": {"securitySchemes": {"bearerAuth": {"type": "http", "scheme": "bearer"}}},
}


def docs_page():                              # SPEC as a plain page: no internet or extra package needed
    rows = []
    for path, methods in SPEC["paths"].items():
        for method, op in methods.items():
            auth = "no token" if op.get("security") == [] else "Authorization: Bearer &lt;token&gt;"
            params = ", ".join(p["name"] for p in op.get("parameters", [])) or "none"
            body = op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("example")
            answers = "".join(f"<li><b>{code}</b> {r['description']}</li>" for code, r in op["responses"].items())
            rows.append(f"<h2><code>{method.upper()} /api{path}</code></h2><p>{op['summary']}</p>"
                        f"<p>Token: {auth} &middot; parameters: {params}</p>"
                        + (f"<p>Body:</p><pre>{json.dumps(body, indent=2)}</pre>" if body else "")
                        + f"<ul>{answers}</ul>")
    info = SPEC["info"]
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{info['title']}</title>"
            "<style>body{font:16px/1.5 system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem}"
            "code,pre{background:#f2f4f7;padding:2px 6px;border-radius:4px}pre{padding:10px}</style></head><body>"
            f"<h1>{info['title']}</h1><p>{info['description']}</p>"
            "<p>Machine-readable: <a href='/openapi.json'>/openapi.json</a></p>" + "".join(rows) + "</body></html>")



class API(BaseHTTPRequestHandler):
    def send(self, code, data, extra=None):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def limited(self):                       # True (and a 429 sent) if over the rate limit
        now = time.time()
        hits[:] = [t for t in hits if now - t < WINDOW]
        if len(hits) >= LIMIT:
            wait = int(WINDOW - (now - hits[0])) + 1
            self.send(429, {"error": "too many requests"}, {"Retry-After": str(wait)})
            return True
        hits.append(now)
        return False

    def do_POST(self):
        if self.path != "/api/login":
            return self.send(404, {"error": "not found"})
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except ValueError:
            return self.send(400, {"error": "body is not JSON"})
        if data.get("username") != USER or data.get("password") != PASSWORD:
            return self.send(401, {"error": "bad username or password"})
        token = secrets.token_hex(8)
        tokens[token] = time.time() + TOKEN_LIFE
        self.send(200, {"token": token, "expires_in": TOKEN_LIFE})

    def do_GET(self):
        if self.path == "/openapi.json":         # the documentation: no token, no rate limit
            return self.send(200, SPEC)
        if self.path == "/docs":
            page = docs_page().encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            return self.wfile.write(page)
        if self.limited():
            return
        auth = self.headers.get("Authorization", "")
        token = auth.removeprefix("Bearer ")
        if tokens.get(token, 0) < time.time():
            return self.send(401, {"error": "token missing or expired: log in again"})
        url = urlparse(self.path)
        if url.path == "/api/devices":
            q = parse_qs(url.query)
            page = int(q.get("page", ["1"])[0])
            per_page = int(q.get("per_page", ["5"])[0])
            start = (page - 1) * per_page
            items = DEVICES[start:start + per_page]
            more = start + per_page < len(DEVICES)
            nxt = f"/api/devices?page={page + 1}&per_page={per_page}" if more else None
            return self.send(200, {"page": page, "total": len(DEVICES), "items": items, "next": nxt})
        if url.path.startswith("/api/devices/"):
            name = url.path.split("/")[-1]
            for d in DEVICES:
                if d["name"] == name:
                    return self.send(200, d)
            return self.send(404, {"error": f"no device {name}"})
        self.send(404, {"error": "not found"})

    def log_message(self, fmt, *args):       # one short line per request
        print(self.command, self.path, args[1] if len(args) > 1 else "")


if __name__ == "__main__":
    print("practice API on http://127.0.0.1:8080  (login: netops / lab123)")
    print("its documentation: http://127.0.0.1:8080/docs   and   http://127.0.0.1:8080/openapi.json")
    ThreadingHTTPServer(("127.0.0.1", 8080), API).serve_forever()
