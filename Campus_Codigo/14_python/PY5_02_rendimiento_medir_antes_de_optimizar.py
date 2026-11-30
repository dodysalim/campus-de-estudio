# Python · PY5 · Rendimiento: medir antes de optimizar
#
# EXPLICADO FÁCIL:
# Optimizar sin medir es adivinar. Primero se mide dónde se pierde tiempo, como un
# médico que pide análisis antes de recetar. Casi siempre el problema es un algoritmo
# o una estructura de datos equivocada.
#
# FÓRMULAS / SINTAXIS:
#   timeit
#   cProfile
#   Big-O
#   lru_cache
#   generadores
#   NumPy
#   medir antes de optimizar

import timeit
from functools import lru_cache

datos_lista = list(range(100000))
datos_set = set(datos_lista)
t_lista = timeit.timeit(lambda: 99999 in datos_lista, number=200)
t_set = timeit.timeit(lambda: 99999 in datos_set, number=200)
print("set más rápido que lista:", t_set < t_lista)

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info().hits > 0)

# --- RESULTADO ESPERADO ---
# set más rápido que lista: True
# 23416728348467685
# True
