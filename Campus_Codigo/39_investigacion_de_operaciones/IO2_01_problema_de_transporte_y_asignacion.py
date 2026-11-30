# Investigación de Operaciones · IO2 · Problema de transporte y asignación
#
# EXPLICADO FÁCIL:
# Tienes fábricas con producción limitada y ciudades con demanda; hay que decidir
# cuánto enviar de cada una a cada una al menor costo.
#
# FÓRMULAS / SINTAXIS:
#   min ΣΣ cij xij
#   oferta
#   demanda
#   método húngaro

import numpy as np
from scipy.optimize import linprog, linear_sum_assignment
cost = np.array([[8,6,10],[9,12,13],[14,9,16]])
oferta = [30,40,20]; demanda = [25,35,30]
Aeq=[]; beq=[]
for i in range(3):
    row=np.zeros(9); row[i*3:i*3+3]=1; Aeq.append(row); beq.append(oferta[i])
for j in range(3):
    row=np.zeros(9); row[j::3]=1; Aeq.append(row); beq.append(demanda[j])
r = linprog(cost.flatten(), A_eq=Aeq, b_eq=beq, method="highs")
print("costo mínimo de transporte:", round(r.fun,1))
print(np.round(r.x.reshape(3,3),1))
asg = np.array([[9,2,7],[6,4,3],[5,8,1]])
f,c_ = linear_sum_assignment(asg)
print("asignación óptima:", [(int(a),int(b)) for a,b in zip(f,c_)], " costo", int(asg[f,c_].sum()))

# --- RESULTADO ESPERADO ---
# costo mínimo de transporte: 840.0
# [[ 0. 15. 15.]
#  [25.  0. 15.]
#  [ 0. 20.  0.]]
# asignación óptima: [(0, 1), (1, 0), (2, 2)]  costo 9
