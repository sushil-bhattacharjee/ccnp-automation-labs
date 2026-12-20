# A tiny webhook receiver for practice: prints every JSON body it gets
import json                                            # read the body
from http.server import HTTPServer, BaseHTTPRequestHandler


class Hook(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))   # the JSON sent by the handler
        print("webhook got:", json.loads(body), flush=True)
        self.send_response(204)                        # 204 = OK, nothing to send back
        self.end_headers()

    def log_message(self, *args):                      # no access log lines
        pass


print("webhook receiver on http://127.0.0.1:8090/hook", flush=True)
HTTPServer(("127.0.0.1", 8090), Hook).serve_forever()
