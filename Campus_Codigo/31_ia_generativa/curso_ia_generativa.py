#!/usr/bin/env python
# coding: utf-8

# # IA Generativa
# 
# Cómo funcionan los LLM, tokens, embeddings, transformers, prompting, salidas estructuradas, RAG, evaluación, agentes, ajuste fino, multimodal y seguridad.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **GA1**: 1. Qué es la IA generativa y un modelo de lenguaje; 2. Tokens y ventana de contexto; 3. Embeddings y búsqueda semántica; 4. La arquitectura Transformer y la atención
# - **GA2**: 1. Ingeniería de prompts: instrucciones que funcionan; 2. Salidas estructuradas y llamadas a funciones; 3. RAG: respuestas con tus propios documentos; 4. Evaluación de aplicaciones con LLM
# - **GA3**: 1. Agentes: modelos que planifican y usan herramientas; 2. Ajuste fino (fine-tuning), LoRA y cuándo usarlo; 3. Imágenes, audio y modelos multimodales; 4. Seguridad, ética y cumplimiento de la IA generativa


# ▶ Celda de preparación: ejecútala una vez al abrir el cuaderno.
# Define `ejecutar(lenguaje, codigo)`, que compila/ejecuta ejemplos escritos en otros lenguajes
# (necesitas tener instalado ese lenguaje: node, g++, go, javac/java, Rscript, bash).
# SQL se ejecuta con SQLite (incluido en Python) y conserva las tablas entre celdas.
import subprocess, tempfile, os, re, shutil, sqlite3, asyncio, threading
_SEMILLA = """
CREATE TABLE clientes(id INTEGER PRIMARY KEY, nombre TEXT, ciudad TEXT, edad INTEGER);
INSERT INTO clientes VALUES (1,'Ana','Guayaquil',28),(2,'Luis','Quito',35),(3,'María','Guayaquil',41),(4,'Pedro','Cuenca',22),(5,'Sofía','Quito',30);
CREATE TABLE productos(id INTEGER PRIMARY KEY, nombre TEXT, precio REAL, categoria TEXT);
INSERT INTO productos VALUES (1,'Laptop',800,'Tecnología'),(2,'Mouse',15,'Tecnología'),(3,'Escritorio',120,'Hogar'),(4,'Silla',60,'Hogar'),(5,'Libro',20,'Papelería');
CREATE TABLE pedidos(id INTEGER PRIMARY KEY, cliente_id INTEGER, producto_id INTEGER, cantidad INTEGER, fecha TEXT);
INSERT INTO pedidos VALUES (1,1,1,1,'2026-01-10'),(2,1,2,2,'2026-01-12'),(3,2,3,1,'2026-02-03'),(4,3,4,2,'2026-02-15'),(5,3,5,5,'2026-03-01'),(6,5,2,1,'2026-03-09'),(7,2,1,1,'2026-03-20');
"""
# asyncio.run funciona también dentro de Jupyter
_run_original = asyncio.run
def _run_nb(coro, **kw):
    try: asyncio.get_running_loop()
    except RuntimeError: return _run_original(coro, **kw)
    r = {}
    def t(): r["v"] = _run_original(coro, **kw)
    th = threading.Thread(target=t); th.start(); th.join(); return r["v"]
