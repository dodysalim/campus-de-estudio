# Investigación de Operaciones · IO2 · Programación entera y binaria
#
# EXPLICADO FÁCIL:
# A veces no puedes fabricar media máquina ni abrir media planta: las decisiones son
# enteras o sí/no.
#
# FÓRMULAS / SINTAXIS:
#   x ∈ {0,1}
#   mochila
#   branch & bound
#   relajación lineal

from scipy.optimize import milp, LinearConstraint, Bounds
import numpy as np
valor = np.array([60,100,120]); peso = np.array([10,20,30])
res = milp(c=-valor, constraints=LinearConstraint([peso], ub=50), integrality=np.ones(3), bounds=Bounds(0,1))
print("objetos elegidos:", res.x.round().astype(int), " valor =", -res.fun, " peso =", int(peso@res.x.round()))

# --- RESULTADO ESPERADO ---
# objetos elegidos: [0 1 1]  valor = 220.0  peso = 50
