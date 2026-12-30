from http.server import HTTPServer, SimpleHTTPRequestHandler

server = HTTPServer(
    ("127.0.0.1", 8000),
    SimpleHTTPRequestHandler
)

print("My Android Server is Running!")

server.serve_forever()