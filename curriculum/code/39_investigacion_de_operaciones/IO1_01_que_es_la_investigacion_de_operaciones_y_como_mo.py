# Investigación de Operaciones · IO1 · Qué es la investigación de operaciones y cómo modelar
#
# EXPLICADO FÁCIL:
# Tienes recursos limitados (tiempo, dinero, material) y muchas decisiones posibles.
# La IO usa matemática para elegir la mejor.
#
# FÓRMULAS / SINTAXIS:
#   max Z = c·x
#   sujeto a A·x ≤ b, x ≥ 0
#   variables
#   restricciones

from scipy.optimize import linprog
# Mesas (x1) y sillas (x2): ganancia 40 y 30; carpintería 2x1+1x2<=100; pintura 1x1+2x2<=80
c = [-40, -30]
A = [[2,1],[1,2]]; b = [100, 80]
r = linprog(c, A_ub=A, b_ub=b, bounds=[(0,None)]*2)
print("mesas =", round(r.x[0],2), " sillas =", round(r.x[1],2), " ganancia máxima =", round(-r.fun,2))

# --- RESULTADO ESPERADO ---
# mesas = 40.0  sillas = 20.0  ganancia máxima = 2200.0
