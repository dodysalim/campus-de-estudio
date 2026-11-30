# Ecuaciones Diferenciales · ED2 · Transformada de Laplace
#
# EXPLICADO FÁCIL:
# La transformada de Laplace convierte una EDO (cálculo) en una ecuación algebraica
# (álgebra), que es mucho más fácil de resolver. Luego se regresa.
#
# FÓRMULAS / SINTAXIS:
#   F(s) = ∫₀^∞ e^(−st)f(t)dt
#   ℒ{f′} = sF − f(0)
#   ℒ{e^(at)} = 1/(s−a)
#   H(s) = Y/X

import sympy as sp
t, s = sp.symbols("t s", positive=True)
print(sp.laplace_transform(sp.exp(-2*t)*sp.sin(3*t), t, s, noconds=True))
# resolver y'' + 3y' + 2y = 0, y(0)=1, y'(0)=0 con Laplace
Y = sp.symbols("Y")
eq = (s**2*Y - s*1 - 0) + 3*(s*Y - 1) + 2*Y
Ys = sp.solve(eq, Y)[0]
print("Y(s) =", sp.apart(Ys, s))
print("y(t) =", sp.inverse_laplace_transform(Ys, s, t))

# --- RESULTADO ESPERADO ---
# 3/((s + 2)**2 + 9)
# Y(s) = -1/(s + 2) + 2/(s + 1)
# y(t) = 2*exp(-t) - exp(-2*t)
