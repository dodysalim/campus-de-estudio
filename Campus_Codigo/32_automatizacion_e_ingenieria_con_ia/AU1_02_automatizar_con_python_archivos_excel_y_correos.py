# Automatización e Ingeniería con IA · AU1 · Automatizar con Python: archivos, Excel y correos
#
# EXPLICADO FÁCIL:
# Con unas pocas líneas, Python renombra mil archivos, une hojas de Excel y envía un
# reporte cada lunes, sin que levantes un dedo.
#
# FÓRMULAS / SINTAXIS:
#   pathlib
#   pandas
#   openpyxl
#   requests
#   argparse
#   logging
#   cron
#   variables de entorno

import pandas as pd, tempfile, pathlib
d = pathlib.Path(tempfile.mkdtemp())
for i,(c,m) in enumerate([("Quito",100),("Cuenca",50),("Quito",70)]):
    pd.DataFrame({"ciudad":[c],"monto":[m]}).to_csv(d/f"v{i}.csv", index=False)
todo = pd.concat(pd.read_csv(f) for f in sorted(d.glob("*.csv")))
print(todo.groupby("ciudad")["monto"].sum())

# --- RESULTADO ESPERADO ---
# ciudad
# Cuenca     50
# Quito     170
# Name: monto, dtype: int64
