# Machine Learning Engineering (MLOps) · ME1 · Pruebas y calidad de código para ML
#
# EXPLICADO FÁCIL:
# No solo se prueba que el programa corra, sino que los datos y el modelo se comporten
# bien.
#
# FÓRMULAS / SINTAXIS:
#   pytest
#   pruebas de datos
#   Great Expectations / Pandera
#   pruebas de comportamiento
#   CI

import pandas as pd
def validar(df):
    errores = []
    if df["edad"].lt(0).any(): errores.append("edad negativa")
    if df["id"].duplicated().any(): errores.append("id duplicado")
    if df["monto"].isna().mean() > 0.2: errores.append("demasiados faltantes")
    return errores
d = pd.DataFrame({"id":[1,2,2],"edad":[30,-1,40],"monto":[10,None,None]})
print(validar(d))

# --- RESULTADO ESPERADO ---
# ['edad negativa', 'id duplicado', 'demasiados faltantes']
