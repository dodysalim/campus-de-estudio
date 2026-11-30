# Notación Matemática · NM3 · Probabilidad
#
# EXPLICADO FÁCIL:
# La probabilidad es un número entre 0 y 1 que dice qué tan posible es algo: 0 es
# imposible y 1 es seguro.
#
# FÓRMULAS / SINTAXIS:
#   0 ≤ P(A) ≤ 1
#   P(A | B) = P(A ∩ B)/P(B)
#   P(Aᶜ) = 1 − P(A)
#   X ~ N(μ, σ²)

from fractions import Fraction
P_A = Fraction(1, 6)   # sacar un 5 en un dado
print("P(5) =", P_A, "≈", round(float(P_A), 3))
print("P(no 5) = 1 − P(5) =", 1 - P_A)
P_A_y_B = Fraction(1, 6)  # {5} ∩ {impar}
P_B = Fraction(1, 2)      # número impar
print("P(5 | impar) =", P_A_y_B / P_B)
vals = [1, 2, 3, 4, 5, 6]
print("E[X] dado =", sum(vals) / 6)

# --- RESULTADO ESPERADO ---
# P(5) = 1/6 ≈ 0.167
# P(no 5) = 1 − P(5) = 5/6
# P(5 | impar) = 1/3
# E[X] dado = 3.5
