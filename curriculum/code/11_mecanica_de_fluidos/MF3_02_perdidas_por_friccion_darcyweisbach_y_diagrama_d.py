# Mecánica de Fluidos · MF3 · Pérdidas por fricción: Darcy–Weisbach y diagrama de Moody
#
# EXPLICADO FÁCIL:
# El agua roza con las paredes del tubo y pierde energía, como un auto que frena en un
# camino de tierra. A mayor longitud, velocidad y rugosidad, más pérdida.
#
# FÓRMULAS / SINTAXIS:
#   h_f = f (L/D) v²/2g
#   Haaland
#   h_m = K v²/2g
#   h_L = h_f + Σh_m

import math
rho, mu, g = 1000, 1.0e-3, 9.81
D, L, eps, v = 0.05, 100, 4.6e-5, 2.0
Re = rho*v*D/mu
f = (-1.8*math.log10((eps/D/3.7)**1.11 + 6.9/Re))**-2
hf = f*(L/D)*v**2/(2*g)
hm = (0.9*2 + 10)*v**2/(2*g)   # dos codos K=0.9 y una válvula K=10
print("Re =", round(Re), " f =", round(f,4))
print("pérdida por fricción:", round(hf,2), "m   menores:", round(hm,2), "m   total:", round(hf+hm,2), "m")

# --- RESULTADO ESPERADO ---
# Re = 100000  f = 0.0217
# pérdida por fricción: 8.84 m   menores: 2.41 m   total: 11.25 m
