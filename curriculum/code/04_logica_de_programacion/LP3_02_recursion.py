# Lógica de Programación · LP3 · Recursión
#
# EXPLICADO FÁCIL:
# Las muñecas rusas: abres una y dentro hay otra igual, más pequeña, hasta que llegas
# a la más chica.
#
# FÓRMULAS / SINTAXIS:
#   caso base + caso recursivo
#   pila de llamadas
#   memoización

from functools import lru_cache
def fact(n): return 1 if n <= 1 else n * fact(n - 1)
@lru_cache(None)
def fib(n): return n if n < 2 else fib(n - 1) + fib(n - 2)
print("5! =", fact(5), "  10! =", fact(10))
print("Fibonacci:", [fib(i) for i in range(12)])
print("fib(80) con memoización =", fib(80))

# --- RESULTADO ESPERADO ---
# 5! = 120   10! = 3628800
# Fibonacci: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
# fib(80) con memoización = 23416728348467685
