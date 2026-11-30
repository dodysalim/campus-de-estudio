# Mecánica de Fluidos · MF3 · Bombas: curva del sistema, punto de operación y NPSH
#
# EXPLICADO FÁCIL:
# Una bomba y una tubería negocian: la bomba da energía según su curva y la tubería
# exige según su resistencia. Donde se cruzan está el punto de operación.
#
# FÓRMULAS / SINTAXIS:
#   H_sist = H_est + K Q²
#   Q ∝ N, H ∝ N², P ∝ N³
#   NPSH_d > NPSH_r
#   serie: ΣH
#   paralelo: ΣQ

import numpy as np
from scipy.optimize import brentq
H_bomba = lambda Q: 40 - 8000*Q**2          # m, Q en m³/s
H_sist  = lambda Q: 15 + 20000*Q**2
Q = brentq(lambda q: H_bomba(q)-H_sist(q), 0, 0.2)
print("punto de operación: Q =", round(Q*1000,2), "L/s  H =", round(H_sist(Q),2), "m")
r = 0.8   # variador al 80 %: la curva de la bomba se escala con las leyes de semejanza
H80 = lambda Q: 40*r**2 - 8000*Q**2
Q80 = brentq(lambda q: H80(q)-H_sist(q), 0, 0.2)
print("a 80 % de velocidad: Q =", round(Q80*1000,2), "L/s  H =", round(H_sist(Q80),2), "m")

# --- RESULTADO ESPERADO ---
# punto de operación: Q = 29.88 L/s  H = 32.86 m
# a 80 % de velocidad: Q = 19.46 L/s  H = 22.57 m
