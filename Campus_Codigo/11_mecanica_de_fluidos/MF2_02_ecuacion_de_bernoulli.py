# Mecánica de Fluidos · MF2 · Ecuación de Bernoulli
#
# EXPLICADO FÁCIL:
# Es la conservación de la energía para fluidos: la energía de un trocito de agua se
# reparte entre presión, velocidad y altura; si una sube, otra baja.
#
# FÓRMULAS / SINTAXIS:
#   P + ½ρv² + ρgz = cte
#   Torricelli: v = √(2gh)
#   Venturi: ΔP = ½ρ(v₂² − v₁²)

import math
g = 9.81
h = 2.5
print("velocidad de salida (Torricelli):", round(math.sqrt(2*g*h),2), "m/s")
rho, v1, v2 = 1000, 2.0, 8.0
print("caída de presión en el Venturi:", round(0.5*rho*(v2**2 - v1**2)/1000,1), "kPa")

# --- RESULTADO ESPERADO ---
# velocidad de salida (Torricelli): 7.0 m/s
# caída de presión en el Venturi: 30.0 kPa
