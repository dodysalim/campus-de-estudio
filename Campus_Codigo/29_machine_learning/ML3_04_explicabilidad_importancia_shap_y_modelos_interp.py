# Machine Learning · ML3 · Explicabilidad: importancia, SHAP y modelos interpretables
#
# EXPLICADO FÁCIL:
# Un modelo que rechaza un crédito debe poder decir por qué. Si no se puede explicar,
# no se puede confiar ni auditar.
#
# FÓRMULAS / SINTAXIS:
#   permutation importance
#   SHAP
#   LIME
#   dependencia parcial
#   interpretable por diseño

from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
X,y = load_breast_cancer(return_X_y=True)
Xe,Xp,ye,yp = train_test_split(X,y,random_state=0)
m = RandomForestClassifier(100,random_state=0).fit(Xe,ye)
r = permutation_importance(m,Xp,yp,n_repeats=5,random_state=0)
print("variables más importantes (índices):", r.importances_mean.argsort()[::-1][:3])

# --- RESULTADO ESPERADO ---
# variables más importantes (índices): [20 27 23]
