# Álgebra Lineal · AL2 · Transformaciones lineales y matrices
#
# EXPLICADO FÁCIL:
# Rotar, estirar, reflejar o proyectar una imagen son transformaciones lineales: cada
# una se puede guardar como una matriz.
#
# FÓRMULAS / SINTAXIS:
#   T(u+v) = T(u)+T(v)
#   rotación [cos θ −sen θ; sen θ cos θ]
#   composición = producto
#   A′ = P⁻¹AP

import numpy as np
th = np.radians(90)
R = np.array([[np.cos(th), -np.sin(th)],[np.sin(th), np.cos(th)]])
S = np.array([[1,0],[0,2]])
v = np.array([1,0])
print("rotar 90°:", (R@v).round(3), " luego estirar y ×2:", (S@R@v).round(3))
print("orden importa:", (R@S@v).round(3))

# --- RESULTADO ESPERADO ---
# rotar 90°: [0. 1.]  luego estirar y ×2: [0. 2.]
# orden importa: [0. 1.]
