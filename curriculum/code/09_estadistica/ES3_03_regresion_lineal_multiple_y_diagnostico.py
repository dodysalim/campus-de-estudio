# Estadística · ES3 · Regresión lineal, múltiple y diagnóstico
#
# EXPLICADO FÁCIL:
# La regresión explica una variable con otras. Los diagnósticos revisan si el modelo
# es confiable o si hay trampas escondidas.
#
# FÓRMULAS / SINTAXIS:
#   β̂ = (XᵀX)⁻¹Xᵀy
#   R²
#   R² ajustado
#   VIF
#   distancia de Cook
#   homocedasticidad

import numpy as np
from scipy import stats
rng = np.random.default_rng(0)
x = rng.uniform(0,10,50); y = 3 + 2*x + rng.normal(0,2,50)
r = stats.linregress(x,y)
print(f"y = {r.intercept:.2f} + {r.slope:.2f}x   R² = {r.rvalue**2:.3f}   p(pendiente) = {r.pvalue:.1e}")
res = y - (r.intercept + r.slope*x)
print("media de residuos ≈", round(res.mean(),4), "  Shapiro p =", round(stats.shapiro(res).pvalue,3), "(>0.05: normalidad plausible)")

# --- RESULTADO ESPERADO ---
# y = 2.51 + 2.10x   R² = 0.904   p(pendiente) = 4.0e-26
# media de residuos ≈ 0.0   Shapiro p = 0.428 (>0.05: normalidad plausible)
