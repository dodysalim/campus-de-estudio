# Teoría de Conjuntos · TC2 · Producto cartesiano y relaciones
#
# EXPLICADO FÁCIL:
# Si tienes 3 camisas y 2 pantalones, hay 6 conjuntos posibles de ropa. Eso es un
# producto cartesiano.
#
# FÓRMULAS / SINTAXIS:
#   A × B
#   |A×B| = |A|·|B|
#   R ⊆ A × B
#   reflexiva, simétrica, transitiva

from itertools import product
A = {"camisa roja", "camisa azul", "camisa blanca"}; B = {"jean", "negro"}
print("combinaciones:", len(list(product(A, B))))
R = {(a, b) for a in range(1, 5) for b in range(1, 5) if a < b}
print("relación «menor que»:", sorted(R))
print("¿simétrica?", all((b, a) in R for a, b in R), " ¿transitiva?", all((a, d) in R for a, b in R for c, d in R if b == c))

# --- RESULTADO ESPERADO ---
# combinaciones: 6
# relación «menor que»: [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
# ¿simétrica? False  ¿transitiva? True
