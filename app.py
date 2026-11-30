
from http.server import HTTPServer, SimpleHTTPRequestHandler

PUERTO = 8000

servidor = HTTPServer(
    ("localhost", PUERTO),
    SimpleHTTPRequestHandler
)

print("================================")
print("   MI MUNDO EN HTML")
print("================================")
print(f"Servidor iniciado en el puerto {PUERTO}")
print("Abre: http://localhost:8000")
print("Presiona CTRL + C para detenerlo")

try:
    servidor.serve_forever()
except KeyboardInterrupt:
    print("\nServidor detenido.")
    servidor.server_close()
