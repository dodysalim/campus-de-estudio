# Machine Learning · ML2 · Árboles de decisión y bosques aleatorios
#
# EXPLICADO FÁCIL:
# Un árbol es un juego de 20 preguntas: '¿ingreso mayor de 800? ¿edad menor de 30?'
# hasta llegar a una decisión. Un bosque es votar entre muchos árboles distintos.
#
# FÓRMULAS / SINTAXIS:
#   Gini = 1 − Σpᵢ²
#   max_depth
#   bagging
#   bootstrap
#   importancia de variables

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
X,y = load_wine(return_X_y=True)
rf = RandomForestClassifier(n_estimators=100, random_state=0)
print("exactitud CV:", round(cross_val_score(rf, X, y, cv=5).mean(),3))
rf.fit(X,y); print("variable más importante:", rf.feature_importances_.argmax())

# --- RESULTADO ESPERADO ---
# exactitud CV: 0.983
# variable más importante: 12
