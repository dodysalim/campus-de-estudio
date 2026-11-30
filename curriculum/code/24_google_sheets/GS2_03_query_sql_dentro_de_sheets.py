# Google Sheets · GS2 · QUERY: SQL dentro de Sheets
#
# EXPLICADO FÁCIL:
# Con QUERY puedes pedirle a la hoja: «dame las ventas de Quito, agrupadas por mes, de
# mayor a menor». Es como escribir SQL.
#
# FÓRMULAS / SINTAXIS:
#   select
#   where
#   group by
#   order by
#   limit
#   label

import pandas as pd
df = pd.DataFrame({"Mes": ["Ene","Ene","Feb","Feb","Ene"], "Ciudad": ["Quito","Cuenca","Quito","Quito","Quito"], "Monto": [100, 80, 150, 70, 30]})
print("=QUERY(A1:C6, \"select A, sum(C) where B='Quito' group by A order by sum(C) desc\", 1)")
print(df[df.Ciudad=="Quito"].groupby("Mes").Monto.sum().sort_values(ascending=False).to_string())

# --- RESULTADO ESPERADO ---
# =QUERY(A1:C6, "select A, sum(C) where B='Quito' group by A order by sum(C) desc", 1)
# Mes
# Feb    220
# Ene    130
