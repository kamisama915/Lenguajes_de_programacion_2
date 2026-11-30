
from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

PUERTO = int(os.environ.get("PORT", 8000))

servidor = HTTPServer(
    ("0.0.0.0", PUERTO),
    SimpleHTTPRequestHandler
)

print(f"Servidor iniciado en el puerto {PUERTO}")

servidor.serve_forever()
