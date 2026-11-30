# Mecánica de Fluidos · MF3 · Flujo en canales abiertos y análisis dimensional
#
# EXPLICADO FÁCIL:
# El río y la acequia no están llenos ni a presión: el agua fluye por gravedad con una
# superficie libre. Y para ensayar en modelo a escala, se usan números sin
# dimensiones.
#
# FÓRMULAS / SINTAXIS:
#   v = (1/n) R_h^(2/3) S^(1/2)
#   R_h = A/P_m
#   Fr = v/√(g y)
#   teorema Π
#   semejanza

import math
b, y, n, S, g = 3.0, 1.2, 0.015, 0.001, 9.81
A = b*y; Pm = b + 2*y; Rh = A/Pm
v = (1/n)*Rh**(2/3)*S**0.5
print("radio hidráulico:", round(Rh,3), "m  velocidad:", round(v,2), "m/s  caudal:", round(v*A,2), "m³/s")
Fr = v/math.sqrt(g*y); print("Froude:", round(Fr,2), "→", "subcrítico" if Fr<1 else "supercrítico")

# --- RESULTADO ESPERADO ---
# radio hidráulico: 0.667 m  velocidad: 1.61 m/s  caudal: 5.79 m³/s
# Froude: 0.47 → subcrítico
