# Ecuaciones Diferenciales · ED1 · Ecuaciones exactas y campos de pendientes
#
# EXPLICADO FÁCIL:
# Para ver cómo se comporta una EDO sin resolverla, dibujas pequeñas flechas que
# indican la pendiente en cada punto: son el 'mapa del terreno' de las soluciones.
#
# FÓRMULAS / SINTAXIS:
#   M dx + N dy = 0 exacta ⇔ M_y = N_x
#   F(x,y) = C
#   existencia y unicidad

import sympy as sp
x,y = sp.symbols("x y")
M, N = 2*x*y + 3, x**2 + 4*y
print("exacta:", sp.diff(M,y) == sp.diff(N,x))
F = sp.integrate(M, x)
F = F + sp.integrate(sp.simplify(N - sp.diff(F,y)), y)
print("F(x,y) =", F, "= C")

# --- RESULTADO ESPERADO ---
# exacta: True
# F(x,y) = x**2*y + 3*x + 2*y**2 = C
