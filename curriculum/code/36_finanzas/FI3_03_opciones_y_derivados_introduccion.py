# Finanzas · FI3 · Opciones y derivados (introducción)
#
# EXPLICADO FÁCIL:
# Una opción es un derecho, no una obligación: pagas una prima para asegurarte un
# precio.
#
# FÓRMULAS / SINTAXIS:
#   payoff call = max(S−K,0) − prima
#   put = max(K−S,0) − prima
#   Black–Scholes

from scipy.stats import norm
import numpy as np
S, K, r, sig, T0 = 100, 105, 0.03, 0.25, 1.0
d1 = (np.log(S/K)+(r+sig**2/2)*T0)/(sig*np.sqrt(T0)); d2 = d1-sig*np.sqrt(T0)
call = S*norm.cdf(d1)-K*np.exp(-r*T0)*norm.cdf(d2)
put = K*np.exp(-r*T0)*norm.cdf(-d2)-S*norm.cdf(-d1)
print("call:", round(float(call),3), " put:", round(float(put),3))
print("paridad put-call:", round(float(call-put),3), "=", round(float(S-K*np.exp(-r*T0)),3))

# --- RESULTADO ESPERADO ---
# call: 9.122  put: 11.019
# paridad put-call: -1.897 = -1.897
