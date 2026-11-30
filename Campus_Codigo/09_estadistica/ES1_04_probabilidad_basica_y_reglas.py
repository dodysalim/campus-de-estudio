# Estadística · ES1 · Probabilidad básica y reglas
#
# EXPLICADO FÁCIL:
# La probabilidad mide qué tan posible es algo, de 0 (imposible) a 1 (seguro). Se
# calcula contando casos favorables entre casos posibles.
#
# FÓRMULAS / SINTAXIS:
#   P(A) = favorables/posibles
#   P(A∪B) = P(A)+P(B)−P(A∩B)
#   P(A|B) = P(A∩B)/P(B)
#   C(n,r) = n!/(r!(n−r)!)

from math import comb, factorial
print("P(suma = 7 con dos dados) =", round(6/36,4))
print("P(al menos un 6 en 3 lanzamientos) =", round(1-(5/6)**3,4))
print("comités de 3 entre 10 personas:", comb(10,3), "  ordenar 5 libros:", factorial(5))
P_AyB, P_B = 0.12, 0.30
print("P(A|B) =", P_AyB/P_B)

# --- RESULTADO ESPERADO ---
# P(suma = 7 con dos dados) = 0.1667
# P(al menos un 6 en 3 lanzamientos) = 0.4213
# comités de 3 entre 10 personas: 120   ordenar 5 libros: 120
# P(A|B) = 0.4
