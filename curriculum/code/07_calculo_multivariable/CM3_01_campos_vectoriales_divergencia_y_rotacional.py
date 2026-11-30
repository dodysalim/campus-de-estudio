# Cálculo Multivariable · CM3 · Campos vectoriales, divergencia y rotacional
#
# EXPLICADO FÁCIL:
# Un campo vectorial asigna una flecha a cada punto: el viento en un mapa. La
# divergencia dice si el aire sale (fuente) o entra (sumidero) de un punto; el
# rotacional, si gira como un remolino.
#
# FÓRMULAS / SINTAXIS:
#   ∇·F = P_x + Q_y + R_z
#   ∇×F
#   F conservativo ⇔ ∇×F = 0
#   F = ∇φ

import sympy as sp
x,y,z = sp.symbols("x y z")
F = sp.Matrix([y*z, x*z, x*y])
div = sum(sp.diff(F[i], v) for i,v in enumerate((x,y,z)))
rot = sp.Matrix([sp.diff(F[2],y)-sp.diff(F[1],z), sp.diff(F[0],z)-sp.diff(F[2],x), sp.diff(F[1],x)-sp.diff(F[0],y)])
print("div F =", div, " rot F =", list(rot), "→ conservativo; ∇(xyz) = F:", [sp.diff(x*y*z,v) for v in (x,y,z)] == list(F))

# --- RESULTADO ESPERADO ---
# div F = 0  rot F = [0, 0, 0] → conservativo; ∇(xyz) = F: True
