# Economía · EC3 · Econometría básica y economía aplicada
#
# EXPLICADO FÁCIL:
# Los economistas usan datos para comprobar qué relaciones existen: por ejemplo,
# cuánto sube el consumo cuando sube el ingreso.
#
# FÓRMULAS / SINTAXIS:
#   y = β0 + β1x + ε
#   R²
#   MCO
#   diferencias en diferencias

import numpy as np
rng = np.random.default_rng(0)
ingreso = rng.uniform(300, 2000, 100)
consumo = 80 + 0.7*ingreso + rng.normal(0, 60, 100)
b1, b0 = np.polyfit(ingreso, consumo, 1)
pred = b0 + b1*ingreso
r2 = 1 - ((consumo-pred)**2).sum()/((consumo-consumo.mean())**2).sum()
print("propensión marginal a consumir ≈", round(float(b1),3), " intercepto ≈", round(float(b0),1), " R² =", round(float(r2),3))

# --- RESULTADO ESPERADO ---
# propensión marginal a consumir ≈ 0.695  intercepto ≈ 80.9  R² = 0.974
