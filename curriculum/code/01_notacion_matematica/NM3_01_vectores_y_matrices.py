# Notación Matemática · NM3 · Vectores y matrices
#
# EXPLICADO FÁCIL:
# Un vector es una lista de números con dirección (como «3 pasos al este y 4 al
# norte»); una matriz es una tabla de números.
#
# FÓRMULAS / SINTAXIS:
#   ‖v‖ = √(v₁² + v₂²)
#   u
#   v = Σ uᵢvᵢ
#   Aᵀ
#   A⁻¹
#   det(A)

import numpy as np
v = np.array([3, 4]); u = np.array([1, 2])
A = np.array([[2, 1], [1, 3]])
print("‖v‖ =", float(np.linalg.norm(v)))
print("u · v =", int(u @ v))
print("Aᵀ =", A.T.tolist())
print("det(A) =", round(float(np.linalg.det(A)), 2))
print("A·A⁻¹ =", (np.round(A @ np.linalg.inv(A), 2) + 0.0).tolist())

# --- RESULTADO ESPERADO ---
# ‖v‖ = 5.0
# u · v = 11
# Aᵀ = [[2, 1], [1, 3]]
# det(A) = 5.0
# A·A⁻¹ = [[1.0, 0.0], [0.0, 1.0]]
