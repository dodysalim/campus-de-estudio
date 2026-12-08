# Machine Learning · ML3 · Clustering: k-means, jerárquico y DBSCAN
#
# EXPLICADO FÁCIL:
# Es ordenar la ropa sin etiquetas: por parecido de color, talla y tela. Cada método
# define 'parecido' a su manera.
#
# FÓRMULAS / SINTAXIS:
#   k-means
#   jerárquico
#   DBSCAN (eps, min_samples)
#   silueta ∈ [−1,1]

import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score
rng = np.random.default_rng(0)
X = np.vstack([rng.normal(0,.5,(30,2)), rng.normal(4,.5,(30,2)), rng.normal([0,4],.5,(30,2))])
for k in (2,3,4):
    print(k, round(silhouette_score(X, KMeans(k,n_init=10,random_state=0).fit_predict(X), random_state=0),3))
print("DBSCAN grupos:", len(set(DBSCAN(eps=.8,min_samples=5).fit_predict(X)) - {-1}))

# --- RESULTADO ESPERADO ---
# 2 0.6
# 3 0.776
# 4 0.657
# DBSCAN grupos: 3
