import os
import http.server
import socketserver

os.chdir(os.path.dirname(os.path.abspath(__file__)))
print("Serving: " + os.getcwd())

handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", 8080), handler) as httpd:
    httpd.serve_forever()
