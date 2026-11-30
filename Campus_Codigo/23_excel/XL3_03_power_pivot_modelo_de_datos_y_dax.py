# Excel · XL3 · Power Pivot, modelo de datos y DAX
#
# EXPLICADO FÁCIL:
# Cuando tienes varias tablas (ventas, clientes, productos) las relacionas en vez de
# pegarlas con BUSCARV.
#
# FÓRMULAS / SINTAXIS:
#   relaciones
#   tabla de hechos
#   medida = SUM(Ventas[Monto])
#   CALCULATE
#   tabla de fechas

import pandas as pd
ventas = pd.DataFrame({"idc": [1, 1, 2, 3], "monto": [100, 50, 80, 120]})
clientes = pd.DataFrame({"idc": [1, 2, 3], "ciudad": ["Quito", "Cuenca", "Quito"]})
m = ventas.merge(clientes, on="idc")
print("Medida Total = SUM(Ventas[monto]) por ciudad:\n", m.groupby("ciudad").monto.sum().to_string())
print("\nCALCULATE(SUM(Ventas[monto]); Clientes[ciudad]=\"Quito\") →", m[m.ciudad == "Quito"].monto.sum())

# --- RESULTADO ESPERADO ---
# Medida Total = SUM(Ventas[monto]) por ciudad:
#  ciudad
# Cuenca     80
# Quito     270
#
# CALCULATE(SUM(Ventas[monto]); Clientes[ciudad]="Quito") → 270
