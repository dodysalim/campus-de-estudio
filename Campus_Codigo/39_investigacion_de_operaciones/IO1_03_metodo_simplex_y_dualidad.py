# Investigación de Operaciones · IO1 · Método simplex y dualidad
#
# EXPLICADO FÁCIL:
# El simplex es un algoritmo que salta de esquina en esquina, mejorando siempre, hasta
# que no se puede mejorar más.
#
# FÓRMULAS / SINTAXIS:
#   forma estándar
#   base
#   cociente mínimo
#   dual
#   precio sombra

from scipy.optimize import linprog
c=[-40,-30]; A=[[2,1],[1,2]]; b=[100,80]
r = linprog(c, A_ub=A, b_ub=b, method="highs")
print("óptimo primal:", round(-r.fun,2), " holguras:", r.slack)
print("precios sombra (duales):", [round(float(-v),3) for v in r.ineqlin.marginals])
d = linprog(b, A_ub=[[-2,-1],[-1,-2]], b_ub=[-40,-30], method="highs")
print("óptimo dual:", round(d.fun,2))

# --- RESULTADO ESPERADO ---
# óptimo primal: 2200.0  holguras: [0. 0.]
# precios sombra (duales): [16.667, 6.667]
# óptimo dual: 2200.0
