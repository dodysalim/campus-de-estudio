# Álgebra Lineal · AL3 · Autovalores y autovectores
#
# EXPLICADO FÁCIL:
# Casi todos los vectores cambian de dirección al aplicarles una matriz, pero algunos
# solo se estiran: son los autovectores, y el factor de estirado es el autovalor.
#
# FÓRMULAS / SINTAXIS:
#   Av = λv
#   det(A − λI) = 0
#   A = PDP⁻¹
#   Aᵏ = PDᵏP⁻¹
#   traza = Σλ, det = Πλ

import numpy as np
A = np.array([[4,1],[2,3]])
val, vec = np.linalg.eig(A)
print("autovalores:", np.real(val).round(3), " traza =", np.trace(A), " det =", round(np.linalg.det(A),3))
for i in range(2): print(f"A·v = λ·v: {np.allclose(A@vec[:,i], val[i]*vec[:,i])}")
P, D = vec, np.diag(val)
print("A¹⁰ =", np.real(P@np.linalg.matrix_power(D,10)@np.linalg.inv(P)).round(0).astype(int).tolist())

# --- RESULTADO ESPERADO ---
# autovalores: [5. 2.]  traza = 7  det = 10.0
# A·v = λ·v: True
# A·v = λ·v: True
# A¹⁰ = [[6510758, 3254867], [6509734, 3255891]]
