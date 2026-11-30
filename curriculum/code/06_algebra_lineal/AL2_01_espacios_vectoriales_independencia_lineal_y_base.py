# Álgebra Lineal · AL2 · Espacios vectoriales, independencia lineal y base
#
# EXPLICADO FÁCIL:
# Una base es el conjunto mínimo de direcciones desde el cual puedes llegar a
# cualquier punto: en el plano, 'este' y 'norte' bastan.
#
# FÓRMULAS / SINTAXIS:
#   combinación lineal
#   independencia
#   generador
#   base
#   dimensión
#   subespacio

import sympy as sp
v1,v2,v3 = sp.Matrix([1,0,2]), sp.Matrix([0,1,1]), sp.Matrix([1,1,3])
M = sp.Matrix.hstack(v1,v2,v3)
print("rango =", M.rank(), "→", "independientes" if M.rank()==3 else "dependientes (v3 = v1 + v2)")
print("v1 + v2 == v3:", v1+v2 == v3)

# --- RESULTADO ESPERADO ---
# rango = 2 → dependientes (v3 = v1 + v2)
# v1 + v2 == v3: True
