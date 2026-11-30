# Machine Learning Engineering (MLOps) · ME2 · Guardar y servir un modelo como API
#
# EXPLICADO FÁCIL:
# Entrenar es cocinar; servir es abrir la ventanilla para que los clientes pidan. Una
# API recibe datos y devuelve la predicción.
#
# FÓRMULAS / SINTAXIS:
#   joblib
#   ONNX
#   FastAPI
#   Pydantic
#   Docker
#   /health
#   online / batch / streaming

import joblib, tempfile, os
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import numpy as np
X = np.array([[1],[2],[3],[4],[5],[6]]); y = np.array([0,0,0,1,1,1])
m = make_pipeline(StandardScaler(), LogisticRegression()).fit(X,y)
ruta = os.path.join(tempfile.mkdtemp(),"modelo.joblib"); joblib.dump(m, ruta)
cargado = joblib.load(ruta)
print(cargado.predict([[2.5],[5.5]]))

# --- RESULTADO ESPERADO ---
# [0 1]
