# Análisis de Datos · AD3 · Segmentación de clientes con RFM y k-means
#
# EXPLICADO FÁCIL:
# No todos los clientes son iguales: unos compran seguido y mucho, otros
# desaparecieron. Agruparlos permite tratarlos diferente.
#
# FÓRMULAS / SINTAXIS:
#   RFM
#   estandarizar
#   k-means
#   método del codo
#   silueta
#   perfilar segmentos

import pandas as pd, numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
d = pd.DataFrame({"R":[5,10,300,280,7,15],"F":[20,15,1,2,18,12],"M":[900,700,40,60,850,600]})
X = StandardScaler().fit_transform(d)
d["seg"] = KMeans(2, n_init=10, random_state=0).fit_predict(X)
print(d.groupby("seg").mean().round(0))

# --- RESULTADO ESPERADO ---
#          R     F      M
# seg
# 0    290.0   2.0   50.0
# 1      9.0  16.0  762.0
