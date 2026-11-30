# Python · PY3 · NumPy: cálculo con arreglos
#
# EXPLICADO FÁCIL:
# NumPy es como una hoja de cálculo ultrarrápida: en lugar de operar número por
# número, aplicas una operación a toda la columna de una vez. Es la base del análisis
# de datos y la inteligencia artificial.
#
# FÓRMULAS / SINTAXIS:
#   import numpy as np
#   np.array([...])
#   a.mean()
#   a.reshape(2,3)
#   a[a > 3]
#   np.arange(0, 10, 2)

import numpy as np
a = np.array([2, 4, 6, 8, 10])
print(a * 2)
print(a.mean(), a.sum(), a.max())
print(a[a > 5])
m = np.arange(1, 7).reshape(2, 3)
print(m)
print(m.sum(axis=0))

# --- RESULTADO ESPERADO ---
# [ 4  8 12 16 20]
# 6.0 30 10
# [ 6  8 10]
# [[1 2 3]
#  [4 5 6]]
# [5 7 9]
