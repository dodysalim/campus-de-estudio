# Machine Learning · ML1 · Regresión lineal
#
# EXPLICADO FÁCIL:
# Es trazar la mejor línea recta entre los puntos para predecir: a más metros de
# construcción, más precio.
#
# FÓRMULAS / SINTAXIS:
#   ŷ = β₀ + β₁x
#   MSE = (1/n)Σ(y−ŷ)²
#   R² = 1 − SSres/SStot
#   Ridge / Lasso

import numpy as np
from sklearn.linear_model import LinearRegression
m2 = np.array([[50],[70],[90],[110],[130]])
precio = np.array([60,80,105,120,148])
r = LinearRegression().fit(m2, precio)
print("pendiente:", round(r.coef_[0],3), "intercepto:", round(r.intercept_,2))
print("predicción 100 m²:", round(r.predict([[100]])[0],1), " R²:", round(r.score(m2, precio),3))

# --- RESULTADO ESPERADO ---
# pendiente: 1.08 intercepto: 5.4
# predicción 100 m²: 113.4  R²: 0.994
