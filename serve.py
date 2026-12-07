
from http.server import HTTPServer, SimpleHTTPRequestHandler


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript",
        ".css": "text/css",
        ".json": "application/json",
        ".csv": "text/csv",
    }


if __name__ == "__main__":
    print("CotSS Character Builder")
    print("Running at http://localhost:8000")

    server = HTTPServer(("127.0.0.1", 8000), Handler)
    server.serve_forever()

