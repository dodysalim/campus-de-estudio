# Álgebra Lineal · AL3 · PCA desde el álgebra lineal
#
# EXPLICADO FÁCIL:
# PCA busca las direcciones en que los datos más varían. Matemáticamente son los
# autovectores de la matriz de covarianza.
#
# FÓRMULAS / SINTAXIS:
#   S = XᵀX/(n−1)
#   autovectores de S = componentes
#   σ²/(n−1) = varianza
#   proyección Z = XV_k

import numpy as np
rng = np.random.default_rng(1)
X = rng.normal(size=(200,2)) @ np.array([[3,1],[0,0.5]])
Xc = X - X.mean(0)
S = Xc.T@Xc/(len(X)-1)
val, vec = np.linalg.eigh(S)
print("varianzas:", val[::-1].round(2), " explicada por el 1.º:", round(val.max()/val.sum()*100,1), "%")
print("primera componente:", vec[:,-1].round(3))

# --- RESULTADO ESPERADO ---
# varianzas: [8.25 0.18]  explicada por el 1.º: 97.8 %
# primera componente: [-0.954 -0.299]
