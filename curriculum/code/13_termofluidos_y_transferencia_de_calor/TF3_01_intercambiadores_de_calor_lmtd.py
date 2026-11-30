# Termofluidos y Transferencia de Calor · TF3 · Intercambiadores de calor: LMTD
#
# EXPLICADO FÁCIL:
# Un radiador, una caldera o un enfriador pasan calor de un fluido caliente a uno frío
# sin mezclarlos. Hay que saber qué tan grande debe ser.
#
# FÓRMULAS / SINTAXIS:
#   Q = ṁ cp ΔT
#   Q = U A ΔT_ml F
#   ΔT_ml = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂)

import math
m_c, cp_c, Tc_in, Tc_out = 2.0, 4180, 90.0, 60.0
Q = m_c*cp_c*(Tc_in-Tc_out)
Tf_in, Tf_out = 20.0, 45.0
dT1, dT2 = Tc_in-Tf_out, Tc_out-Tf_in          # contraflujo
lmtd = (dT1-dT2)/math.log(dT1/dT2)
U = 800.0
A = Q/(U*lmtd)
print(f"Q = {Q/1000:.1f} kW  ΔT_ml = {lmtd:.2f} K  área requerida = {A:.2f} m²")

# --- RESULTADO ESPERADO ---
# Q = 250.8 kW  ΔT_ml = 42.45 K  área requerida = 7.38 m²
