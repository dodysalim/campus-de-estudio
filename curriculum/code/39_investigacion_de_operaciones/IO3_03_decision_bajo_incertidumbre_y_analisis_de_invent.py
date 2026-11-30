# Investigación de Operaciones · IO3 · Decisión bajo incertidumbre y análisis de inventarios
#
# EXPLICADO FÁCIL:
# Cuando no sabes qué pasará, comparas alternativas con probabilidades o criterios
# según tu actitud ante el riesgo.
#
# FÓRMULAS / SINTAXIS:
#   VE = Σ p·pago
#   EVPI
#   F(Q*) = Cu/(Cu+Co)

import numpy as np
from scipy.stats import norm
pagos = np.array([[100,60,20],[70,70,50],[40,40,40]])   # filas: decisiones; columnas: estados
p = np.array([0.3,0.5,0.2])
print("valor esperado por decisión:", pagos@p)
print("maximin elige fila:", pagos.min(axis=1).argmax()+1, "  maximax:", pagos.max(axis=1).argmax()+1)
ev_perfecta = (pagos.max(axis=0)*p).sum(); print("EVPI =", ev_perfecta - (pagos@p).max())
Cu, Co, mu, sig = 6, 4, 100, 20
print("vendedor de periódicos Q* =", round(float(norm.ppf(Cu/(Cu+Co), mu, sig)),1))

# --- RESULTADO ESPERADO ---
# valor esperado por decisión: [64. 66. 40.]
# maximin elige fila: 2   maximax: 1
# EVPI = 9.0
# vendedor de periódicos Q* = 105.1
