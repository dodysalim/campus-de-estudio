# Google Sheets · GS2 · SI, BUSCARV, BUSCARX y SUMAR.SI.CONJUNTO en Sheets
#
# EXPLICADO FÁCIL:
# Las mismas ideas de Excel: condicionar, buscar y sumar con condiciones.
#
# FÓRMULAS / SINTAXIS:
#   =BUSCARX()
#   =SUMAR.SI.CONJUNTO()
#   =FILTER()
#   =SORT()
#   =UNIQUE()

import pandas as pd
v = pd.DataFrame({"Ciudad": ["Quito","Cuenca","Quito","Quito"], "Monto": [100, 80, 150, 70]})
print('=SUMAR.SI.CONJUNTO(B:B, A:A, "Quito") →', v[v.Ciudad=="Quito"].Monto.sum())
print("=FILTER(A:B, B:B>90) →\n", v[v.Monto>90].to_string(index=False))
print("=UNIQUE(A:A) →", list(v.Ciudad.unique()))

# --- RESULTADO ESPERADO ---
# =SUMAR.SI.CONJUNTO(B:B, A:A, "Quito") → 320
# =FILTER(A:B, B:B>90) →
#  Ciudad  Monto
#  Quito    100
#  Quito    150
# =UNIQUE(A:A) → ['Quito', 'Cuenca']
