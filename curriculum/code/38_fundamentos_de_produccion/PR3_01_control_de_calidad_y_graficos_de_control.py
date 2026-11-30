# Fundamentos de Producción · PR3 · Control de calidad y gráficos de control
#
# EXPLICADO FÁCIL:
# No basta con revisar el producto final: hay que vigilar el proceso para que no se
# salga de lo normal.
#
# FÓRMULAS / SINTAXIS:
#   LC = X̄ ± A2·R̄
#   Cp = (LES−LEI)/6σ
#   Cpk

import numpy as np
rng = np.random.default_rng(1)
mu, sig, LEI, LES = 50.1, 0.35, 49, 51
Cp = (LES-LEI)/(6*sig); Cpk = min((LES-mu)/(3*sig), (mu-LEI)/(3*sig))
print("Cp =", round(Cp,2), " Cpk =", round(Cpk,2))
m = rng.normal(mu, sig/np.sqrt(5), 20)
LC = mu; ls = mu+3*sig/np.sqrt(5); li = mu-3*sig/np.sqrt(5)
print("límites de control: [", round(li,3), ",", round(ls,3), "]  puntos fuera:", int(((m>ls)|(m<li)).sum()))

# --- RESULTADO ESPERADO ---
# Cp = 0.95  Cpk = 0.86
# límites de control: [ 49.63 , 50.57 ]  puntos fuera: 0
