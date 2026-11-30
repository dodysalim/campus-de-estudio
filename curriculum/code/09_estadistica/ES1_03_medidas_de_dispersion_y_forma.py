# Estadística · ES1 · Medidas de dispersión y forma
#
# EXPLICADO FÁCIL:
# Dos ciudades pueden tener 20 °C de promedio, pero una varía entre 19 y 21 y la otra
# entre 5 y 35. La dispersión cuenta esa diferencia.
#
# FÓRMULAS / SINTAXIS:
#   s² = Σ(x−x̄)²/(n−1)
#   CV = s/x̄
#   z = (x−x̄)/s
#   68–95–99,7
#   Chebyshev 1 − 1/k²

import numpy as np
A = np.array([19,20,20,21,20]); B = np.array([5,12,20,28,35])
for n,d in (("A",A),("B",B)):
    print(n, "media", d.mean(), "s =", round(d.std(ddof=1),2), "CV =", round(d.std(ddof=1)/d.mean()*100,1), "%")
z = (130-100)/15; print("z de CI 130 (μ=100, σ=15):", z)

# --- RESULTADO ESPERADO ---
# A media 20.0 s = 0.71 CV = 3.5 %
# B media 20.0 s = 12.02 CV = 60.1 %
# z de CI 130 (μ=100, σ=15): 2.0
