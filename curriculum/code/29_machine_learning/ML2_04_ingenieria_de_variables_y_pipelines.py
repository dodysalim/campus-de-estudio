# Machine Learning · ML2 · Ingeniería de variables y pipelines
#
# EXPLICADO FÁCIL:
# Los modelos comen números. Preparar bien la comida (variables) vale más que cambiar
# de cocinero (algoritmo).
#
# FÓRMULAS / SINTAXIS:
#   StandardScaler
#   OneHotEncoder
#   ColumnTransformer
#   Pipeline
#   TF-IDF
#   fuga de datos

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
d = pd.DataFrame({"edad":[22,35,58,41,29,63],"ciudad":["Quito","Cuenca","Quito","Guayaquil","Cuenca","Quito"],"compra":[0,1,1,0,0,1]})
prep = ColumnTransformer([("n",StandardScaler(),["edad"]),("c",OneHotEncoder(),["ciudad"])])
m = Pipeline([("prep",prep),("clf",LogisticRegression())]).fit(d[["edad","ciudad"]], d["compra"])
print(m.predict(pd.DataFrame({"edad":[50],"ciudad":["Quito"]})))

# --- RESULTADO ESPERADO ---
# [1]
