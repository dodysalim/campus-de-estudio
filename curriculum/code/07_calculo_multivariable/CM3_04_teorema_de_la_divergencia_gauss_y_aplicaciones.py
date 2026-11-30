# Cálculo Multivariable · CM3 · Teorema de la divergencia (Gauss) y aplicaciones
#
# EXPLICADO FÁCIL:
# Lo que sale por la superficie de una región es lo que se genera dentro: el flujo
# total hacia afuera es la suma de las fuentes internas.
#
# FÓRMULAS / SINTAXIS:
#   ∯F·n dS = ∭(∇·F)dV
#   ley de Gauss
#   ecuación de continuidad

import sympy as sp
rho,ph,th = sp.symbols("rho phi theta", positive=True)
# F = (x, y, z) sobre la esfera de radio 2: div F = 3
vol = sp.Rational(4,3)*sp.pi*2**3
print("∭ div F dV =", 3*vol)
# flujo directo: F·n = 2 sobre la esfera, área 4πr² = 16π
print("flujo ∬F·n dS =", 2*4*sp.pi*2**2, "→ coinciden")

# --- RESULTADO ESPERADO ---
# ∭ div F dV = 32*pi
# flujo ∬F·n dS = 32*pi → coinciden
