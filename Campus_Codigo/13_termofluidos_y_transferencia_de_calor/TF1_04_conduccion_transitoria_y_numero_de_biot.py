# Termofluidos y Transferencia de Calor · TF1 · Conducción transitoria y número de Biot
#
# EXPLICADO FÁCIL:
# Una papa recién sacada del horno se enfría con el tiempo: su temperatura no es
# constante. Si es pequeña o conduce bien, toda se enfría pareja.
#
# FÓRMULAS / SINTAXIS:
#   Bi = hL_c/k
#   T(t) = T_∞ + (T_i − T_∞)e^(−t/τ)
#   τ = ρVc/(hA)
#   Fo = αt/L²

import math
rho, c, k, h, D = 7800, 480, 45, 60, 0.02     # esfera de acero
V, A = math.pi*D**3/6, math.pi*D**2
Lc = V/A; Bi = h*Lc/k; tau = rho*V*c/(h*A)
print(f"Bi = {Bi:.4f} (<0.1 → capacidad concentrada)  τ = {tau:.0f} s")
Ti, Tinf = 400.0, 25.0
for t in (60, 120, 300):
    print(f"t = {t:3d} s  T = {Tinf + (Ti-Tinf)*math.exp(-t/tau):.1f} °C")

# --- RESULTADO ESPERADO ---
# Bi = 0.0044 (<0.1 → capacidad concentrada)  τ = 208 s
# t =  60 s  T = 306.0 °C
# t = 120 s  T = 235.6 °C
# t = 300 s  T = 113.6 °C
