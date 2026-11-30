# Tableau · TB2 · Campos calculados y funciones
#
# EXPLICADO FÁCIL:
# Si el dato que necesitas no existe, lo calculas: margen, categorías, edad, años de
# antigüedad.
#
# FÓRMULAS / SINTAXIS:
#   IF … THEN … END
#   CASE
#   DATEDIFF
#   ZN
#   SUM([Utilidad])/SUM([Ventas])

import pandas as pd
df = pd.DataFrame({"Ventas": [100, 200, 50], "Utilidad": [20, 30, -5]})
print("Margen % = SUM([Utilidad]) / SUM([Ventas]) →", round(df.Utilidad.sum() / df.Ventas.sum(), 3))
print("IF [Utilidad] > 0 THEN \"Gana\" ELSE \"Pierde\" END →", ["Gana" if u > 0 else "Pierde" for u in df.Utilidad])

# --- RESULTADO ESPERADO ---
# Margen % = SUM([Utilidad]) / SUM([Ventas]) → 0.129
# IF [Utilidad] > 0 THEN "Gana" ELSE "Pierde" END → ['Gana', 'Gana', 'Pierde']
