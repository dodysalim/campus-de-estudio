# Ecuaciones Diferenciales · ED3 · Soluciones en series de potencias
#
# EXPLICADO FÁCIL:
# Cuando una EDO no tiene solución con funciones conocidas, se escribe la solución
# como un polinomio infinito y se hallan sus coeficientes uno a uno.
#
# FÓRMULAS / SINTAXIS:
#   y = Σaₙxⁿ
#   recurrencia de coeficientes
#   Frobenius
#   Bessel / Legendre / Airy

import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
# y'' + y = 0 por series: debe reconstruir seno y coseno
sol = sp.dsolve(y(x).diff(x,2) + y(x), y(x), hint="2nd_power_series_ordinary", n=8)
print(sol)

# --- RESULTADO ESPERADO ---
# Eq(y(x), C2*(-x**6/720 + x**4/24 - x**2/2 + 1) + C1*x*(x**4/120 - x**2/6 + 1) + O(x**8))
