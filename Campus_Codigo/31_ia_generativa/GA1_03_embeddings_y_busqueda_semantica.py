# IA Generativa · GA1 · Embeddings y búsqueda semántica
#
# EXPLICADO FÁCIL:
# Un embedding convierte un texto en una lista de números (coordenadas) de modo que
# frases con significado parecido quedan cerca en el mapa.
#
# FÓRMULAS / SINTAXIS:
#   cos(θ) = a·b/(‖a‖‖b‖)
#   vectores densos
#   HNSW
#   FAISS / pgvector
#   búsqueda semántica

import numpy as np
def cos(a,b): return float(a@b/(np.linalg.norm(a)*np.linalg.norm(b)))
# embeddings de juguete (3 dimensiones)
emb = {"perro":np.array([.9,.1,.0]),"gato":np.array([.8,.2,.1]),"auto":np.array([.0,.1,.9])}
print("perro~gato:", round(cos(emb["perro"],emb["gato"]),3))
print("perro~auto:", round(cos(emb["perro"],emb["auto"]),3))

# --- RESULTADO ESPERADO ---
# perro~gato: 0.984
# perro~auto: 0.012