asyncio.run = _run_nb
_ENV = {**os.environ, "NO_COLOR": "1", "FORCE_COLOR": "0", "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "init.defaultBranch", "GIT_CONFIG_VALUE_0": "main"}
def _mostrar(p):
    s = (p.stdout or "") + (p.stderr or "")
    s = "\n".join(l for l in s.splitlines() if not l.startswith("Picked up JAVA_TOOL_OPTIONS"))
    print(s.rstrip() if s.strip() else "(sin salida)")
def _go_envolver(codigo):
    if re.search(r"^package\s+\w+", codigo, re.M): return codigo
    arriba, main, bloque = [], [], None
    for l in codigo.splitlines():
        if bloque is not None:
            bloque.append(l)
            if l.startswith("}") or l.startswith(")"): arriba.extend(bloque); arriba.append(""); bloque = None
        elif re.match(r"(func|type)\s", l) and not l.startswith("func main"):
            bloque = [l]
            if l.rstrip().endswith("}") and l.count("{") == l.count("}"): arriba.extend(bloque); bloque = None
        elif re.match(r"(import|const|var)\s", l) and l.rstrip().endswith("("): bloque = [l]
        elif re.match(r"(import)\s", l): arriba.append(l)
        else: main.append(l)
    if bloque: main = bloque + main
    cuerpo = "\n".join(main); extra = "\n".join(arriba)
    usados = [m for m in ("fmt", "strings", "sort", "errors", "os", "time", "sync", "math", "strconv", "bufio", "context", "encoding/json", "net/http", "regexp", "bytes", "io", "unicode") if re.search(r"\b" + m.split("/")[-1] + r"\.", codigo)]
    if re.search(r"^func main", codigo, re.M): cuerpo_f = cuerpo
    else: cuerpo_f = "func main() {\n" + cuerpo + "\n}"
    imp = "import (\n" + "\n".join('"%s"' % u for u in usados) + "\n)\n" if usados else ""
    return "package main\n" + imp + extra + "\n" + cuerpo_f + "\n"
def ejecutar(lenguaje, codigo, tiempo=40):
    d = tempfile.mkdtemp()
    try:
        if lenguaje == "sql":
            # Cada celda SQL parte de las tablas de práctica (clientes, productos, pedidos) recién creadas.
            con = sqlite3.connect(":memory:", isolation_level=None); con.executescript(_SEMILLA)
            sentencias, buf = [], ""
            for parte in codigo.split(";"):
                buf += parte + ";"
                if sqlite3.complete_statement(buf):
                    if buf.strip(";").strip(): sentencias.append(buf.strip())
                    buf = ""
            if buf.strip(";").strip(): sentencias.append(buf.strip().rstrip(";"))
            for sent in sentencias:
                try: cur = con.execute(sent)
                except Exception as e: print("⚠ SQLite:", e, "(este ejemplo usa sintaxis de otro motor, como PostgreSQL)"); continue
                if cur.description:
                    cols = [c[0] for c in cur.description]; filas = cur.fetchall()
                    print(" | ".join(cols)); print("-" * min(40, len(" | ".join(cols))))
                    for f in filas: print(" | ".join(str(int(x)) if isinstance(x, float) and x == int(x) else str(x) for x in f))
            return
        if shutil.which({"js": "node", "cpp": "g++", "go": "go", "java": "javac", "R": "Rscript", "sh": "bash"}[lenguaje]) is None:
            print("⚠ No tienes instalado el programa para ejecutar este lenguaje. Instálalo y vuelve a correr la celda."); return
        if lenguaje == "java":
            if re.search(r"org\.springframework|org\.junit|jdbc:|@RestController|@SpringBootApplication", codigo):
                print("(este ejemplo necesita Maven o Gradle con sus dependencias y, a veces, una base de datos: ábrelo en tu proyecto Java)"); return
            if not re.search(r"\bclass\s+\w+", codigo):  # fragmento "dentro de main": se envuelve en una clase
                codigo = "import java.util.*;\nimport java.util.function.*;\nimport java.util.stream.*;\npublic class Main {\n  public static void main(String[] args) throws Exception {\n" + codigo + "\n  }\n}\n"
            n = (re.search(r"public\s+class\s+(\w+)", codigo) or re.search(r"\bclass\s+(\w+)", codigo)).group(1)
            open(f"{d}/{n}.java", "w", encoding="utf-8").write(codigo)
            c = subprocess.run(["javac", f"{n}.java"], cwd=d, capture_output=True, text=True, timeout=tiempo)
            if c.returncode: _mostrar(c); return
            cmd = ["java", "-cp", d, n]
        elif lenguaje == "cpp":
            if not re.search(r"\bmain\s*\(", codigo):  # fragmento: se envuelve en main()
                cab = "\n".join(l for l in codigo.splitlines() if l.startswith("#include")); resto = "\n".join(l for l in codigo.splitlines() if not l.startswith("#include"))
                codigo = "#include <bits/stdc++.h>\nusing namespace std;\n" + cab + "\nint main() {\n" + resto + "\nreturn 0;\n}\n"
            elif "using namespace" not in codigo and "std::" not in codigo: codigo = "using namespace std;\n" + codigo
            open(f"{d}/p.cpp", "w", encoding="utf-8").write(codigo)
            c = subprocess.run(["g++", "-std=c++20", "p.cpp", "-o", "p"], cwd=d, capture_output=True, text=True, timeout=tiempo)
            if c.returncode: _mostrar(c); return
            cmd = [f"{d}/p"]
        else:
            if lenguaje == "go":
                if re.search(r"\"testing\"|ListenAndServe|go test", codigo): print("(ejemplo de pruebas o servidor: ejecútalo en tu terminal con go test / go run)"); return
                codigo = _go_envolver(codigo)
            nombre = {"js": "p.js", "go": "p.go", "R": "p.R", "sh": "p.sh"}[lenguaje]
            os.makedirs(f"{d}/trabajo"); open(f"{d}/{nombre}", "w", encoding="utf-8").write(codigo)
            ruta = os.path.join(d, nombre)
            cmd = {"js": ["node", ruta], "go": ["go", "run", ruta], "R": ["Rscript", ruta], "sh": ["bash", ruta]}[lenguaje]
            _mostrar(subprocess.run(cmd, cwd=f"{d}/trabajo", capture_output=True, text=True, timeout=tiempo, env=_ENV)); return
        _mostrar(subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=tiempo, env=_ENV))
    except subprocess.TimeoutExpired: print("⏱ Tardó demasiado.")
    finally: shutil.rmtree(d, ignore_errors=True)
