# IA Generativa · GA2 · Salidas estructuradas y llamadas a funciones
#
# EXPLICADO FÁCIL:
# Para que un programa use la respuesta, no puede ser un párrafo libre: debe ser un
# formato que el código entienda, como JSON.
#
# FÓRMULAS / SINTAXIS:
#   JSON Schema
#   validación
#   tool calling
#   reintento
#   permisos mínimos

import json
respuesta = '{"producto":"laptop","cantidad":2,"urgente":true}'
esquema = {"producto":str,"cantidad":int,"urgente":bool}
datos = json.loads(respuesta)
valido = all(k in datos and isinstance(datos[k], t) for k,t in esquema.items())
print("válido:", valido, datos)

# --- RESULTADO ESPERADO ---
# válido: True {'producto': 'laptop', 'cantidad': 2, 'urgente': True}
