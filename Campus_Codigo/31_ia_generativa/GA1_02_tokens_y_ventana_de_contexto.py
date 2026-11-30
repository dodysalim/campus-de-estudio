# IA Generativa · GA1 · Tokens y ventana de contexto
#
# EXPLICADO FÁCIL:
# El modelo no lee letras ni palabras completas, sino trocitos llamados tokens, como
# piezas de LEGO de texto.
#
# FÓRMULAS / SINTAXIS:
#   token ≈ ¾ de palabra (inglés)
#   ventana de contexto
#   costo = tokens × precio
#   BPE

def tokenizar(texto, vocab):
    out, i = [], 0
    while i < len(texto):
        for n in range(min(8, len(texto)-i), 0, -1):
            if texto[i:i+n] in vocab: out.append(texto[i:i+n]); i += n; break
        else: out.append(texto[i]); i += 1
    return out
vocab = {"inter","na","cional","ización","hola"," ","mundo"}
print(tokenizar("internacionalización hola mundo", vocab))

# --- RESULTADO ESPERADO ---
# ['inter', 'na', 'cional', 'ización', ' ', 'hola', ' ', 'mundo']
