# Mecánica de Fluidos · MF2 · Caudal y ecuación de continuidad
#
# EXPLICADO FÁCIL:
# Si aprietas la manguera con el dedo, el agua sale más rápido: la misma cantidad de
# agua por segundo pasa por una abertura más pequeña.
#
# FÓRMULAS / SINTAXIS:
#   Q = A v
#   ṁ = ρ A v
#   A₁v₁ = A₂v₂

import math
d1, d2, v1 = 0.10, 0.05, 2.0   # diámetros (m), velocidad en 1 (m/s)
A = lambda d: math.pi*d**2/4
Q = A(d1)*v1
v2 = Q/A(d2)
print("caudal:", round(Q*1000,2), "L/s")
print("velocidad en la sección estrecha:", round(v2,2), "m/s")

# --- RESULTADO ESPERADO ---
# caudal: 15.71 L/s
# velocidad en la sección estrecha: 8.0 m/s
