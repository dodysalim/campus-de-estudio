# Machine Learning · ML1 · Validación cruzada y sobreajuste
#
# EXPLICADO FÁCIL:
# Un solo examen puede salir bien por suerte. Varios exámenes con distintas preguntas
# dan una idea más fiable de cuánto sabes.
#
# FÓRMULAS / SINTAXIS:
#   k-fold
#   estratificada
#   por grupos
#   sesgo–varianza
#   GridSearchCV
#   conjunto de prueba final

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
X,y = load_breast_cancer(return_X_y=True)
m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
s = cross_val_score(m, X, y, cv=5)
print(s.round(3), "media:", round(s.mean(),3))

# --- RESULTADO ESPERADO ---
# [0.982 0.982 0.974 0.974 0.991] media: 0.981
