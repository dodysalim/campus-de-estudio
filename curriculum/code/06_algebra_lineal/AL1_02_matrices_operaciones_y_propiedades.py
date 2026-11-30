# Álgebra Lineal · AL1 · Matrices: operaciones y propiedades
#
# EXPLICADO FÁCIL:
# Una matriz es una tabla de números que representa un sistema, una transformación o
# los datos de una empresa. Multiplicar matrices es combinar filas con columnas.
#
# FÓRMULAS / SINTAXIS:
#   (AB)ᵢⱼ = Σ aᵢₖ bₖⱼ
#   AB ≠ BA
#   (AB)ᵀ = BᵀAᵀ
#   QᵀQ = I
#   traza

import numpy as np
A = np.array([[1,2],[3,4]]); B = np.array([[0,1],[1,0]])
print("AB =", (A@B).tolist(), " BA =", (B@A).tolist(), "→ no conmutativo")
print("Aᵀ =", A.T.tolist(), " traza =", np.trace(A))
print("(AB)ᵀ = BᵀAᵀ:", np.array_equal((A@B).T, B.T@A.T))

# --- RESULTADO ESPERADO ---
# AB = [[2, 1], [4, 3]]  BA = [[3, 4], [1, 2]] → no conmutativo
# Aᵀ = [[1, 3], [2, 4]]  traza = 5
# (AB)ᵀ = BᵀAᵀ: True
