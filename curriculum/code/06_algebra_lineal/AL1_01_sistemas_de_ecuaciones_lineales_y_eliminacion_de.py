# Álgebra Lineal · AL1 · Sistemas de ecuaciones lineales y eliminación de Gauss
#
# EXPLICADO FÁCIL:
# Si 2 manzanas y 1 pera cuestan $5, y 1 manzana con 3 peras cuestan $5,50, ¿cuánto
# cuesta cada fruta? Un sistema lineal es un rompecabezas de varias pistas a la vez.
#
# FÓRMULAS / SINTAXIS:
#   Ax = b
#   [A|b]
#   operaciones de fila
#   rango
#   0, 1 o infinitas soluciones

import numpy as np, sympy as sp
A = np.array([[2,1],[1,3]]); b = np.array([5,5.5])
print("solución:", np.linalg.solve(A,b))
M = sp.Matrix([[1,2,1,4],[2,4,2,8],[1,1,0,3]])
print("forma escalonada reducida:", M.rref()[0].tolist(), " rango:", M.rank())

# --- RESULTADO ESPERADO ---
# solución: [1.9 1.2]
# forma escalonada reducida: [[1, 0, -1, 2], [0, 1, 1, 1], [0, 0, 0, 0]]  rango: 2
