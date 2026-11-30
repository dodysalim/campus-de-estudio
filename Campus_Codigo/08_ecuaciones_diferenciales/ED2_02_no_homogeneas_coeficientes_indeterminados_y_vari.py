# Ecuaciones Diferenciales · ED2 · No homogéneas: coeficientes indeterminados y variación de parámetros
#
# EXPLICADO FÁCIL:
# Si además empujas el resorte con una fuerza externa, la solución es la oscilación
# libre más una respuesta particular a esa fuerza.
#
# FÓRMULAS / SINTAXIS:
#   y = y_h + y_p
#   coeficientes indeterminados
#   variación de parámetros
#   resonancia

import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
eq = sp.Eq(y(x).diff(x,2) + 3*y(x).diff(x) + 2*y(x), 4*sp.exp(x))
print(sp.dsolve(eq, y(x)).rhs)
eq2 = sp.Eq(y(x).diff(x,2) + y(x), sp.cos(x))
print("resonancia:", sp.dsolve(eq2, y(x)).rhs)

# --- RESULTADO ESPERADO ---
# C1*exp(-2*x) + C2*exp(-x) + 2*exp(x)/3
# resonancia: C2*cos(x) + (C1 + x/2)*sin(x)
