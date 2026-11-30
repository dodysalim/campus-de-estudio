# Ciencia de Datos · 17 · Proyecto 3: modelo predictivo y API
#
# EXPLICADO FÁCIL:
# Aquí entrenas un modelo que predice algo útil (por ejemplo, qué clientes se irán) y
# lo pones a disposición de otros con una API, como abrir una ventanilla donde
# cualquiera pregunta y el modelo responde.
#
# FÓRMULAS / SINTAXIS:
#   Flujo: datos → features → train/test → modelo → métricas → API /predict → Docker

@app.post("/predict")
def predict(cliente: Cliente):
    return {"probabilidad_abandono": modelo.predict_proba(...)}
