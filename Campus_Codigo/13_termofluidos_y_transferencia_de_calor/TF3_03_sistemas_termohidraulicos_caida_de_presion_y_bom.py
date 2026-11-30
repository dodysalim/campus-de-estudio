# Termofluidos y Transferencia de Calor · TF3 · Sistemas termohidráulicos: caída de presión y bombeo del intercambiador
#
# EXPLICADO FÁCIL:
# Un intercambiador no solo transfiere calor: obliga al fluido a pasar por tubos, y
# eso cuesta energía de bombeo. Más transferencia suele significar más caída de
# presión.
#
# FÓRMULAS / SINTAXIS:
#   ΔP = f(L/D)ρv²/2
#   P_bombeo = ṁΔP/(ρη)
#   v_agua óptima ≈ 1–3 m/s

import math
rho, mu, cp, k = 998, 1.0e-3, 4180, 0.6
D, L = 0.02, 5.0
for v in (0.8, 1.5, 3.0):
    Re = rho*v*D/mu; Pr = mu*cp/k
    h = 0.023*Re**0.8*Pr**0.4*k/D
    f = 0.316*Re**-0.25
    dP = f*(L/D)*rho*v**2/2
    print(f"v={v} m/s  h={h:5.0f} W/m²K  ΔP={dP/1000:5.1f} kPa  potencia ∝ v³ = {v**3:5.1f}")

# --- RESULTADO ESPERADO ---
# v=0.8 m/s  h= 3457 W/m²K  ΔP=  2.2 kPa  potencia ∝ v³ =   0.5
# v=1.5 m/s  h= 5716 W/m²K  ΔP=  6.7 kPa  potencia ∝ v³ =   3.4
# v=3.0 m/s  h= 9951 W/m²K  ΔP= 22.7 kPa  potencia ∝ v³ =  27.0
