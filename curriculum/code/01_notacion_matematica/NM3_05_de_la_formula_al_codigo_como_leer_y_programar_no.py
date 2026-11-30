# Notación Matemática · NM3 · De la fórmula al código: cómo leer y programar notación matemática
#
# EXPLICADO FÁCIL:
# Programar una fórmula es traducirla palabra por palabra: cada símbolo tiene su
# equivalente en Python, Excel o LaTeX.
#
# FÓRMULAS / SINTAXIS:
#   \frac{a}{b} → a/b
#   x^{2} → x**2
#   \sqrt{x} → sqrt(x)
#   \sum → sum()

import math
# Fórmula: x = (−b ± √(b² − 4ac)) / (2a)
a, b, c = 1, -5, 6
D = b**2 - 4*a*c
x1 = (-b + math.sqrt(D)) / (2*a)
x2 = (-b - math.sqrt(D)) / (2*a)
print("discriminante =", D)
print("x₁ =", x1, "  x₂ =", x2)
# Σ i² para i=1..4 y su fórmula n(n+1)(2n+1)/6
n = 4
print(sum(i**2 for i in range(1, n+1)), "=", n*(n+1)*(2*n+1)//6)

# --- RESULTADO ESPERADO ---
# discriminante = 1
# x₁ = 3.0   x₂ = 2.0
# 30 = 30
