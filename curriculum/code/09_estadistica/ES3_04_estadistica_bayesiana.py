# Estadística · ES3 · Estadística bayesiana
#
# EXPLICADO FÁCIL:
# En vez de partir de cero cada vez, una persona bayesiana empieza con una creencia (a
# priori), la actualiza con los datos y obtiene una creencia mejorada (a posteriori).
#
# FÓRMULAS / SINTAXIS:
#   p(θ|x) ∝ p(x|θ)p(θ)
#   Beta(a,b) + k éxitos → Beta(a+k, b+n−k)
#   intervalo creíble
#   MCMC

import numpy as np
from scipy import stats
a, b = 1, 1                       # prior uniforme
kA, nA, kB, nB = 120, 1000, 150, 1000
pA, pB = stats.beta(a+kA, b+nA-kA), stats.beta(a+kB, b+nB-kB)
print("intervalo creíble 95 % A:", [round(float(v),4) for v in pA.interval(0.95)])
rng = np.random.default_rng(0)
print("P(B mejor que A) ≈", round((pB.rvs(100000,random_state=rng) > pA.rvs(100000,random_state=rng)).mean(),3))

# --- RESULTADO ESPERADO ---
# intervalo creíble 95 % A: [0.1013, 0.1416]
# P(B mejor que A) ≈ 0.974
