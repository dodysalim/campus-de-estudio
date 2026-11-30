# Termodinámica · TD3 · Mezclas aire–vapor: psicrometría
#
# EXPLICADO FÁCIL:
# El aire siempre trae algo de vapor de agua. Cuánta humedad tiene decide si hay
# confort, si se forma rocío y cuánto cuesta acondicionarlo.
#
# FÓRMULAS / SINTAXIS:
#   φ = P_v/P_sat
#   ω = 0,622 P_v/(P − P_v)
#   h = 1,005T + ω(2501 + 1,86T)

import math
def psat(T):   # kPa, ecuación de Antoine aproximada (T en °C)
    return 0.61078*math.exp(17.27*T/(T+237.3))
T, phi, P = 30.0, 0.60, 101.325
Pv = phi*psat(T)
w = 0.622*Pv/(P-Pv)
h = 1.005*T + w*(2501+1.86*T)
Tr = 237.3*math.log(Pv/0.61078)/(17.27-math.log(Pv/0.61078))
print(f"ω = {w:.4f} kg/kg  h = {h:.1f} kJ/kg  T rocío = {Tr:.1f} °C")

# --- RESULTADO ESPERADO ---
# ω = 0.0160 kg/kg  h = 71.1 kJ/kg  T rocío = 21.4 °C
