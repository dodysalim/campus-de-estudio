# Cálculo Multivariable · CM2 · Multiplicadores de Lagrange (optimización con restricciones)
#
# EXPLICADO FÁCIL:
# Quieres el mayor volumen de una caja con una cantidad fija de cartón. No puedes ir a
# cualquier parte: debes moverte sobre la 'restricción'. Lagrange te dice dónde.
#
# FÓRMULAS / SINTAXIS:
#   ∇f = λ∇g
#   g = c
#   sistema de ecuaciones
#   λ = sensibilidad (precio sombra)

import sympy as sp
x,y,l = sp.symbols("x y l")
f, g = x*y, 2*x + 4*y - 80      # maximizar el área x·y con 80 m de cerca: 2 lados de x y 4 de y
sol = sp.solve([sp.diff(f,x)-l*sp.diff(g,x), sp.diff(f,y)-l*sp.diff(g,y), g], [x,y,l], dict=True)[0]
print(sol, " área máxima =", f.subs(sol))

# --- RESULTADO ESPERADO ---
# {l: 5, x: 20, y: 10}  área máxima = 200
