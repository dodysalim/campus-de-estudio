# Estadística · ES2 · Intervalos de confianza
#
# EXPLICADO FÁCIL:
# En vez de afirmar 'el promedio es 72', dices 'estoy 95 % seguro de que está entre 69
# y 75'. Es honesto sobre la incertidumbre.
#
# FÓRMULAS / SINTAXIS:
#   x̄ ± t·s/√n
#   p̂ ± z√(p̂(1−p̂)/n)
#   n = (zσ/E)²
#   IC más ancho con más confianza

import numpy as np
from scipy import stats
x = np.array([72,75,68,71,74,70,73,69,76,72])
print("IC 95 % para μ:", [round(float(v),2) for v in stats.t.interval(0.95, len(x)-1, x.mean(), stats.sem(x))])
p, n = 0.54, 1000
E = 1.96*(p*(1-p)/n)**.5
print(f"encuesta: {p:.0%} ± {E:.1%}")
print("n necesario para ±3 % con 95 %:", int(np.ceil((1.96/0.03)**2*0.25)))

# --- RESULTADO ESPERADO ---
# IC 95 % para μ: [70.15, 73.85]
# encuesta: 54% ± 3.1%
# n necesario para ±3 % con 95 %: 1068
