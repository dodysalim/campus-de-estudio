# Cálculo Multivariable · CM3 · Integrales de línea y trabajo
#
# EXPLICADO FÁCIL:
# El trabajo que hace una fuerza al mover una partícula por un camino es la suma de la
# fuerza en cada tramo del camino. Si la fuerza es conservativa, solo importan el
# inicio y el final.
#
# FÓRMULAS / SINTAXIS:
#   ∫_C F·dr = ∫F(r(t))·r′(t)dt
#   si F = ∇φ: = φ(B) − φ(A)
#   circulación en curva cerrada = 0 (conservativo)

import sympy as sp
t = sp.symbols("t")
x,y = sp.symbols("x y")
F = sp.Matrix([y, x])                  # conservativo: φ = x y
r = sp.Matrix([t, t**2])                # camino de (0,0) a (1,1)
trabajo = sp.integrate((F.subs({x:r[0], y:r[1]}).T*r.diff(t))[0], (t,0,1))
print("trabajo por el camino parabólico:", trabajo, "  φ(1,1) − φ(0,0) =", 1)
F2 = sp.Matrix([-y, x]); circ = sp.integrate((F2.subs({x:sp.cos(t),y:sp.sin(t)}).T*sp.Matrix([-sp.sin(t), sp.cos(t)]))[0], (t,0,2*sp.pi))
print("circulación de (−y, x) en el círculo unitario:", circ, "(no conservativo)")

# --- RESULTADO ESPERADO ---
# trabajo por el camino parabólico: 1   φ(1,1) − φ(0,0) = 1
# circulación de (−y, x) en el círculo unitario: 2*pi (no conservativo)
