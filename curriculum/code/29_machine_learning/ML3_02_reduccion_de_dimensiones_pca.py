# Machine Learning · ML3 · Reducción de dimensiones: PCA
#
# EXPLICADO FÁCIL:
# Resumir una película de dos horas en un tráiler de 2 minutos que conserva lo
# esencial: PCA conserva la mayor variación posible con menos variables.
#
# FÓRMULAS / SINTAXIS:
#   componentes = autovectores de Σ
#   varianza explicada
#   t-SNE / UMAP

from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
X,_ = load_wine(return_X_y=True)
p = PCA(random_state=0).fit(StandardScaler().fit_transform(X))
print("varianza explicada acumulada:", p.explained_variance_ratio_.cumsum().round(3)[:4])

# --- RESULTADO ESPERADO ---
# varianza explicada acumulada: [0.362 0.554 0.665 0.736]
