# Cálculo Multivariable · CM2 · Integrales dobles
#
# EXPLICADO FÁCIL:
# Sumar alturas sobre una región es como medir el volumen de arena sobre un terreno:
# cortas en tiras finas, sumas y obtienes el total.
#
# FÓRMULAS / SINTAXIS:
#   ∬f dA = ∫∫ f dy dx
#   área = ∬1 dA
#   masa = ∬ρ dA
#   promedio = (1/A)∬f dA

import sympy as sp
x,y = sp.symbols("x y")
V = sp.integrate(sp.integrate(x*y**2, (y, 0, x)), (x, 0, 2))
print("∫₀² ∫₀ˣ x y² dy dx =", V)
rho = 1 + x
M = sp.integrate(sp.integrate(rho, (y,0,1)), (x,0,2))
xbar = sp.integrate(sp.integrate(x*rho, (y,0,1)), (x,0,2))/M
print("masa =", M, "  x̄ =", xbar)

# --- RESULTADO ESPERADO ---
# ∫₀² ∫₀ˣ x y² dy dx = 32/15
# masa = 4   x̄ = 7/6
