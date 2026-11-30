# Full Stack: Backend · BE1 · Diseño de una API REST
#
# EXPLICADO FÁCIL:
# Una API bien diseñada se entiende sin manual: los sustantivos son recursos y los
# verbos HTTP son las acciones.
#
# FÓRMULAS / SINTAXIS:
#   /recurso/{id}
#   GET POST PUT PATCH DELETE
#   paginación
#   /v1
#   OpenAPI
#   idempotencia

import json
# Simula un manejador REST mínimo (sin servidor) para ver la lógica
bd = {1:{"id":1,"nombre":"Mouse"}}
def manejar(metodo, ruta, cuerpo=None):
    partes = ruta.strip("/").split("/")
    if partes[0] != "productos": return 404, {"error":"no existe"}
    if metodo == "GET" and len(partes)==2:
        p = bd.get(int(partes[1])); return (200,p) if p else (404,{"error":"no encontrado"})
    if metodo == "POST":
        nuevo = {"id":max(bd)+1, **cuerpo}; bd[nuevo["id"]] = nuevo; return 201, nuevo
    return 405, {"error":"método no permitido"}
print(manejar("GET","/productos/1"))
print(manejar("POST","/productos",{"nombre":"Teclado"}))
print(manejar("GET","/productos/9"))

# --- RESULTADO ESPERADO ---
# (200, {'id': 1, 'nombre': 'Mouse'})
# (201, {'id': 2, 'nombre': 'Teclado'})
# (404, {'error': 'no encontrado'})
