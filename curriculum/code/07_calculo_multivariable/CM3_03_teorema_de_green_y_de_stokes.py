# Cálculo Multivariable · CM3 · Teorema de Green y de Stokes
#
# EXPLICADO FÁCIL:
# Medir el giro total a lo largo del borde de una región es lo mismo que sumar todos
# los pequeños giros dentro de ella. Green y Stokes conectan la frontera con el
# interior.
#
# FÓRMULAS / SINTAXIS:
#   Green: ∮P dx + Q dy = ∬(Q_x − P_y)dA
#   Stokes: ∮F·dr = ∬(∇×F)·n dS
#   área = ½∮(x dy − y dx)

import sympy as sp
x,y,t = sp.symbols("x y t")
P, Q = -y, x
lado_der = sp.integrate(sp.integrate(sp.diff(Q,x)-sp.diff(P,y), (y,-sp.sqrt(1-x**2), sp.sqrt(1-x**2))), (x,-1,1))
print("∬(Q_x − P_y) dA sobre el disco unitario =", lado_der)
lado_izq = sp.integrate(-sp.sin(t)*(-sp.sin(t)) + sp.cos(t)*sp.cos(t), (t,0,2*sp.pi))
print("∮P dx + Q dy sobre el círculo =", lado_izq, "→ coinciden")

# --- RESULTADO ESPERADO ---
# ∬(Q_x − P_y) dA sobre el disco unitario = 2*pi
# ∮P dx + Q dy sobre el círculo = 2*pi → coinciden