def input(mensaje=""):  # modo demostración: en tu PC borra esta función para escribir tú los datos
    print(mensaje + "[demo: 7]"); return "7"


# # Bloque GA1

# ## GA1.1 · Qué es la IA generativa y un modelo de lenguaje
# 
# ### Explicado fácil
# Es como un autocompletado gigante: leyó enormes cantidades de texto y aprendió qué palabra suele venir después. De ahí sale la capacidad de redactar, resumir, traducir y programar.
# 
# ### Desarrollo
# La **IA generativa** crea contenido nuevo (texto, imagen, audio, video, código). Un **modelo de lenguaje grande (LLM)** predice el **siguiente token** dado el contexto. Se entrena en tres etapas: **preentrenamiento** (predecir texto a gran escala) → **ajuste fino supervisado** (seguir instrucciones) → **alineación** (preferencias humanas, seguridad).
# 
# Limitaciones: puede **alucinar** (afirmar con seguridad algo falso), tiene una **fecha de corte** de conocimiento y no «sabe» lo que no está en su contexto. Úsalo como asistente cuyo trabajo se verifica, no como fuente infalible.
# 
# ### Fórmulas y reglas
# 
# ```
# LLM
# siguiente token
# preentrenamiento → ajuste fino → alineación
# alucinación
# fecha de corte
# ```
# 

# ### Otro ejemplo
# 
# ```
# Entrada: «La capital de Ecuador es»
# Modelo: calcula probabilidades del siguiente token
#   «Quito» 0,96 · «Guayaquil» 0,02 · …
# Salida: «Quito»  (se repite token a token)
# ```

# ### Ejercicios
# 1. ¿Qué es una alucinación?
# 2. ¿Qué es RLHF?
# 3. ¿Por qué el modelo tiene fecha de corte?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una afirmación falsa dicha con seguridad
# 2. Aprendizaje por refuerzo con retroalimentación humana
# 3. Porque solo vio datos hasta cierta fecha
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace básicamente un LLM?
# - A) Busca en internet
# - B) Ejecuta código
# - C) Guarda archivos
# - D) Predice el siguiente token
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Genera token por token.
# 
# </details>

# ## GA1.2 · Tokens y ventana de contexto
# 
# ### Explicado fácil
# El modelo no lee letras ni palabras completas, sino trocitos llamados tokens, como piezas de LEGO de texto.
# 
# ### Desarrollo
# Un **token** es un fragmento de texto (palabra, parte de palabra o símbolo), construido con algoritmos como BPE. En español 1 palabra ≈ 1,5–2 tokens; en inglés ≈ 1,3.
# 
# La **ventana de contexto** es el máximo de tokens (entrada + salida) que el modelo maneja a la vez. Costo y latencia dependen de los tokens:
# 
# $$\text{costo}=t_{\text{entrada}}\cdot p_{\text{ent}}+t_{\text{salida}}\cdot p_{\text{sal}}$$
# 
# Un contexto más largo no garantiza que el modelo use bien todo el contenido; lo importante conviene ponerlo de forma clara y concisa.
# 
# ### Sintaxis clave
# 
# ```
# token ≈ ¾ de palabra (inglés)
# ventana de contexto
# costo = tokens × precio
# BPE
# ```
# 


def tokenizar(texto, vocab):
    out, i = [], 0
    while i < len(texto):
        for n in range(min(8, len(texto)-i), 0, -1):
            if texto[i:i+n] in vocab: out.append(texto[i:i+n]); i += n; break
        else: out.append(texto[i]); i += 1
    return out
