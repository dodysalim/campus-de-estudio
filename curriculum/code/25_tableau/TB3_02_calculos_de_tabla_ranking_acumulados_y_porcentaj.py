# Tableau · TB3 · Cálculos de tabla: ranking, acumulados y porcentajes
#
# EXPLICADO FÁCIL:
# Calculan sobre los resultados que ya se ven en la tabla: el ranking, el acumulado
# del año, la diferencia con el mes anterior.
#
# FÓRMULAS / SINTAXIS:
#   RANK()
#   RUNNING_SUM()
#   WINDOW_AVG()
#   LOOKUP(-1)
#   % de total
#   pronóstico

import pandas as pd
s = pd.DataFrame({"Mes": ["Ene", "Feb", "Mar", "Abr"], "Ventas": [100, 120, 90, 150]})
s["Acumulado (RUNNING_SUM)"] = s.Ventas.cumsum()
s["Anterior (LOOKUP -1)"] = s.Ventas.shift(1)
s["% cambio"] = ((s.Ventas / s.Ventas.shift(1) - 1) * 100).round(1)
s["Media móvil 3"] = s.Ventas.rolling(3).mean().round(1)
s["Ranking"] = s.Ventas.rank(ascending=False).astype(int)
print(s.to_string(index=False))

# --- RESULTADO ESPERADO ---
# Mes  Ventas  Acumulado (RUNNING_SUM)  Anterior (LOOKUP -1)  % cambio  Media móvil 3  Ranking
# Ene     100                      100                   NaN       NaN            NaN        3
# Feb     120                      220                 100.0      20.0            NaN        2
# Mar      90                      310                 120.0     -25.0          103.3        4
# Abr     150                      460                  90.0      66.7          120.0        1
