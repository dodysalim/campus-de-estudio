# Python · PY2 · Funciones
#
# EXPLICADO FÁCIL:
# Una función es una receta con nombre: la escribes una vez y la usas cuando quieras.
# Le das ingredientes (parámetros) y te devuelve el plato (resultado). Así no repites
# los mismos pasos cien veces.
#
# FÓRMULAS / SINTAXIS:
#   def f(a, b=0):
#   return valor
#   f(3, 4)
#   argumentos con nombre f(a=3, b=4)

def area_rectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    return base * altura

def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

print(area_rectangulo(4, 5))
print(saludar("Ana"))
print(saludar("Luis", saludo="Buenos días"))

# --- RESULTADO ESPERADO ---
# 20
# Hola, Ana
# Buenos días, Luis