vocab = {"inter","na","cional","ización","hola"," ","mundo"}
print(tokenizar("internacionalización hola mundo", vocab))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['inter', 'na', 'cional', 'ización', ' ', 'hola', ' ', 'mundo']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un token?
# 2. ¿Por qué importan los tokens?
# 3. ¿Qué algoritmo es común para crear tokens?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un fragmento de texto
# 2. Determinan costo, límites y latencia
# 3. BPE
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es la ventana de contexto?
# - A) El máximo de tokens que el modelo puede considerar
# - B) El tamaño del modelo
# - C) El tiempo de respuesta
# - D) El precio
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Incluye entrada y salida.
# 
# </details>

# ## GA1.3 · Embeddings y búsqueda semántica
# 
# ### Explicado fácil
# Un embedding convierte un texto en una lista de números (coordenadas) de modo que frases con significado parecido quedan cerca en el mapa.
# 
# ### Desarrollo
# Un **embedding** es un vector denso que representa significado. Textos parecidos quedan cerca. La similitud se mide con el coseno:
# 
# $$\cos\theta=\frac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\,\|\mathbf{b}\|}\in[-1,1]$$
# 
# Ejemplo: $\mathbf a=(1,2)$ y $\mathbf b=(2,4)$ tienen $\cos\theta=1$ (misma dirección). Los vectores se guardan en bases vectoriales (FAISS, pgvector, Qdrant, Chroma) con índices aproximados como HNSW. Esto permite **búsqueda semántica**: encontrar por significado, no por palabras exactas.
# 
# ### Sintaxis clave
# 
# ```
# cos(θ) = a·b/(‖a‖‖b‖)
# vectores densos
# HNSW
# FAISS / pgvector
# búsqueda semántica
# ```
# 


