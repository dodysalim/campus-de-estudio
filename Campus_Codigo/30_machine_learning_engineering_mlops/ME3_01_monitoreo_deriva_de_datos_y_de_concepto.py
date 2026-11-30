# Machine Learning Engineering (MLOps) · ME3 · Monitoreo: deriva de datos y de concepto
#
# EXPLICADO FÁCIL:
# El mundo cambia: un modelo entrenado antes de una pandemia no entiende los hábitos
# de compra de después. Hay que vigilar y reentrenar.
#
# FÓRMULAS / SINTAXIS:
#   PSI = Σ (a−e)·ln(a/e)
#   KS
#   deriva de datos / concepto
#   alertas
#   reentrenar

import numpy as np
def psi(esp, act, bins=5):
    cortes = np.quantile(esp, np.linspace(0,1,bins+1)); cortes[0],cortes[-1] = -np.inf, np.inf
    e = np.histogram(esp, cortes)[0]/len(esp); a = np.histogram(act, cortes)[0]/len(act)
    e,a = np.clip(e,1e-4,None), np.clip(a,1e-4,None)
    return float(((a-e)*np.log(a/e)).sum())
rng = np.random.default_rng(0)
base = rng.normal(50,10,5000)
print("sin cambio:", round(psi(base, rng.normal(50,10,5000)),3))
print("con cambio :", round(psi(base, rng.normal(60,12,5000)),3))

# --- RESULTADO ESPERADO ---
# sin cambio: 0.003
# con cambio : 0.669
