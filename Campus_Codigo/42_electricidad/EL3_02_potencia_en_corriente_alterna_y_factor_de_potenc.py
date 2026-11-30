# Electricidad · EL3 · Potencia en corriente alterna y factor de potencia
#
# EXPLICADO FÁCIL:
# No toda la corriente que pide una máquina hace trabajo útil: parte solo va y viene
# para magnetizar. El factor de potencia mide qué tan bien se aprovecha.
#
# FÓRMULAS / SINTAXIS:
#   S = V·I
#   P = S·cosφ
#   Q = S·senφ
#   S² = P² + Q²
#   fp = P/S

import math
V, I, fp = 120, 10, 0.8
S = V*I
P = S*fp
Q = math.sqrt(S**2-P**2)
print("S =", S, "VA  P =", P, "W  Q =", round(Q,1), "var")
print("Ángulo φ =", round(math.degrees(math.acos(fp)),1), "°")

# --- RESULTADO ESPERADO ---
# S = 1200 VA  P = 960.0 W  Q = 720.0 var
# Ángulo φ = 36.9 °
