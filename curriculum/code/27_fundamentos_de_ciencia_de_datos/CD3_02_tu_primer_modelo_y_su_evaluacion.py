# Fundamentos de Ciencia de Datos · CD3 · Tu primer modelo y su evaluación
#
# EXPLICADO FÁCIL:
# Un examen de práctica sirve si no te sabes las respuestas de memoria. Por eso un
# modelo se evalúa con datos que no vio.
#
# FÓRMULAS / SINTAXIS:
#   train_test_split
#   fit
#   predict
#   accuracy
#   precisión
#   recall
#   F1
#   sobreajuste

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
X, y = load_iris(return_X_y=True)
Xe, Xp, ye, yp = train_test_split(X, y, test_size=0.3, random_state=42)
m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xe, ye)
print("exactitud en prueba:", round(accuracy_score(yp, m.predict(Xp)), 3))

# --- RESULTADO ESPERADO ---
# exactitud en prueba: 1.0
