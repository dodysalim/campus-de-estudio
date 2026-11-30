# Ecuaciones Diferenciales · ED1 · Qué es una ecuación diferencial y cómo se clasifica
#
# EXPLICADO FÁCIL:
# Una ecuación diferencial no te da el valor de algo, te da cómo cambia: 'la población
# crece 3 % cada año'. Resolverla es descubrir la función que cumple esa regla.
#
# FÓRMULAS / SINTAXIS:
#   orden
#   lineal / no lineal
#   solución general
#   PVI
#   verificar: derivar y sustituir

import sympy as sp
x = sp.symbols("x"); C = sp.symbols("C")
y = C*sp.exp(3*x)
print("y' - 3y =", sp.simplify(sp.diff(y,x) - 3*y), "→ y = Ce^(3x) es solución de y' = 3y")
yp = y.subs(C, 2)
print("con y(0)=2:", yp, " y(0) =", yp.subs(x,0))

# --- RESULTADO ESPERADO ---
# y' - 3y = 0 → y = Ce^(3x) es solución de y' = 3y
# con y(0)=2: 2*exp(3*x)  y(0) = 2
