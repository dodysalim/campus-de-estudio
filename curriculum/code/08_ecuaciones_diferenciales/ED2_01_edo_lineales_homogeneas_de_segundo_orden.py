# Ecuaciones Diferenciales · ED2 · EDO lineales homogéneas de segundo orden
#
# EXPLICADO FÁCIL:
# Un resorte con masa oscila: su posición cumple y″ + ... Su solución es combinación
# de exponenciales (o senos y cosenos) según la 'ecuación característica'.
#
# FÓRMULAS / SINTAXIS:
#   a r² + b r + c = 0
#   reales distintas / doble / complejas α ± βi
#   y = e^(αx)(C₁cos βx + C₂ sen βx)

import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
for a,b,c in [(1,-3,2),(1,-4,4),(1,2,5)]:
    sol = sp.dsolve(a*y(x).diff(x,2) + b*y(x).diff(x) + c*y(x), y(x))
    print(f"y'' + ({b})y' + ({c})y = 0  →", sol.rhs)

# --- RESULTADO ESPERADO ---
# y'' + (-3)y' + (2)y = 0  → (C1 + C2*exp(x))*exp(x)
# y'' + (-4)y' + (4)y = 0  → (C1 + C2*x)*exp(2*x)
# y'' + (2)y' + (5)y = 0  → (C1*sin(2*x) + C2*cos(2*x))*exp(-x)
