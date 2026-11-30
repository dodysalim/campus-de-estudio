# Termofluidos y Transferencia de Calor · TF1 · Aletas y superficies extendidas
#
# EXPLICADO FÁCIL:
# Los radiadores de un motor o los disipadores de un computador tienen láminas para
# exponer más superficie al aire y soltar más calor.
#
# FÓRMULAS / SINTAXIS:
#   m = √(hP/(kA_c))
#   q_aleta larga = √(hPkA_c)(T_b − T_∞)
#   η_f = q/q_ideal
#   ε_f = q_aleta/q_sin

import math
k, h, D, Tb, Tinf = 200.0, 25.0, 0.01, 100.0, 25.0   # aluminio, aire, aleta cilíndrica
P, Ac = math.pi*D, math.pi*D**2/4
m = math.sqrt(h*P/(k*Ac))
q = math.sqrt(h*P*k*Ac)*(Tb-Tinf)
q_sin = h*Ac*(Tb-Tinf)
print(f"m = {m:.2f} 1/m  q con aleta larga = {q:.2f} W  sin aleta = {q_sin:.3f} W  efectividad = {q/q_sin:.1f}")

# --- RESULTADO ESPERADO ---
# m = 7.07 1/m  q con aleta larga = 8.33 W  sin aleta = 0.147 W  efectividad = 56.6
