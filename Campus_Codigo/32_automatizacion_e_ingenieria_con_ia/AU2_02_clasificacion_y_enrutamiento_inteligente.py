# Automatización e Ingeniería con IA · AU2 · Clasificación y enrutamiento inteligente
#
# EXPLICADO FÁCIL:
# Como un recepcionista que lee cada mensaje y lo envía al área correcta: soporte,
# ventas o facturación.
#
# FÓRMULAS / SINTAXIS:
#   TF-IDF + logística
#   embeddings
#   LLM con ejemplos
#   umbral de confianza
#   categoría 'otro'
#   ciclo de mejora

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
X = ["no me llega la factura","cobro doble en mi tarjeta","la app se cierra sola","no puedo iniciar sesión","quiero comprar 50 unidades","precio por mayor"]
y = ["facturación","facturación","técnico","técnico","ventas","ventas"]
m = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000)).fit(X,y)
msg = "se cobró dos veces mi factura"
p = m.predict_proba([msg])[0]
print(m.classes_[p.argmax()], round(p.max(),2))

# --- RESULTADO ESPERADO ---
# facturación 0.4
