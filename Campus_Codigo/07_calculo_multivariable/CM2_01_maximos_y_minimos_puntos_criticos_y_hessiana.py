# Cálculo Multivariable · CM2 · Máximos y mínimos: puntos críticos y Hessiana
#
# EXPLICADO FÁCIL:
# Para hallar la cima o el valle de un terreno, buscas los puntos donde no sube ni
# baja (gradiente = 0) y luego ves si el terreno se curva hacia arriba o hacia abajo.
#
# FÓRMULAS / SINTAXIS:
#   ∇f = 0
#   D = f_xx f_yy − f_xy²
#   D > 0, f_xx > 0 → mínimo
#   D < 0 → silla

import sympy as sp
x,y = sp.symbols("x y")
f = x**3 - 3*x + y**2
crit = sp.solve([sp.diff(f,x), sp.diff(f,y)], [x,y], dict=True)
for p in crit:
    D = (sp.diff(f,x,2)*sp.diff(f,y,2) - sp.diff(f,x,y)**2).subs(p)
    fxx = sp.diff(f,x,2).subs(p)
    tipo = "mínimo local" if D>0 and fxx>0 else "máximo local" if D>0 and fxx<0 else "punto silla" if D<0 else "inconcluso"
    print(p, "D =", D, "→", tipo, " f =", f.subs(p))

# --- RESULTADO ESPERADO ---
# {x: -1, y: 0} D = -12 → punto silla  f = 2
# {x: 1, y: 0} D = 12 → mínimo local  f = -2
