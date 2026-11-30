# Álgebra Lineal · AL1 · Factorización LU y eficiencia numérica
#
# EXPLICADO FÁCIL:
# Resolver muchos sistemas con la misma matriz y distintos lados derechos es como
# tener la receta preparada: se factoriza una vez y se reutiliza.
#
# FÓRMULAS / SINTAXIS:
#   A = LU
#   PA = LU
#   Cholesky A = LLᵀ
#   κ(A) = ‖A‖‖A⁻¹‖
#   costo (2/3)n³

import numpy as np, scipy.linalg as la
A = np.array([[2.,1,1],[4,3,3],[8,7,9]]); b = np.array([4.,10,24])
P,L,U = la.lu(A)
print("L =", L.round(2).tolist()); print("U =", U.round(2).tolist())
print("solución:", la.solve(A,b))
H = np.array([[1,1],[1,1.0001]]); print("κ(H) =", f"{np.linalg.cond(H):.1e}", "→ muy mal condicionada")

# --- RESULTADO ESPERADO ---
# L = [[1.0, 0.0, 0.0], [0.25, 1.0, 0.0], [0.5, 0.67, 1.0]]
# U = [[8.0, 7.0, 9.0], [0.0, -0.75, -1.25], [0.0, 0.0, -0.67]]
# solución: [1. 1. 1.]
# κ(H) = 4.0e+04 → muy mal condicionada
