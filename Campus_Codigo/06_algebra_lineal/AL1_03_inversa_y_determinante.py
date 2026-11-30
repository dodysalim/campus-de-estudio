# Álgebra Lineal · AL1 · Inversa y determinante
#
# EXPLICADO FÁCIL:
# La inversa 'deshace' lo que hizo la matriz, como el botón deshacer. El determinante
# dice cuánto la matriz estira o encoge el área y si se puede deshacer o no.
#
# FÓRMULAS / SINTAXIS:
#   AA⁻¹ = I
#   det A ≠ 0 ⇔ invertible
#   det(AB) = det A det B
#   |det| = factor de área
#   A⁻¹ = adj(A)/det A

import numpy as np
A = np.array([[4,7],[2,6]])
print("det A =", round(np.linalg.det(A),3))
Ai = np.linalg.inv(A); print("A⁻¹ =", Ai.round(3).tolist())
print("A A⁻¹ = I:", np.allclose(A@Ai, np.eye(2)))
S = np.array([[1,2],[2,4]]); print("det de una matriz singular =", round(np.linalg.det(S),10))

# --- RESULTADO ESPERADO ---
# det A = 10.0
# A⁻¹ = [[0.6, -0.7], [-0.2, 0.4]]
# A A⁻¹ = I: True
# det de una matriz singular = 0.0
