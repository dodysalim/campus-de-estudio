# Cálculo Multivariable · CM1 · Derivadas parciales, gradiente y plano tangente
#
# EXPLICADO FÁCIL:
# Si caminas por una montaña, la pendiente depende de hacia dónde mires. La derivada
# parcial es la pendiente si caminas solo hacia el este o solo hacia el norte; el
# gradiente apunta hacia donde sube más rápido.
#
# FÓRMULAS / SINTAXIS:
#   ∇f = (f_x, f_y)
#   D_u f = ∇f·u
#   plano tangente
#   dz/dt = f_x x′ + f_y y′
#   df = f_x dx + f_y dy

import sympy as sp
x,y = sp.symbols("x y")
f = x**2*y + sp.sin(x*y)
grad = [sp.diff(f,x), sp.diff(f,y)]
print("∇f =", grad)
pt = {x:1, y:2}
g = [float(c.subs(pt)) for c in grad]
print("∇f(1,2) =", [round(v,3) for v in g])
u = (3/5, 4/5)
print("derivada direccional hacia (3/5,4/5):", round(g[0]*u[0]+g[1]*u[1],3))

# --- RESULTADO ESPERADO ---
# ∇f = [2*x*y + y*cos(x*y), x**2 + x*cos(x*y)]
# ∇f(1,2) = [3.168, 0.584]
# derivada direccional hacia (3/5,4/5): 2.368
