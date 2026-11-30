# Análisis de Datos · AD3 · Indicadores (KPI) y métricas de negocio
#
# EXPLICADO FÁCIL:
# El tablero del auto muestra velocidad y combustible, no cada válvula del motor. Un
# KPI es una cifra que resume si vas bien.
#
# FÓRMULAS / SINTAXIS:
#   conversión = compras/visitas
#   churn = cancelados/clientes
#   LTV
#   CAC
#   NPS
#   paradoja de Simpson

import pandas as pd
d = pd.DataFrame({"mes":["ene","feb","mar"],"visitas":[10000,12000,11000],"compras":[300,420,330],"ingresos":[15000,22000,17000]})
d["conversion_%"] = (d["compras"]/d["visitas"]*100).round(2)
d["ticket"] = (d["ingresos"]/d["compras"]).round(1)
print(d)

# --- RESULTADO ESPERADO ---
#    mes  visitas  compras  ingresos  conversion_%  ticket
# 0  ene    10000      300     15000           3.0    50.0
# 1  feb    12000      420     22000           3.5    52.4
# 2  mar    11000      330     17000           3.0    51.5
