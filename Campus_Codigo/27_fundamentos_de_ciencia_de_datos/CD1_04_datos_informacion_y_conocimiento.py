# Fundamentos de Ciencia de Datos · CD1 · Datos, información y conocimiento
#
# EXPLICADO FÁCIL:
# Un número suelto (37,5) es un dato. '37,5 °C de temperatura' es información. 'Tengo
# fiebre y debo ir al médico' es conocimiento.
#
# FÓRMULAS / SINTAXIS:
#   DIKW
#   fuentes
#   exactitud
#   completitud
#   consistencia
#   actualidad
#   unicidad

import pandas as pd
d = pd.DataFrame({"id":[1,2,2,4],"edad":[25,None,31,-5]})
print("Filas duplicadas por id:", d["id"].duplicated().sum())
print("Edades faltantes:", d["edad"].isna().sum())
print("Edades inválidas:", (d["edad"] < 0).sum())

# --- RESULTADO ESPERADO ---
# Filas duplicadas por id: 1
# Edades faltantes: 1
# Edades inválidas: 1
