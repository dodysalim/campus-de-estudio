# Python · PY2 · Diccionarios
#
# EXPLICADO FÁCIL:
# Un diccionario es como una agenda: buscas por el nombre (la clave) y obtienes el
# teléfono (el valor). No buscas por el número de página, sino por la etiqueta, y es
# muy rápido.
#
# FÓRMULAS / SINTAXIS:
#   d = {"clave": valor}
#   d[clave]
#   d.get(clave, 0)
#   d.items()
#   d[clave] = nuevo
#   clave in d

persona = {"nombre": "Ana", "edad": 28, "ciudad": "Quito"}
print(persona["nombre"])
persona["edad"] = 29
persona["pais"] = "Ecuador"
print(persona)
print(persona.get("telefono", "sin dato"))
for clave, valor in persona.items():
    print(clave, "->", valor)

# --- RESULTADO ESPERADO ---
# Ana
# {'nombre': 'Ana', 'edad': 29, 'ciudad': 'Quito', 'pais': 'Ecuador'}
# sin dato
# nombre -> Ana
# edad -> 29
# ciudad -> Quito
# pais -> Ecuador
