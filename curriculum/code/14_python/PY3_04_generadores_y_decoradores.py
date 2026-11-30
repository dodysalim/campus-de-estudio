# Python · PY3 · Generadores y decoradores
#
# EXPLICADO FÁCIL:
# Un generador es como una máquina expendedora: no saca todos los productos juntos
# sino uno cada vez que lo pides, y ahorra espacio. Un decorador es como envolver un
# regalo: no cambias el regalo, solo le agregas una capa extra.
#
# FÓRMULAS / SINTAXIS:
#   def gen(): yield valor
#   next(gen)
#   @decorador
#   functools.wraps

def contar(n):
    for i in range(1, n + 1):
        yield i

print(list(contar(4)))

def anunciar(funcion):
    def envoltura(*args):
        print("Llamando a", funcion.__name__)
        return funcion(*args)
    return envoltura

@anunciar
def sumar(a, b):
    return a + b

print(sumar(2, 3))

# --- RESULTADO ESPERADO ---
# [1, 2, 3, 4]
# Llamando a sumar
# 5
