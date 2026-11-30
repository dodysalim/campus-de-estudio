# Fundamentos de Producción · PR2 · Gestión de inventarios: EOQ y punto de reorden
#
# EXPLICADO FÁCIL:
# Pedir mucho cuesta almacenaje; pedir poco cuesta muchos pedidos. Hay un tamaño de
# pedido que minimiza el total.
#
# FÓRMULAS / SINTAXIS:
#   EOQ = √(2DS/H)
#   ROP = d·L + SS
#   SS = zσ√L
#   ABC

import math
D, S, H = 12000, 50, 2.4
Q = math.sqrt(2*D*S/H)
print("EOQ:", round(Q,1), " pedidos/año:", round(D/Q,1), " costo total:", round(D/Q*S+Q/2*H,1))
d_dia, L, sig, z = 40, 5, 6, 1.65
ss = z*sig*math.sqrt(L)
print("stock de seguridad:", round(ss,1), " punto de reorden:", round(d_dia*L+ss,1))

# --- RESULTADO ESPERADO ---
# EOQ: 707.1  pedidos/año: 17.0  costo total: 1697.1
# stock de seguridad: 22.1  punto de reorden: 222.1
