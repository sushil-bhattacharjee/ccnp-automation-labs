# A tiny inventory API (standard library only): GET /devices, GET /health
import json                                            # read the inventory, answer in JSON
import os                                              # environment variables
import socket                                          # look up a name on the Docker network
from http.server import HTTPServer, BaseHTTPRequestHandler   # a small web server

CACHE = os.environ.get("CACHE_HOST", "cache")          # set in compose.yaml


class Handler(BaseHTTPRequestHandler):
    def answer(self, body):                            # send a JSON answer
        data = json.dumps(body, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        with open("/app/logs/access.log", "a") as log:  # the named volume api-logs
            log.write(self.path + "\n")
        if self.path == "/devices":                    # the bind-mounted folder ./inventory
            with open("/app/inventory/devices.json") as f:
                return self.answer(json.load(f))
        if self.path == "/health":                     # can we find the other service by name?
            return self.answer({"cache": socket.gethostbyname(CACHE),     # by service name
                                "redis": socket.gethostbyname("redis")})  # by the links alias
        self.send_response(404)
        self.end_headers()


HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()  # 0.0.0.0: reachable through the published port
