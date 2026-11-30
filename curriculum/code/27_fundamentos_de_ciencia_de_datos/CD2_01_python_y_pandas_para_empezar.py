# Fundamentos de Ciencia de Datos · CD2 · Python y pandas para empezar
#
# EXPLICADO FÁCIL:
# pandas es una hoja de cálculo programable: la misma idea que Excel, pero capaz de
# manejar millones de filas y repetirse sola.
#
# FÓRMULAS / SINTAXIS:
#   pd.read_csv
#   head
#   info
#   describe
#   shape
#   loc / iloc

import pandas as pd
ventas = pd.DataFrame({"mes":["ene","feb","mar","abr"],"unidades":[120,150,90,200],"precio":[10.0,10.0,11.5,11.5]})
ventas["ingreso"] = ventas["unidades"] * ventas["precio"]
print(ventas)
print(ventas["ingreso"].describe().round(1))

# --- RESULTADO ESPERADO ---
#    mes  unidades  precio  ingreso
# 0  ene       120    10.0   1200.0
# 1  feb       150    10.0   1500.0
# 2  mar        90    11.5   1035.0
# 3  abr       200    11.5   2300.0
# count       4.0
# mean     1508.8
# std       561.5
# min      1035.0
# 25%      1158.8
# 50%      1350.0
# 75%      1700.0
# max      2300.0
# Name: ingreso, dtype: float64
