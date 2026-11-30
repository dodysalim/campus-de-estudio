# Álgebra Lineal · AL3 · Descomposición en valores singulares (SVD)
#
# EXPLICADO FÁCIL:
# La SVD descompone cualquier matriz en tres movimientos simples: girar, estirar y
# volver a girar. Los 'estirones' más grandes contienen casi toda la información.
#
# FÓRMULAS / SINTAXIS:
#   A = UΣVᵀ
#   σᵢ = √λᵢ(AᵀA)
#   mejor aproximación de rango k
#   pseudoinversa A⁺ = VΣ⁺Uᵀ

import numpy as np
A = np.array([[3,2,2],[2,3,-2]])
U,S,Vt = np.linalg.svd(A)
print("valores singulares:", S.round(3))
print("reconstrucción:", np.allclose((U[:,:2]*S)@Vt[:2], A))
rng = np.random.default_rng(0); M = rng.normal(size=(50,40)) @ np.diag(np.linspace(10,0.1,40))
_, s, _ = np.linalg.svd(M)
print("energía en los 5 primeros valores singulares:", round((s[:5]**2).sum()/(s**2).sum()*100,1), "%")

# --- RESULTADO ESPERADO ---
# valores singulares: [5. 3.]
# reconstrucción: True
# energía en los 5 primeros valores singulares: 49.4 %
