# Notación Matemática · NM2 · Sumatorias, productorias, factorial y combinaciones
#
# EXPLICADO FÁCIL:
# Sumar mil números uno por uno es aburrido, así que se inventó una abreviatura: la
# letra griega sigma grande, que dice «suma todo esto».
#
# FÓRMULAS / SINTAXIS:
#   Σᵢ₌₁ⁿ aᵢ = a₁ + … + aₙ
#   n! = n·(n−1)·…·1
#   C(n,k) = n!/(k!(n−k)!)

import math
print("Σ i (i=1..5) =", sum(i for i in range(1, 6)))
print("Σ i² (i=1..4) =", sum(i**2 for i in range(1, 5)))
print("Π i (i=1..5) =", math.prod(range(1, 6)), "= 5!")
print("5! =", math.factorial(5), "  0! =", math.factorial(0))
print("C(5,2) =", math.comb(5, 2), "  P(5,2) =", math.perm(5, 2))

# --- RESULTADO ESPERADO ---
# Σ i (i=1..5) = 15
# Σ i² (i=1..4) = 30
# Π i (i=1..5) = 120 = 5!
# 5! = 120   0! = 1
# C(5,2) = 10   P(5,2) = 20
