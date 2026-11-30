# Machine Learning · ML3 · Redes neuronales: de la neurona al aprendizaje profundo
#
# EXPLICADO FÁCIL:
# Una neurona artificial suma señales con pesos y decide si 'se enciende'. Muchas
# neuronas en capas aprenden patrones complejos, como reconocer un gato.
#
# FÓRMULAS / SINTAXIS:
#   z = w·x + b
#   ReLU(z) = max(0,z)
#   retropropagación
#   descenso de gradiente
#   dropout
#   CNN / RNN / Transformer

import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.datasets import make_moons
X,y = make_moons(400, noise=.2, random_state=0)
m = MLPClassifier((16,16), max_iter=800, random_state=0).fit(X[:300],y[:300])
print("exactitud en prueba:", round(m.score(X[300:],y[300:]),3))

# --- RESULTADO ESPERADO ---
# exactitud en prueba: 0.97