import numpy as np
def cos(a,b): return float(a@b/(np.linalg.norm(a)*np.linalg.norm(b)))
# embeddings de juguete (3 dimensiones)
emb = {"perro":np.array([.9,.1,.0]),"gato":np.array([.8,.2,.1]),"auto":np.array([.0,.1,.9])}
print("perro~gato:", round(cos(emb["perro"],emb["gato"]),3))
print("perro~auto:", round(cos(emb["perro"],emb["auto"]),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# perro~gato: 0.984
# perro~auto: 0.012
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una base vectorial?
# 2. ¿Qué es HNSW?
# 3. ¿Para qué sirven los embeddings?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una base optimizada para buscar vectores similares
# 2. Un índice aproximado de vecinos cercanos
# 3. Para buscar por significado
# 
# </details>
# 
# ### Pregunta de práctica
# Un coseno cercano a 1 indica…
# - A) Errores
# - B) Significados opuestos
# - C) Significados muy parecidos
# - D) Textos largos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Vectores con la misma dirección.
# 
# </details>

# ## GA1.4 · La arquitectura Transformer y la atención
# 
# ### Explicado fácil
# Al leer 'el banco del parque', tu cerebro presta atención a 'parque' para saber que no es un banco financiero. La atención hace eso: cada palabra mira a las demás para entender su contexto.
# 
# ### Desarrollo
# El **Transformer** procesa todos los tokens en paralelo con **autoatención**: cada token calcula pesos sobre los demás mediante consultas (Q), claves (K) y valores (V):
# 
# $$\text{Atención}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d}}\right)V$$
# 
# Varias «cabezas» capturan distintas relaciones. En generación se usa una **máscara causal** (no ver el futuro). Al muestrear: la **temperatura** controla la aleatoriedad (baja = más determinista) y **top-p** limita el conjunto de candidatos. Para extracción de datos usa temperatura baja; para ideas creativas, más alta.
# 
# #### 💬 Conversación de estudio: «Cómo «piensa» un modelo de lenguaje»
# 
# **Profesora Inés:** Un modelo de lenguaje predice el siguiente token. ¿Qué es un token?
# 
# **Estudiante Bruno:** Un fragmento de texto: puede ser una palabra, parte de una palabra o un signo.
# 
# **Inés:** ¿Y qué limita cuánto texto puede considerar a la vez?
# 
# **Bruno:** La ventana de contexto, medida en tokens.
# 
# **Inés:** ¿Cómo representa el modelo el significado?
# 
# **Bruno:** Con embeddings, vectores donde textos parecidos quedan cerca; sirven para búsqueda semántica. Y el Transformer usa atención para ponderar qué palabras importan para cada otra.
# 
# ### Sintaxis clave
# 
# ```
# Atención = softmax(QKᵀ/√d)·V
# cabezas múltiples
# máscara causal
# temperatura
# top-p
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Temperatura = 0,2  → respuestas más deterministas y conservadoras
# Temperatura = 1,0  → más variedad y creatividad
# top-p = 0,9        → muestrea solo entre los tokens que suman 90 % de probabilidad
# ```

# ### Ejercicios
# 1. ¿Qué hace subir la temperatura?
# 2. ¿Qué es la máscara causal?
# 3. ¿Qué son Q, K y V?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Más aleatoriedad en la generación
# 2. Impide mirar tokens futuros
# 3. Consultas, claves y valores de la atención
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué permite la autoatención?
# - A) Guardar el historial
# - B) Reducir el tamaño de datos
# - C) Que cada token pondere la relevancia de los demás
# - D) Borrar tokens
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Pesos de relevancia entre tokens.
# 
# </details>

# # Bloque GA2

# ## GA2.1 · Ingeniería de prompts: instrucciones que funcionan
# 
# ### Explicado fácil
# Es como darle una tarea a un practicante brillante pero que no sabe nada de tu empresa: sé claro, da contexto, ejemplos y el formato exacto que esperas.
# 
# ### Desarrollo
# Elementos de un buen prompt: **rol y objetivo**, contexto, tarea concreta, restricciones, **formato de salida** y ejemplos (*few-shot*). Técnicas: pasos explícitos, pedir razonar antes de responder, separar instrucciones y datos con delimitadores.
# 
# ```
# Eres un analista de soporte. Clasifica el mensaje en: facturación, técnico u otro.
# Responde SOLO con JSON: {"categoria": "...", "motivo": "..."}.
# Mensaje (entre <m></m>): <m>{texto}</m>
# ```
# 
# Itera con **evaluaciones**, no por intuición: un cambio que mejora un ejemplo puede empeorar otros diez.
# 
# ### Sintaxis clave
# 
# ```
# rol
# contexto
# tarea
# restricciones
# formato
# few-shot
# delimitadores
# iterar con evaluaciones
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Rol: Eres analista de atención al cliente.
# Tarea: Clasifica el mensaje en {facturación, técnico, ventas}.
# Reglas: responde solo con JSON; si no encaja, usa "otro".
# Ejemplo:
#   Mensaje: «No me llega la factura» → {"categoria":"facturación"}
# Mensaje: «"""{texto}"""»
# ```

# ### Ejercicios
# 1. ¿Para qué sirven los delimitadores?
# 2. ¿Qué mejora pedir razonar paso a paso?
# 3. ¿Cómo se mejora un prompt de forma fiable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para separar instrucciones de datos
# 2. La precisión en problemas de varios pasos
# 3. Evaluándolo con casos de prueba
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un prompt few-shot?
# - A) Uno sin instrucciones
# - B) Uno con ejemplos de entrada y salida
# - C) Uno con imágenes
# - D) Uno muy corto
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Muestra el patrón esperado.
# 
# </details>

# ## GA2.2 · Salidas estructuradas y llamadas a funciones
# 
# ### Explicado fácil
# Para que un programa use la respuesta, no puede ser un párrafo libre: debe ser un formato que el código entienda, como JSON.
# 
# ### Desarrollo
# Se pide JSON conforme a un **esquema** (JSON Schema/Pydantic) y se **valida**; si falla, se reintenta o repara. Las **llamadas a funciones** (*tool calling*) permiten que el modelo pida ejecutar una herramienta con argumentos estructurados (consultar una base de datos, calcular, enviar un correo); **tu código** la ejecuta y devuelve el resultado.
# 
# ```python
# class Ticket(BaseModel):
#     categoria: Literal["facturacion", "tecnico", "otro"]
#     urgencia: int = Field(ge=1, le=5)
# ```
# 
# Seguridad: permisos mínimos para cada herramienta y confirmación humana antes de acciones irreversibles.
# 
# ### Sintaxis clave
# 
# ```
# JSON Schema
# validación
# tool calling
# reintento
# permisos mínimos
# ```
# 


import json
respuesta = '{"producto":"laptop","cantidad":2,"urgente":true}'
esquema = {"producto":str,"cantidad":int,"urgente":bool}
datos = json.loads(respuesta)
valido = all(k in datos and isinstance(datos[k], t) for k,t in esquema.items())
print("válido:", valido, datos)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# válido: True {'producto': 'laptop', 'cantidad': 2, 'urgente': True}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Por qué validar el JSON?
# 2. ¿Qué es tool calling?
# 3. ¿Qué principio aplicar a las herramientas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Porque el modelo puede equivocarse de formato
# 2. Pedir al modelo que invoque funciones con argumentos estructurados
# 3. Permisos mínimos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Quién ejecuta realmente una herramienta en tool calling?
# - A) La aplicación
# - B) El modelo
# - C) El usuario
# - D) La GPU
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El modelo solo propone la llamada.
# 
# </details>

# ## GA2.3 · RAG: respuestas con tus propios documentos
# 
# ### Explicado fácil
# El modelo no se sabe tus manuales, así que antes de responder le pasas los párrafos relevantes, como darle las hojas correctas a un estudiante en un examen a libro abierto.
# 
# ### Desarrollo
# **RAG** (*Retrieval-Augmented Generation*):
# 
# 1. Dividir los documentos en fragmentos (*chunking*, con solapamiento).
# 2. Calcular embeddings y guardarlos.
# 3. Ante una pregunta, **recuperar** los fragmentos más similares (top-$k$).
# 4. Construir un prompt con esos fragmentos.
# 5. Generar la respuesta **citando fuentes**.
# 
# Mejoras: búsqueda híbrida (semántica + palabras clave), *reranker*, metadatos y filtros. Falla típica: mala recuperación; si el fragmento correcto no llega al prompt, ningún modelo puede acertar. Indica «no sé» cuando no hay evidencia.
# 
# ### Sintaxis clave
# 
# ```
# chunking
# embeddings
# recuperación top-k
# reranker
# búsqueda híbrida
# citar fuentes
# ```
# 


from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
docs = ["La garantía cubre defectos de fábrica por 12 meses.","El envío a Quito tarda 2 días hábiles.","Las devoluciones se aceptan hasta 15 días después."]
vec = TfidfVectorizer().fit(docs)
q = "cuánto dura la garantía"
s = cosine_similarity(vec.transform([q]), vec.transform(docs))[0]
print("fragmento recuperado:", docs[s.argmax()])
print("prompt =", "Responde solo con este contexto: " + docs[s.argmax()] + " | Pregunta: " + q)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# fragmento recuperado: La garantía cubre defectos de fábrica por 12 meses.
# prompt = Responde solo con este contexto: La garantía cubre defectos de fábrica por 12 meses. | Pregunta: cuánto dura la garantía
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es chunking?
# 2. ¿Qué hace un reranker?
# 3. ¿Qué es búsqueda híbrida?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dividir documentos en fragmentos
# 2. Reordena los fragmentos recuperados por relevancia
# 3. Combinar palabras clave y vectores
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué ventaja principal ofrece RAG?
# - A) Reducir tokens a cero
# - B) Usar datos propios y actuales sin reentrenar
# - C) Quitar la ventana de contexto
# - D) Aumentar la temperatura
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Fundamenta la respuesta en documentos.
# 
# </details>

# ## GA2.4 · Evaluación de aplicaciones con LLM
# 
# ### Explicado fácil
# No basta con 'parece que funciona': necesitas un examen fijo con preguntas y respuestas esperadas para saber si mejoraste o empeoraste.
# 
# ### Desarrollo
# Crea un **conjunto de evaluación** (*golden set*) con casos reales y respuestas esperadas. Métricas según la tarea: exactitud exacta, F1, cumplimiento de formato, **fidelidad al contexto** (*groundedness*), relevancia de la recuperación (recall@k) y «LLM como juez» con una rúbrica clara (verificada contra juicio humano). Ejecuta las pruebas de **regresión** antes de cada cambio de prompt o modelo y revisa las trazas de los fallos.
# 
# #### 💬 Conversación de estudio: «Prompts y RAG»
# 
# **Ingeniera Paola:** Un buen prompt indica el rol, la tarea, el contexto y el formato de la respuesta.
# 
# **Dev Andrés:** Quiero que responda con los manuales de mi empresa.
# 
# **Paola:** Entonces RAG: divides los documentos, calculas embeddings, buscas los fragmentos más cercanos a la pregunta y los pasas al modelo como contexto.
# 
# **Andrés:** ¿Y si necesito datos estructurados?
# 
# **Paola:** Pides salida en JSON y usas llamadas a funciones. Y evalúas con un conjunto de preguntas de prueba para detectar errores o invenciones.
# 
# ### Fórmulas y reglas
# 
# ```
# golden set
# groundedness
# recall@k
# LLM como juez
# pruebas de regresión
# trazas
# ```
# 

# ### Otro ejemplo
# 
# ```
# Evaluación de un asistente RAG:
# • 100 preguntas reales con respuesta esperada y fuente
# • recall@5 de la recuperación: ¿está el fragmento correcto?
# • Fidelidad: ¿cada afirmación está en el contexto?
# • Formato JSON válido: 100 %
# • Latencia p95 < 3 s · Costo < $0,01 por consulta
# ```

# ### Ejercicios
# 1. ¿Qué mide la fidelidad (groundedness)?
# 2. ¿Qué riesgo tiene el LLM como juez?
# 3. ¿Qué es recall@k en RAG?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Si la respuesta se apoya en el contexto dado
# 2. Sesgos; hay que calibrarlo con humanos
# 3. Si el fragmento correcto está entre los k recuperados
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un golden set?
# - A) Un conjunto fijo de casos con resultados esperados
# - B) Un modelo de oro
# - C) Un tipo de GPU
# - D) Un dataset de imágenes
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Sirve para medir mejoras y regresiones.
# 
# </details>

# # Bloque GA3

# ## GA3.1 · Agentes: modelos que planifican y usan herramientas
# 
# ### Explicado fácil
# Un asistente que no solo responde, sino que decide pasos: busca, calcula, consulta la agenda, revisa el resultado y vuelve a intentar.
# 
# ### Desarrollo
# Un **agente** es un bucle: observar → razonar/planificar → actuar con una herramienta → observar el resultado → repetir hasta cumplir el objetivo. Patrones: **ReAct**, planificar y ejecutar, reflexión (autocrítica) y multiagente. Elementos: memoria, herramientas (incluidas las expuestas por **MCP**), límite de pasos y **aprobación humana** para acciones sensibles. Más autonomía implica más riesgo: empieza con tareas acotadas y permisos mínimos.
# 
# ### Fórmulas y reglas
# 
# ```
# bucle del agente
# ReAct
# memoria
# multiagente
# límite de pasos
# aprobación humana
# MCP
# ```
# 

# ### Otro ejemplo
# 
# ```
# Objetivo: «Reserva una sala para mañana a las 10»
# 1. Pensar: necesito ver disponibilidad → herramienta consultar_agenda()
# 2. Observar: sala B libre
# 3. Pensar: reservar → herramienta reservar(sala='B', hora='10:00')   [pide aprobación]
# 4. Responder: «Reservé la sala B a las 10:00».
# ```

# ### Ejercicios
# 1. ¿Qué es ReAct?
# 2. ¿Qué es la inyección de prompts?
# 3. ¿Qué es MCP?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Alternar razonamiento y acciones con herramientas
# 2. Instrucciones maliciosas escondidas en el contenido que lee el agente
# 3. Un protocolo estándar para conectar herramientas a los modelos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué control es clave para acciones irreversibles de un agente?
# - A) Más tokens
# - B) Aprobación humana
# - C) Quitar herramientas de lectura
# - D) Más temperatura
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El humano confirma lo sensible.
# 
# </details>

# ## GA3.2 · Ajuste fino (fine-tuning), LoRA y cuándo usarlo
# 
# ### Explicado fácil
# Antes de reentrenar a un empleado por meses, prueba darle mejores instrucciones y manuales. El ajuste fino se usa cuando eso no basta.
# 
# ### Desarrollo
# Orden recomendado: **1) mejorar el prompt → 2) añadir RAG → 3) ajuste fino**. El ajuste fino enseña **estilo, formato o tareas específicas** con ejemplos de entrada/salida de alta calidad (cientos a miles); no es la forma adecuada de «cargar conocimiento» que cambia. Técnicas eficientes: **LoRA/QLoRA**, que entrenan pocos parámetros adicionales. Riesgos: olvido catastrófico y ejemplos de mala calidad (el modelo aprende los errores).
# 
# ### Fórmulas y reglas
# 
# ```
# prompt → RAG → fine-tuning
# LoRA / QLoRA
# calidad de ejemplos
# olvido catastrófico
# ```
# 

# ### Otro ejemplo
# 
# ```
# ¿Cuándo hacer fine-tuning?
# ✔ Formato o tono muy específico y constante
# ✔ Tarea repetitiva con muchos ejemplos etiquetados
# ✔ Necesidad de un modelo pequeño y barato con buen desempeño
# ✘ Para añadir conocimiento cambiante → mejor RAG
# ```

# ### Ejercicios
# 1. ¿Qué se prueba antes del fine-tuning?
# 2. ¿Qué es olvido catastrófico?
# 3. ¿Es buen método para conocimiento cambiante?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Mejores prompts y RAG
# 2. Perder capacidades previas al ajustar
# 3. No, mejor RAG
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué ventaja da LoRA?
# - A) Quita sesgos
# - B) Elimina el preentrenamiento
# - C) Entrena pocos parámetros adicionales con menos costo
# - D) Aumenta la ventana
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ajuste eficiente en parámetros.
# 
# </details>

# ## GA3.3 · Imágenes, audio y modelos multimodales
# 
# ### Explicado fácil
# Pasar de escribir a dibujar, hablar y ver: los modelos multimodales entienden varios tipos de datos a la vez.
# 
# ### Desarrollo
# **Imágenes:** modelos de **difusión** parten de ruido y lo refinan paso a paso guiados por el texto. **Visión-lenguaje:** describir imágenes, leer tablas y gráficos, OCR. **Audio:** reconocimiento de voz (Whisper) y síntesis (TTS). Cuidado con los derechos de autor, el consentimiento al clonar voces e imágenes de personas reales, y las marcas de agua o etiquetas que indican contenido generado.
# 
# ### Sintaxis clave
# 
# ```
# difusión
# visión-lenguaje
# OCR
# Whisper
# TTS
# marca de agua
# derechos de autor
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Flujo de procesamiento de facturas (multimodal):
# Foto/PDF → modelo de visión → JSON {proveedor, fecha, total, IVA}
# → validación (suma de líneas = total) → ERP
# Si la validación falla → revisión humana
# ```

# ### Ejercicios
# 1. ¿Qué modelo transcribe voz a texto?
# 2. ¿Qué riesgo tienen los deepfakes?
# 3. ¿Qué se valida en el flujo de facturas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Whisper
# 2. Suplantación y desinformación
# 3. Que la suma de líneas coincida con el total
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo generan imágenes los modelos de difusión?
# - A) Refinando ruido paso a paso guiados por texto
# - B) Copiando imágenes
# - C) Buscando en internet
# - D) Con reglas fijas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Eliminan ruido iterativamente.
# 
# </details>

# ## GA3.4 · Seguridad, ética y cumplimiento de la IA generativa
# 
# ### Explicado fácil
# Una herramienta poderosa necesita reglas: no todo lo que el modelo puede hacer debe hacerlo.
# 
# ### Desarrollo
# Riesgos: alucinaciones, filtración de datos, **inyección de prompts** (directa e indirecta: instrucciones escondidas en documentos o páginas web), *jailbreaks*, sesgos, uso indebido, dependencia excesiva, propiedad intelectual y privacidad. **Defensa en capas:** filtrar entradas y salidas, aislar instrucciones de datos, **mínimo privilegio** en herramientas, *red teaming*, registro y auditoría. Cumple la normativa aplicable (por ejemplo, la Ley de IA de la UE y las leyes de protección de datos).
# 
# #### 💬 Conversación de estudio: «Agentes y ética»
# 
# **Líder Diego:** Un agente es un modelo que planifica y usa herramientas: busca, calcula y llama a APIs, repitiendo hasta cumplir el objetivo.
# 
# **Ingeniera Carla:** ¿Cuándo hago fine-tuning?
# 
# **Diego:** Para ajustar estilo o formato; con LoRA se entrena una fracción pequeña de parámetros. Para conocimiento que cambia, suele convenir RAG.
# 
# **Carla:** ¿Y los riesgos?
# 
# **Diego:** Sesgos, privacidad, derechos de autor y mal uso. Hay que evaluar, poner límites y mantener supervisión humana.
# 
# ### Fórmulas y reglas
# 
# ```
# inyección de prompts
# jailbreak
# red teaming
# mínimo privilegio
# filtros
# auditoría
# AI Act
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación antes de lanzar:
# ☐ ¿Datos personales protegidos y minimizados?
# ☐ ¿Filtros de entrada y salida activos?
# ☐ ¿Las herramientas tienen permisos mínimos?
# ☐ ¿Hay revisión humana en acciones críticas?
# ☐ ¿Se hizo red teaming?
# ☐ ¿El usuario sabe que habla con una IA?
# ```

# ### Ejercicios
# 1. ¿Qué es red teaming?
# 2. ¿Qué dato nunca se le da al modelo?
# 3. ¿Qué es defensa en capas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Atacar el sistema a propósito para encontrar fallos
# 2. Secretos y credenciales
# 3. Varios controles combinados, no uno solo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es la inyección indirecta de prompts?
# - A) Una prueba unitaria
# - B) Un error de red
# - C) Instrucciones maliciosas ocultas en documentos o páginas que el modelo lee
# - D) Un tipo de embedding
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El contenido externo manipula al modelo.
# 
# </details>
