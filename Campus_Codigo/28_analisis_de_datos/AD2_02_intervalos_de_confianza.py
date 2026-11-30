# Análisis de Datos · AD2 · Intervalos de confianza
#
# EXPLICADO FÁCIL:
# En vez de decir 'el promedio es exactamente 72', dices 'estoy bastante seguro de que
# está entre 68 y 76'. Es más honesto.
#
# FÓRMULAS / SINTAXIS:
#   x̄ ± t·s/√n
#   p̂ ± z·√(p̂(1−p̂)/n)
#   z95 = 1,96

import numpy as np
from scipy import stats
x = np.array([68,74,71,69,77,73,70,75])
m, ee = x.mean(), stats.sem(x)
print(stats.t.interval(0.95, len(x)-1, loc=m, scale=ee))
p, n = 0.42, 400
print(round(p-1.96*(p*(1-p)/n)**.5,3), round(p+1.96*(p*(1-p)/n)**.5,3))

# --- RESULTADO ESPERADO ---
# (np.float64(69.50260002658133), np.float64(74.74739997341867))
# 0.372 0.468
