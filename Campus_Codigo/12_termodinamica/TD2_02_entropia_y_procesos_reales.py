# Termodinámica · TD2 · Entropía y procesos reales
#
# EXPLICADO FÁCIL:
# La entropía mide el 'desorden' o, mejor, cuánta energía se vuelve menos útil. Un
# café caliente se enfría solo, pero nunca se calienta solo: esa dirección la marca la
# entropía.
#
# FÓRMULAS / SINTAXIS:
#   dS = δQ_rev/T
#   S_gen ≥ 0
#   Δs = cp ln(T₂/T₁) − R ln(P₂/P₁)
#   η_T = W_real/W_s

import math
Q, TH, TL = 1000.0, 500.0, 300.0
Sgen = Q*(1/TL - 1/TH)
print("entropía generada al pasar 1000 kJ de 500 K a 300 K:", round(Sgen,3), "kJ/K (>0: irreversible)")
cp, R = 1.005, 0.287
T1,T2,P1,P2 = 300, 560, 100, 800
ds = cp*math.log(T2/T1) - R*math.log(P2/P1)
print("Δs del aire en el compresor:", round(ds,4), "kJ/kg·K")

# --- RESULTADO ESPERADO ---
# entropía generada al pasar 1000 kJ de 500 K a 300 K: 1.333 kJ/K (>0: irreversible)
# Δs del aire en el compresor: 0.0305 kJ/kg·K
