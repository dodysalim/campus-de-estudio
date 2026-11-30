# Ciencia de Datos · 12 · Recursividad
#
# EXPLICADO FÁCIL:
# La recursividad es una función que se llama a sí misma con un problema más pequeño,
# como las muñecas rusas: abres una y dentro hay otra igual pero más pequeña, hasta
# llegar a la última, que es el caso base donde te detienes.
#
# FÓRMULAS / SINTAXIS:
#   factorial(n) = 1 si n ≤ 1; n·factorial(n − 1) en otro caso

def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)
fact(5)  # 120
