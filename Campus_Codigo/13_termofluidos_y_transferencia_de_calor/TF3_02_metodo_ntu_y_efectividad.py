# Termofluidos y Transferencia de Calor · TF3 · Método ε-NTU y efectividad
#
# EXPLICADO FÁCIL:
# A veces ya tienes el intercambiador y quieres saber cuánto calor entregará con sus
# temperaturas de entrada: el método NTU lo calcula sin iterar.
#
# FÓRMULAS / SINTAXIS:
#   NTU = UA/C_min
#   ε = Q/Q_máx
#   ε_contraflujo(NTU, C_r)
#   Q = ε C_min ΔT_ent

import math
UA, Cc, Cf = 2400.0, 8360.0, 5000.0         # W/K
Cmin, Cmax = min(Cc,Cf), max(Cc,Cf); Cr = Cmin/Cmax; NTU = UA/Cmin
eps = (1-math.exp(-NTU*(1-Cr)))/(1-Cr*math.exp(-NTU*(1-Cr)))
Q = eps*Cmin*(90-20)
print(f"NTU = {NTU:.3f}  Cr = {Cr:.3f}  ε = {eps:.3f}  Q = {Q/1000:.1f} kW")
print("temperatura de salida del fluido frío:", round(20+Q/Cf,1), "°C")

# --- RESULTADO ESPERADO ---
# NTU = 0.480  Cr = 0.598  ε = 0.346  Q = 121.2 kW
# temperatura de salida del fluido frío: 44.2 °C
