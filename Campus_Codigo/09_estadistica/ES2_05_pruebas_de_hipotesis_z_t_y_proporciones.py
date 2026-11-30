# Estadística · ES2 · Pruebas de hipótesis: z, t y proporciones
#
# EXPLICADO FÁCIL:
# Pruebas de hipótesis es un juicio: partes de 'no hay efecto' y solo lo rechazas si
# los datos serían muy raros bajo esa suposición.
#
# FÓRMULAS / SINTAXIS:
#   t = (x̄−μ₀)/(s/√n)
#   z = (p̂−p₀)/√(p₀(1−p₀)/n)
#   p < α → rechazar H₀
#   potencia = 1 − β

import numpy as np
from scipy import stats
x = np.array([51.2,49.8,52.5,50.9,53.1,51.7,52.0,50.4])
t, p = stats.ttest_1samp(x, 50)
print(f"H0: μ=50 → t={t:.2f}, p={p:.4f}", "→ rechazar H0" if p<0.05 else "→ no rechazar")
a, b = [12,14,13,15,16], [17,18,16,19,20]
t2, p2 = stats.ttest_ind(a, b, equal_var=False); print(f"dos muestras: t={t2:.2f}, p={p2:.4f}")

# --- RESULTADO ESPERADO ---
# H0: μ=50 → t=3.75, p=0.0072 → rechazar H0
# dos muestras: t=-4.00, p=0.0039
