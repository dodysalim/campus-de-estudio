# Refrigeración y Aire Acondicionado · RF5 · Mantenimiento, eficiencia y normas ambientales
#
# EXPLICADO FÁCIL:
# Un equipo limpio gasta menos, dura más y daña menos al ambiente. El mantenimiento
# preventivo sale más barato que la reparación.
#
# FÓRMULAS / SINTAXIS:
#   COP = Qe/W
#   EER = BTU/h/W
#   limpieza ⇒ menor presión de condensación

import math
kw_base = 1.0
for dT in (0, 5, 10):
    consumo = kw_base*(1.25**(dT/10))    # ≈ +25 % por cada 10 K
    print(f"+{dT:2d} K en condensación → consumo ≈ {consumo:.2f} kW")
print("COP de un sistema con Qe = 3,5 kW y W = 1,0 kW:", 3.5/1.0)

# --- RESULTADO ESPERADO ---
# + 0 K en condensación → consumo ≈ 1.00 kW
# + 5 K en condensación → consumo ≈ 1.12 kW
# +10 K en condensación → consumo ≈ 1.25 kW
# COP de un sistema con Qe = 3,5 kW y W = 1,0 kW: 3.5
