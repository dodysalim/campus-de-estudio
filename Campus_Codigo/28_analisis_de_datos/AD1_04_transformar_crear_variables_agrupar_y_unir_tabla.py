# Análisis de Datos · AD1 · Transformar: crear variables, agrupar y unir tablas
#
# EXPLICADO FÁCIL:
# Con tablas de clientes y de pedidos, puedes responder cuánto compra cada ciudad:
# unes las tablas, agrupas y sumas.
#
# FÓRMULAS / SINTAXIS:
#   groupby
#   agg
#   merge (how=)
#   pivot_table
#   melt
#   pd.cut
#   concat

import pandas as pd
c = pd.DataFrame({"id":[1,2,3],"ciudad":["Quito","Cuenca","Quito"]})
p = pd.DataFrame({"cliente":[1,1,2,3,3],"monto":[10,20,5,40,60]})
m = p.merge(c, left_on="cliente", right_on="id", how="left")
print(m.groupby("ciudad")["monto"].agg(["sum","mean","count"]))

# --- RESULTADO ESPERADO ---
#         sum  mean  count
# ciudad
# Cuenca    5   5.0      1
# Quito   130  32.5      4
