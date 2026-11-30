# Finanzas · FI2 · Riesgo, rendimiento y CAPM
#
# EXPLICADO FÁCIL:
# Quien arriesga más espera ganar más. La diversificación reduce el riesgo propio de
# cada activo sin renunciar al rendimiento.
#
# FÓRMULAS / SINTAXIS:
#   E(R) = rf + β(Rm − rf)
#   σp² = w1²σ1²+w2²σ2²+2w1w2ρσ1σ2
#   Sharpe

import numpy as np
rf, rm, beta = 0.04, 0.10, 1.3
print("CAPM E(R):", round(rf+beta*(rm-rf),4))
s1, s2, rho = 0.20, 0.30, 0.2
for w in (1.0, 0.7, 0.5):
    var = w**2*s1**2 + (1-w)**2*s2**2 + 2*w*(1-w)*rho*s1*s2
    print(f"w1={w:.1f}: riesgo cartera = {np.sqrt(var):.3f}")

# --- RESULTADO ESPERADO ---
# CAPM E(R): 0.118
# w1=1.0: riesgo cartera = 0.200
# w1=0.7: riesgo cartera = 0.181
# w1=0.5: riesgo cartera = 0.196
