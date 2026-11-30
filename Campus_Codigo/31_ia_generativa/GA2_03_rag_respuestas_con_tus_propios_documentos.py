# IA Generativa · GA2 · RAG: respuestas con tus propios documentos
#
# EXPLICADO FÁCIL:
# El modelo no se sabe tus manuales, así que antes de responder le pasas los párrafos
# relevantes, como darle las hojas correctas a un estudiante en un examen a libro
# abierto.
#
# FÓRMULAS / SINTAXIS:
#   chunking
#   embeddings
#   recuperación top-k
#   reranker
#   búsqueda híbrida
#   citar fuentes

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
docs = ["La garantía cubre defectos de fábrica por 12 meses.","El envío a Quito tarda 2 días hábiles.","Las devoluciones se aceptan hasta 15 días después."]
vec = TfidfVectorizer().fit(docs)
q = "cuánto dura la garantía"
s = cosine_similarity(vec.transform([q]), vec.transform(docs))[0]
print("fragmento recuperado:", docs[s.argmax()])
print("prompt =", "Responde solo con este contexto: " + docs[s.argmax()] + " | Pregunta: " + q)

# --- RESULTADO ESPERADO ---
# fragmento recuperado: La garantía cubre defectos de fábrica por 12 meses.
# prompt = Responde solo con este contexto: La garantía cubre defectos de fábrica por 12 meses. | Pregunta: cuánto dura la garantía
