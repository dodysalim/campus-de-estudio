# Termodinámica · TD1 · Gas ideal y sus procesos
#
# EXPLICADO FÁCIL:
# Un gas ideal es un modelo simple de moléculas diminutas que casi no se atraen.
# Funciona bien para el aire a presión y temperatura normales.
#
# FÓRMULAS / SINTAXIS:
#   PV = mRT
#   PVᵞ = cte (adiabático)
#   W_isot = mRT ln(V₂/V₁)
#   W_isobárico = PΔV

import math
R, T, m = 0.287, 300.0, 1.0    # kJ/kg·K, K, kg de aire
V1, V2 = 0.861, 0.2
W = m*R*T*math.log(V2/V1)
print("trabajo isotérmico:", round(W,1), "kJ (negativo = se comprime)")
T2 = T*(V1/V2)**0.4
print("T final adiabática:", round(T2,1), "K  (", round(T2-273.15,1), "°C )")

# --- RESULTADO ESPERADO ---
# trabajo isotérmico: -125.7 kJ (negativo = se comprime)
# T final adiabática: 537.9 K  ( 264.8 °C )
