# Cálculo Multivariable · CM1 · Rectas, planos y superficies cuádricas
#
# EXPLICADO FÁCIL:
# En 3D, una recta se describe con un punto y una dirección; un plano, con un punto y
# una flecha perpendicular (su normal).
#
# FÓRMULAS / SINTAXIS:
#   r(t) = r₀ + tv
#   n·(r − r₀) = 0
#   d = |n·(P − r₀)|/‖n‖
#   cilíndricas
#   esféricas

import numpy as np
r0, n = np.array([1,0,0]), np.array([1,2,2])      # plano x + 2y + 2z = 1
P = np.array([3,4,1])
d = abs(n@(P-r0))/np.linalg.norm(n)
print("distancia del punto al plano:", round(d,3))
v = np.array([2,1,-1]); t = 1.5
print("punto de la recta en t=1.5:", r0 + t*v)

# --- RESULTADO ESPERADO ---
# distancia del punto al plano: 4.0
# punto de la recta en t=1.5: [ 4.   1.5 -1.5]
