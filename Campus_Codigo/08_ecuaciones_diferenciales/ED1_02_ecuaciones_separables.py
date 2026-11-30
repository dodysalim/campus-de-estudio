# Ecuaciones Diferenciales · ED1 · Ecuaciones separables
#
# EXPLICADO FÁCIL:
# Si puedes pasar todas las 'y' a un lado y todas las 'x' al otro, basta integrar
# ambos lados, como separar ingredientes de una mezcla.
#
# FÓRMULAS / SINTAXIS:
#   dy/dx = g(x)h(y)
#   ∫dy/h(y) = ∫g(x)dx
#   y = y₀e^(kt)
#   T = T_a + (T₀ − T_a)e^(−kt)

import sympy as sp
t = sp.symbols("t"); y = sp.Function("y")
sol = sp.dsolve(sp.Eq(y(t).diff(t), -0.3*y(t)), y(t), ics={y(0):100})
print(sol)
print("vida media:", round(sp.log(2).evalf()/0.3,3))
T = sp.Function("T")
sol2 = sp.dsolve(sp.Eq(T(t).diff(t), -0.1*(T(t)-20)), T(t), ics={T(0):90})
print(sol2, "→ T(10) =", round(float(sol2.rhs.subs(t,10)),1))

# --- RESULTADO ESPERADO ---
# Eq(y(t), 100*exp(-0.3*t))
# vida media: 2.310
# Eq(T(t), 20.0 + 70.0*exp(-0.1*t)) → T(10) = 45.8
