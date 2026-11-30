# Electricidad · EL4 · Sistemas trifásicos
#
# EXPLICADO FÁCIL:
# Tres tensiones iguales desfasadas un tercio de ciclo: con ellas se mueve un motor
# grande con suavidad y se transporta más potencia con menos cobre.
#
# FÓRMULAS / SINTAXIS:
#   VL = √3·Vf (Y)
#   P = √3·VL·IL·cosφ
#   S = √3·VL·IL

import math
VL, IL, fp = 220, 12, 0.85
S = math.sqrt(3)*VL*IL
P = S*fp
print("S =", round(S), "VA   P =", round(P), "W")
print("Tensión de fase en estrella de 208 V de línea:", round(208/math.sqrt(3),1), "V")

# --- RESULTADO ESPERADO ---
# S = 4573 VA   P = 3887 W
# Tensión de fase en estrella de 208 V de línea: 120.1 V
