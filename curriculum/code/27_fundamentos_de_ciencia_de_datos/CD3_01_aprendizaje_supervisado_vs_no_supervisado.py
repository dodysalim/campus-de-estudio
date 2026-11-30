# Fundamentos de Ciencia de Datos · CD3 · Aprendizaje supervisado vs no supervisado
#
# EXPLICADO FÁCIL:
# Supervisado: aprendes con un profesor que te muestra ejemplos con respuesta. No
# supervisado: te dan fotos sin etiqueta y las agrupas por parecido.
#
# FÓRMULAS / SINTAXIS:
#   supervisado (clasificación, regresión)
#   no supervisado (clustering)
#   por refuerzo
#   train/test

from sklearn.cluster import KMeans
import numpy as np
X = np.array([[1,1],[1.5,2],[1,1.5],[8,8],[9,8.5],[8.5,9]])
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit(X)
print(km.labels_)

# --- RESULTADO ESPERADO ---
# [1 1 1 0 0 0]
