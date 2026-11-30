# Machine Learning · ML1 · Regresión logística y clasificación
#
# EXPLICADO FÁCIL:
# Para decir si un correo es spam, el modelo no da un número cualquiera: da una
# probabilidad entre 0 y 1 y la compara con un umbral.
#
# FÓRMULAS / SINTAXIS:
#   p = 1/(1+e^−z)
#   odds = p/(1−p)
#   log-loss
#   umbral
#   softmax

import numpy as np
from sklearn.linear_model import LogisticRegression
horas = np.array([[1],[2],[3],[4],[5],[6],[7],[8]])
pasa = np.array([0,0,0,0,1,1,1,1])
m = LogisticRegression().fit(horas, pasa)
print("P(pasa | 4 h) =", round(m.predict_proba([[4]])[0,1],3))
print("P(pasa | 6 h) =", round(m.predict_proba([[6]])[0,1],3))

# --- RESULTADO ESPERADO ---
# P(pasa | 4 h) = 0.358
# P(pasa | 6 h) = 0.853
