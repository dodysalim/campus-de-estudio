# Ecuaciones Diferenciales · ED1 · Ecuaciones lineales de primer orden y factor integrante
#
# EXPLICADO FÁCIL:
# Una EDO como y′ + 2y = x se resuelve multiplicando todo por un 'factor mágico' que
# la convierte en la derivada de un producto.
#
# FÓRMULAS / SINTAXIS:
#   y′ + P y = Q
#   μ = e^(∫P dx)
#   y = (1/μ)(∫μQ dx + C)

import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
sol = sp.dsolve(sp.Eq(y(x).diff(x) + 2*y(x), x), y(x))
print(sol)
# tanque: dQ/dt = 3 - Q/50 (3 kg/min entran; Q kg de sal en 100 L, salen 2 L/min)
t = sp.symbols("t"); Q = sp.Function("Q")
s = sp.dsolve(sp.Eq(Q(t).diff(t), 3 - Q(t)/50), Q(t), ics={Q(0):0})
print(s)

# --- RESULTADO ESPERADO ---
# Eq(y(x), C1*exp(-2*x) + x/2 - 1/4)
# Eq(Q(t), 150 - 150*exp(-t/50))
