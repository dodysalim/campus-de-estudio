# Álgebra Lineal · AL2 · Ortogonalidad, proyecciones y mínimos cuadrados
#
# EXPLICADO FÁCIL:
# Cuando un sistema no tiene solución exacta (más datos que incógnitas), buscas la
# 'mejor aproximación': proyectar el resultado sobre lo que sí es posible. Es la base
# de la regresión.
#
# FÓRMULAS / SINTAXIS:
#   AᵀAx̂ = Aᵀb
#   p = A(AᵀA)⁻¹Aᵀb
#   A = QR
#   residuo ⊥ Col A

import numpy as np
x = np.array([1,2,3,4,5]); y = np.array([2.1,3.9,6.2,7.8,10.1])
A = np.column_stack([np.ones_like(x), x])
xhat = np.linalg.solve(A.T@A, A.T@y)
print("recta de mínimos cuadrados: y =", xhat.round(3)[0], "+", xhat.round(3)[1], "x")
res = y - A@xhat; print("residuo ⊥ columnas:", np.allclose(A.T@res, 0))

# --- RESULTADO ESPERADO ---
# recta de mínimos cuadrados: y = 0.05 + 1.99 x
# residuo ⊥ columnas: True
