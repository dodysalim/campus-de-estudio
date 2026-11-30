# Finanzas · FI2 · VAN, TIR y periodo de recuperación
#
# EXPLICADO FÁCIL:
# Antes de invertir preguntas: lo que voy a recibir en el futuro, traído a hoy, ¿vale
# más que lo que pongo ahora?
#
# FÓRMULAS / SINTAXIS:
#   VAN = −I0 + ΣFC/(1+k)^t
#   TIR: VAN = 0
#   payback

from scipy.optimize import brentq
flujos = [-10000, 3500, 4000, 4500, 3000]
k = 0.10
van = lambda r: sum(f/(1+r)**t for t,f in enumerate(flujos))
print("VAN al 10 %:", round(van(k),2))
print("TIR:", round(brentq(van, 0.0, 1.0),4))
acum = 0
for t,f in enumerate(flujos):
    acum += f
    print(f"año {t}: flujo {f:6d} acumulado {acum:6d}")

# --- RESULTADO ESPERADO ---
# VAN al 10 %: 1917.56
# TIR: 0.1864
# año 0: flujo -10000 acumulado -10000
# año 1: flujo   3500 acumulado  -6500
# año 2: flujo   4000 acumulado  -2500
# año 3: flujo   4500 acumulado   2000
# año 4: flujo   3000 acumulado   5000
