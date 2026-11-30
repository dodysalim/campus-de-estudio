# Mecánica de Fluidos · MF2 · Medición de caudal: Venturi, orificio, rotámetro
#
# EXPLICADO FÁCIL:
# Para saber cuánta agua pasa por un tubo, se mide una diferencia de presión y se
# deduce el caudal.
#
# FÓRMULAS / SINTAXIS:
#   Q = C_d A₂ √[2ΔP/(ρ(1−β⁴))]
#   β = d₂/d₁

import math
rho, dP = 1000, 20000      # Pa
d1, d2, Cd = 0.10, 0.05, 0.98
beta = d2/d1; A2 = math.pi*d2**2/4
Q = Cd*A2*math.sqrt(2*dP/(rho*(1-beta**4)))
print("caudal por Venturi:", round(Q*1000,2), "L/s")

# --- RESULTADO ESPERADO ---
# caudal por Venturi: 12.57 L/s
