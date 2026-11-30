# Teoría de Conjuntos · TC2 · Cardinalidad, conjunto potencia y conteo
#
# EXPLICADO FÁCIL:
# Contar elementos de un conjunto es medir su tamaño. El conjunto potencia es la
# colección de todos sus subconjuntos.
#
# FÓRMULAS / SINTAXIS:
#   |P(A)| = 2ⁿ
#   C(n,r) = n!/(r!(n−r)!)
#   principio del palomar

from math import comb, perm, factorial
print("|P(A)| con 5 elementos:", 2**5)
print("elegir 3 de 10 sin orden:", comb(10, 3), "  con orden:", perm(10, 3))
print("ordenar 5 personas en fila:", factorial(5))
print("palomar: 13 personas, 12 meses → seguro hay un mes con", -(-13 // 12), "o más cumpleaños")

# --- RESULTADO ESPERADO ---
# |P(A)| con 5 elementos: 32
# elegir 3 de 10 sin orden: 120   con orden: 720
# ordenar 5 personas en fila: 120
# palomar: 13 personas, 12 meses → seguro hay un mes con 2 o más cumpleaños
