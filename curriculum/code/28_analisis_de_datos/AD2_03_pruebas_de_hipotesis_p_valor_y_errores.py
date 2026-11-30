# Análisis de Datos · AD2 · Pruebas de hipótesis: p-valor y errores
#
# EXPLICADO FÁCIL:
# Un juicio: se presume inocente (H₀) y se busca evidencia. El p-valor dice qué tan
# raras serían las pruebas si el acusado fuera inocente.
#
# FÓRMULAS / SINTAXIS:
#   H₀ / H₁
#   α = 0,05
#   p-valor
#   error I y II
#   potencia
#   tamaño del efecto (d de Cohen)

import numpy as np
from scipy import stats
a = np.array([12.1,11.8,12.5,12.0,11.9,12.3])
b = np.array([12.9,13.1,12.7,13.4,12.8,13.0])
t, p = stats.ttest_ind(a, b)
print("t =", round(t,2), " p =", round(p,5))
d = (b.mean()-a.mean())/np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2)
print("d de Cohen =", round(d,2))

# --- RESULTADO ESPERADO ---
# t = -6.01  p = 0.00013
# d de Cohen = 3.47
