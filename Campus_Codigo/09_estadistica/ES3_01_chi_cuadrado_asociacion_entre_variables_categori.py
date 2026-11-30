# Estadística · ES3 · Chi-cuadrado: asociación entre variables categóricas
#
# EXPLICADO FÁCIL:
# ¿Fumar y enfermedad pulmonar están relacionados? Se compara lo observado en una
# tabla con lo que se esperaría si no hubiera relación.
#
# FÓRMULAS / SINTAXIS:
#   χ² = Σ(O−E)²/E
#   gl = (f−1)(c−1)
#   E = (total fila × total col)/N

import numpy as np
from scipy import stats
tabla = np.array([[30, 20],[25, 75]])       # filas: grupo A/B; columnas: compró / no compró
chi2, p, gl, esp = stats.chi2_contingency(tabla)
print(f"χ² = {chi2:.2f}  gl = {gl}  p = {p:.4f}")
print("esperados:", esp.round(1).tolist())
v = (chi2/tabla.sum())**.5; print("V de Cramér ≈", round(v,2))

# --- RESULTADO ESPERADO ---
# χ² = 16.11  gl = 1  p = 0.0001
# esperados: [[18.3, 31.7], [36.7, 63.3]]
# V de Cramér ≈ 0.33
