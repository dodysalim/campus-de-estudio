# Notación Matemática · NM2 · Integrales
#
# EXPLICADO FÁCIL:
# La integral es una suma de pedacitos muy finos: sirve para calcular áreas y para
# deshacer una derivada.
#
# FÓRMULAS / SINTAXIS:
#   ∫ f(x) dx = F(x) + C
#   ∫ₐᵇ f(x) dx = F(b) − F(a)
#   ∬ f dA

from sympy import symbols, integrate, sin, pi
x = symbols("x")
print("∫ x² dx =", str(integrate(x**2, x)).replace("**", "^"), "+ C")
print("∫₀¹ x² dx =", integrate(x**2, (x, 0, 1)))
print("∫₀^π sen x dx =", integrate(sin(x), (x, 0, pi)))

# --- RESULTADO ESPERADO ---
# ∫ x² dx = x^3/3 + C
# ∫₀¹ x² dx = 1/3
# ∫₀^π sen x dx = 2
