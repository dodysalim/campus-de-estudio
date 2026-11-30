# Machine Learning · ML2 · Gradient boosting (XGBoost, LightGBM)
#
# EXPLICADO FÁCIL:
# Un equipo donde cada nuevo miembro se concentra en corregir los errores del
# anterior: así van mejorando paso a paso.
#
# FÓRMULAS / SINTAXIS:
#   F_m = F_{m-1} + η·h_m(residuo)
#   learning_rate
#   early stopping
#   XGBoost / LightGBM / CatBoost

from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
X,y = load_breast_cancer(return_X_y=True)
Xe,Xp,ye,yp = train_test_split(X,y,test_size=.25,random_state=1)
m = HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, early_stopping=True, random_state=0).fit(Xe,ye)
print("iteraciones usadas:", m.n_iter_, " exactitud:", round(m.score(Xp,yp),3))

# --- RESULTADO ESPERADO ---
# iteraciones usadas: 99  exactitud: 0.951
