# Excel · XL2 · SUMAR.SI.CONJUNTO, CONTAR.SI y PROMEDIO.SI
#
# EXPLICADO FÁCIL:
# Sumar solo lo que cumple una condición: las ventas de Quito, las de enero, las
# mayores a $100…
#
# FÓRMULAS / SINTAXIS:
#   =SUMAR.SI.CONJUNTO(ventas;ciudad;"Quito";mes;"Ene")
#   =CONTAR.SI(rango;">100")

import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito", "Quito", "Cuenca", "Quito", "Cuenca"], "Mes": ["Ene", "Feb", "Ene", "Ene", "Feb"], "Ventas": [100, 150, 80, 120, 90]})
print('=SUMAR.SI.CONJUNTO(Ventas;Ciudad;"Quito";Mes;"Ene") →', df[(df.Ciudad == "Quito") & (df.Mes == "Ene")].Ventas.sum())
print('=CONTAR.SI(Ventas;">100")                           →', (df.Ventas > 100).sum())
print('=PROMEDIO.SI.CONJUNTO(Ventas;Ciudad;"Cuenca")      →', df[df.Ciudad == "Cuenca"].Ventas.mean())

# --- RESULTADO ESPERADO ---
# =SUMAR.SI.CONJUNTO(Ventas;Ciudad;"Quito";Mes;"Ene") → 220
# =CONTAR.SI(Ventas;">100")                           → 2
# =PROMEDIO.SI.CONJUNTO(Ventas;Ciudad;"Cuenca")      → 85.0
