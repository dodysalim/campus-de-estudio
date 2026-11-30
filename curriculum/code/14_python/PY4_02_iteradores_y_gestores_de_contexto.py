# Python · PY4 · Iteradores y gestores de contexto
#
# EXPLICADO FÁCIL:
# Un iterador es una cinta que entrega un elemento a la vez cuando se lo pides. Un
# gestor de contexto es un portero que abre la puerta al entrar y la cierra al salir,
# pase lo que pase en medio.
#
# FÓRMULAS / SINTAXIS:
#   __iter__ / __next__
#   itertools.islice
#   with … as …
#   __enter__ / __exit__
#   @contextmanager

from contextlib import contextmanager
from itertools import islice, count

@contextmanager
def medir(nombre):
    print("inicio", nombre)
    try:
        yield
    finally:
        print("fin", nombre)

with medir("tarea"):
    print("trabajando")

pares = (n for n in count() if n % 2 == 0)
print(list(islice(pares, 5)))

# --- RESULTADO ESPERADO ---
# inicio tarea
# trabajando
# fin tarea
# [0, 2, 4, 6, 8]
