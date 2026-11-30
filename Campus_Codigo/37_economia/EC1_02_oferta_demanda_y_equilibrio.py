# Economía · EC1 · Oferta, demanda y equilibrio
#
# EXPLICADO FÁCIL:
# Si algo escasea, sube de precio y menos gente lo compra; si sobra, baja y más gente
# lo compra. El equilibrio es donde todos se ponen de acuerdo.
#
# FÓRMULAS / SINTAXIS:
#   Qd = a − bP
#   Qs = c + dP
#   equilibrio Qd = Qs

import numpy as np
from sympy import symbols, solve
P = symbols("P")
qd = 100 - 2*P; qs = 10 + 4*P
Pe = solve(qd-qs, P)[0]; Qe = qd.subs(P, Pe)
print("precio de equilibrio:", Pe, " cantidad:", Qe)
print("excedente del consumidor:", float(0.5*(50-Pe)*Qe), " del productor:", float(0.5*(Pe+2.5)*Qe))
print("con precio máximo de 10 → demanda", qd.subs(P,10), "oferta", qs.subs(P,10), "→ escasez de", qd.subs(P,10)-qs.subs(P,10))

# --- RESULTADO ESPERADO ---
# precio de equilibrio: 15  cantidad: 70
# excedente del consumidor: 1225.0  del productor: 612.5
# con precio máximo de 10 → demanda 80 oferta 50 → escasez de 30
