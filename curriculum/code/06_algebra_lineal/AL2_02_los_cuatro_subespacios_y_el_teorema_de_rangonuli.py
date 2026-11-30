# Álgebra Lineal · AL2 · Los cuatro subespacios y el teorema de rango–nulidad
#
# EXPLICADO FÁCIL:
# Una matriz tiene 'lo que puede producir' (espacio columna) y 'lo que aplasta a cero'
# (espacio nulo). Entre ambos explican todo sobre el sistema.
#
# FÓRMULAS / SINTAXIS:
#   rango + nulidad = n
#   Col A
#   Nul A
#   solución = particular + nulo

import sympy as sp
A = sp.Matrix([[1,2,3],[2,4,6],[1,0,1]])
print("rango:", A.rank(), " nulidad:", A.cols - A.rank())
print("base de Col A:", [list(c) for c in A.columnspace()])
print("base de Nul A:", [list(v) for v in A.nullspace()])

# --- RESULTADO ESPERADO ---
# rango: 2  nulidad: 1
# base de Col A: [[1, 2, 1], [2, 4, 0]]
# base de Nul A: [[-1, -1, 1]]
