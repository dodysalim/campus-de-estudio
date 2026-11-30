# Machine Learning · ML3 · Desbalance de clases y umbral de decisión
#
# EXPLICADO FÁCIL:
# Si solo 1 de cada 1000 transacciones es fraude, el modelo aprende que decir 'no
# fraude' es lo más cómodo. Hay que corregirlo.
#
# FÓRMULAS / SINTAXIS:
#   class_weight
#   SMOTE
#   PR-AUC
#   calibración
#   umbral por costo

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score
rng = np.random.default_rng(0)
X = np.vstack([rng.normal(0,1,(950,2)), rng.normal(2,1,(50,2))]); y = np.array([0]*950+[1]*50)
for w in (None,"balanced"):
    p = LogisticRegression(class_weight=w).fit(X,y).predict(X)
    print(w, "recall", round(recall_score(y,p),2), "precisión", round(precision_score(y,p),2))

# --- RESULTADO ESPERADO ---
# None recall 0.62 precisión 0.84
# balanced recall 0.92 precisión 0.37
