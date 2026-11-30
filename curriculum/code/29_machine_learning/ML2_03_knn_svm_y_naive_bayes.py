# Machine Learning · ML2 · KNN, SVM y Naive Bayes
#
# EXPLICADO FÁCIL:
# KNN: 'dime con quién andas y te diré quién eres': clasifica según los vecinos más
# cercanos. SVM: busca la calle más ancha que separe las clases.
#
# FÓRMULAS / SINTAXIS:
#   KNN (k, distancia)
#   SVM (margen, kernel, C)
#   Naive Bayes: P(c|x) ∝ P(c)ΠP(xᵢ|c)

from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
X,y = load_iris(return_X_y=True)
for n,m in [("KNN",KNeighborsClassifier(5)),("SVM",SVC()),("NB",GaussianNB())]:
    print(n, round(cross_val_score(make_pipeline(StandardScaler(),m),X,y,cv=5).mean(),3))

# --- RESULTADO ESPERADO ---
# KNN 0.96
# SVM 0.967
# NB 0.953
