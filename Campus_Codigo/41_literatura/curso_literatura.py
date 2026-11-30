#!/usr/bin/env python
# coding: utf-8

# # Literatura
# 
# Géneros, recursos, narración y métrica, historia de la literatura universal e hispanoamericana, literatura ecuatoriana, cómo analizar obras y plan de lectura.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **LT1**: 1. Qué es la literatura y los géneros literarios; 2. Recursos literarios y figuras retóricas; 3. Elementos de la narración: narrador, personajes, tiempo y espacio; 4. Verso, métrica, rima y estrofas
# - **LT2**: 1. Antigüedad clásica y Edad Media; 2. Renacimiento y Siglo de Oro español; 3. Romanticismo y Realismo; 4. Modernismo y vanguardias; 5. El Boom latinoamericano y el realismo mágico
# - **LT3**: 1. Literatura ecuatoriana: de la Colonia al siglo XIX; 2. El realismo social y el Grupo de Guayaquil; 3. Poesía ecuatoriana y literatura contemporánea; 4. Cómo analizar una obra literaria y escribir un comentario; 5. Plan de lectura, reseña y hábito lector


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


# # Bloque LT1

# ## LT1.1 · Qué es la literatura y los géneros literarios
# 
# ### Explicado fácil
# La literatura es el arte de contar, sentir y pensar con palabras: es como una película, pero la proyector está en tu imaginación.
# 
# ### Desarrollo
# La **literatura** es el arte que usa el lenguaje con intención estética para expresar emociones, ideas y mundos imaginados. No solo informa: busca conmover, hacer pensar y embellecer la palabra (**función poética**). Géneros:
# 
# | Género | Característica | Formas |
# |---|---|---|
# | **Lírico** | Expresa sentimientos | poema, oda, elegía |
# | **Narrativo** | Cuenta hechos | cuento, novela, fábula |
# | **Dramático** | Se representa | tragedia, comedia |
# | **Ensayístico** | Expone ideas | ensayo, crónica |
# 
# ### Fórmulas y reglas
# 
# ```
# lírico (sentimiento)
# narrativo (hechos)
# dramático (representación)
# ensayístico (ideas)
# ```
# 

# ### Otro ejemplo
# 
# ```
# GÉNERO       FORMA            EJEMPLOS DE FORMAS
# Lírico       verso            soneto, oda, elegía, himno
# Narrativo    prosa (o verso)  cuento, novela, fábula, leyenda
# Dramático    diálogo          tragedia, comedia, drama
# Ensayístico  prosa            ensayo, crónica, artículo de opinión
# 
# Pregunta guía: ¿el texto expresa un sentimiento (lírico),
# cuenta una historia (narrativo) o se escribe para actuarse (dramático)?
# ```

# ### Ejercicios
# 1. ¿Qué es el yo poético?
# 2. ¿Qué es un texto polisémico?
# 3. Nombra dos formas narrativas.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La voz que expresa los sentimientos en un poema
# 2. Uno que admite varias interpretaciones
# 3. Cuento y novela
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué género es una obra escrita para ser representada?
# - A) Ensayístico
# - B) Lírico
# - C) Dramático
# - D) Narrativo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El dramático usa diálogos y acotaciones.
# 
# </details>

# ## LT1.2 · Recursos literarios y figuras retóricas
# 
# ### Explicado fácil
# Son los «efectos especiales» de la escritura: hacen que una frase brille, se escuche o se vea.
# 
# ### Desarrollo
# Recursos literarios y figuras retóricas:
# 
# - **Símil:** compara con nexo («dulce *como* la miel»).
# - **Metáfora:** identifica sin nexo («tu voz es miel»).
# - **Personificación:** da rasgos humanos a lo no humano («el viento susurra»).
# - **Hipérbole:** exageración («te lo dije mil veces»).
# - **Antítesis:** contraste de ideas opuestas.
# - **Aliteración:** repetición de sonidos.
# - **Anáfora:** repetición de palabras al inicio de versos o frases.
# 
# Al analizar un texto no basta nombrar la figura: explica **qué efecto produce**.
# 
# ### Fórmulas y reglas
# 
# ```
# símil (como)
# metáfora (es)
# personificación
# hipérbole
# antítesis
# aliteración
# anáfora
# ```
# 

# ### Otro ejemplo
# 
# ```
# FRASE                                   RECURSO
# «Tus ojos son dos luceros»              metáfora
# «Corre como el viento»                  símil
# «La noche nos abrazó»                   personificación
# «Te esperé una eternidad»               hipérbole
# «Grande y pequeño a la vez»             antítesis
# «Pum, pum, pum, golpeaba la puerta»    onomatopeya
# «Vivo sin vivir en mí» (idea clásica)   paradoja
# ```

# ### Ejercicios
# 1. ¿Cuál es la diferencia entre símil y metáfora?
# 2. ¿Qué es una hipérbole?
# 3. ¿Qué es una sinestesia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El símil usa un nexo (como, cual); la metáfora identifica directamente
# 2. Una exageración
# 3. La mezcla de sensaciones de sentidos distintos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué recurso es «el sol sonríe»?
# - A) Antítesis
# - B) Personificación
# - C) Onomatopeya
# - D) Hipérbole
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se le da una acción humana al sol.
# 
# </details>

# ## LT1.3 · Elementos de la narración: narrador, personajes, tiempo y espacio
# 
# ### Explicado fácil
# Una historia es una obra de teatro con cuatro cosas: quién la cuenta, quiénes la viven, cuándo pasa y dónde pasa.
# 
# ### Desarrollo
# El **narrador** es la voz que cuenta: en primera persona puede ser **protagonista** (yo participa) o **testigo** (yo observa); en tercera persona puede ser **omnisciente** (lo sabe todo, incluso pensamientos), de conocimiento relativo u objetivo (solo describe lo que se ve).
# 
# Estructura: **planteamiento → nudo → desenlace**. El tiempo puede ser lineal o alterado (**analepsis** o *flashback*, y prolepsis). Los personajes son principales o secundarios, planos o redondos. El espacio y la atmósfera crean el ambiente.
# 
# ### Fórmulas y reglas
# 
# ```
# planteamiento
# nudo
# desenlace
# narrador: 1.ª persona / testigo / omnisciente
# analepsis (flashback)
# ```
# 

# ### Otro ejemplo
# 
# ```
# ANÁLISIS RÁPIDO DE UN CUENTO (plantilla)
# Narrador: tercera persona omnisciente
# Protagonista: una niña que migra con su familia (personaje redondo)
# Antagonista: la pobreza / un patrón injusto
# Tiempo: 1930; relato lineal con un flashback a su infancia
# Espacio: una hacienda y luego el puerto
# Planteamiento → llegan al puerto.  Nudo → pierden el trabajo.
# Desenlace → logran regresar juntos.
# Tema: la dignidad frente a la injusticia
# ```

# ### Ejercicios
# 1. ¿Qué hace un narrador omnisciente?
# 2. ¿Qué es el nudo?
# 3. ¿Qué es un personaje plano?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Conoce todo, incluso los pensamientos de los personajes
# 2. El conflicto central de la historia
# 3. Uno sin evolución ni complejidad
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se llama el salto al pasado en un relato?
# - A) Desenlace
# - B) Analepsis (flashback)
# - C) Epíteto
# - D) Prolepsis
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Prolepsis es el salto al futuro.
# 
# </details>

# ## LT1.4 · Verso, métrica, rima y estrofas
# 
# ### Explicado fácil
# La poesía tiene su propia música: contar las sílabas y escuchar los finales es como marcar el ritmo de una canción.
# 
# ### Desarrollo
# El **verso** es cada línea de un poema. La **métrica** cuenta las sílabas métricas, que difieren de las gramaticales por tres reglas: **sinalefa** (la vocal final de una palabra se une con la vocal inicial de la siguiente, también con *h* intermedia), **hiato** y **sinéresis/diéresis**. Además, si el verso termina en palabra aguda se suma una sílaba; si es esdrújula, se resta una.
# 
# **Rima:** *consonante* (coinciden vocales y consonantes desde la última vocal acentuada) o *asonante* (solo las vocales). Estrofas: pareado, terceto, cuarteto, serventesio, **soneto** (14 versos endecasílabos en cuartetos y tercetos).
# 
# #### 💬 Conversación de estudio: «Cómo se lee un poema»
# 
# **Profesora Gabriela:** Un soneto tiene catorce versos, normalmente endecasílabos. ¿Qué figura es «tus ojos son estrellas»?
# 
# **Alumno Mateo:** Una metáfora, porque identifica una cosa con otra.
# 
# **Gabriela:** ¿Y qué diferencia hay entre rima consonante y asonante?
# 
# **Mateo:** En la consonante coinciden vocales y consonantes desde la última vocal acentuada; en la asonante, solo las vocales.
# 
# **Gabriela:** ¿Y los tipos de narrador?
# 
# **Mateo:** En primera persona, protagonista o testigo; en tercera, omnisciente u observador.
# 
# ### Fórmulas y reglas
# 
# ```
# sinalefa
# acento final (+1 aguda, −1 esdrújula)
# consonante / asonante
# soneto 14 endecasílabos
# ```
# 

# ### Otro ejemplo
# 
# ```
# VERSO PROPIO PARA PRACTICAR:  «Vuela la tarde hacia el mar»
# Sílabas gramaticales: Vue-la la tar-de ha-cia el mar = 9
# Sinalefa 1: «tarde ha-» (de + ha) → −1  → 8
# Sinalefa 2: «-cia el» (a + e)     → −1  → 7
# Última palabra «mar» es aguda    → +1  → 8
# Resultado: 8 sílabas métricas → octosílabo (arte menor)
# 
# RIMA: «amor / dolor» → consonante.   «cielo / viento» → asonante (ie-o).
# ```

# ### Ejercicios
# 1. ¿Qué es la sinalefa?
# 2. ¿Cuántos versos tiene un soneto?
# 3. ¿Qué diferencia hay entre rima consonante y asonante?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La unión en una sílaba de la vocal final de una palabra con la inicial de la siguiente
# 2. 14
# 3. La consonante repite todos los sonidos finales; la asonante solo las vocales
# 
# </details>
# 
# ### Pregunta de práctica
# Un verso que termina en palabra aguda…
# - A) Resta una
# - B) No cambia
# - C) Anula la rima
# - D) Suma una sílaba métrica
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Ley del acento final.
# 
# </details>

# # Bloque LT2

# ## LT2.1 · Antigüedad clásica y Edad Media
# 
# ### Explicado fácil
# Las primeras historias se contaban de boca en boca alrededor del fuego; después se escribieron y se volvieron las raíces de todo lo que leemos hoy.
# 
# ### Desarrollo
# En la **Antigüedad clásica** destacan Homero (*Ilíada* y *Odisea*, epopeyas griegas), los trágicos Esquilo, Sófocles (*Edipo rey*) y Eurípides, el comediógrafo Aristófanes y, en Roma, Virgilio (*Eneida*).
# 
# En la **Edad Media** la literatura española comienza con la épica (*Cantar de mio Cid*), el **mester de juglaría** (popular y oral) y el **mester de clerecía** (cultos, por ejemplo Gonzalo de Berceo). En Italia, Dante escribió la *Divina Comedia*, síntesis del pensamiento medieval.
# 
# ### Fórmulas y reglas
# 
# ```
# Homero (epopeya)
# Cantar de mio Cid (épica)
# Dante: Divina Comedia
# mester de juglaría / clerecía
# ```
# 

# ### Otro ejemplo
# 
# ```
# LÍNEA DE TIEMPO
# s. VIII a. C.  Homero: Ilíada y Odisea
# s. V a. C.     Tragedia griega: Esquilo, Sófocles, Eurípides
# s. I a. C.     Virgilio: Eneida
# c. 1200        Cantar de mio Cid (España)
# s. XIV         Dante: Divina Comedia · Libro de buen amor
# Rasgo común medieval: mirada centrada en Dios (teocentrismo)
# ```

# ### Ejercicios
# 1. ¿Qué obras escribió Homero?
# 2. ¿Qué es el mester de juglaría?
# 3. ¿Cuál es la visión del mundo medieval?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La Ilíada y la Odisea
# 2. La poesía narrativa popular recitada por juglares
# 3. Teocéntrica
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Quién escribió la Divina Comedia?
# - A) Cervantes
# - B) Dante Alighieri
# - C) Virgilio
# - D) Homero
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es obra italiana del siglo XIV.
# 
# </details>

# ## LT2.2 · Renacimiento y Siglo de Oro español
# 
# ### Explicado fácil
# Es la época en que Europa vuelve a mirar al ser humano y España vive su gran momento de escritores: parecía que todo el mundo escribía obras maestras.
# 
# ### Desarrollo
# El **Renacimiento** (siglos XV–XVI) es antropocéntrico: el ser humano es el centro y se recuperan los clásicos grecolatinos. En España, el **Siglo de Oro** (XVI–XVII) reúne el Renacimiento y el Barroco.
# 
# - Renacimiento: Garcilaso de la Vega (poesía), Fray Luis de León, y la novela picaresca (*Lazarillo de Tormes*).
# - **Cervantes:** *Don Quijote de la Mancha*, considerada la primera novela moderna.
# - **Barroco:** Góngora (**culteranismo**: forma elaborada), Quevedo (**conceptismo**: juegos de ideas), Lope de Vega y Calderón de la Barca (teatro).
# 
# ### Fórmulas y reglas
# 
# ```
# Renacimiento: antropocentrismo
# Cervantes: Quijote
# Barroco: Góngora (culteranismo), Quevedo (conceptismo)
# Lope
# Calderón
# ```
# 

# ### Otro ejemplo
# 
# ```
# AUTOR              OBRA CLAVE                         ETAPA
# Garcilaso           sonetos y églogas                  Renacimiento
# Anónimo             Lazarillo de Tormes (1554)         Renacimiento
# Cervantes           Don Quijote (1605, 1615)           Renacimiento/Barroco
# Lope de Vega        Fuenteovejuna                      Barroco
# Calderón            La vida es sueño (1635)            Barroco
# Góngora / Quevedo   culteranismo / conceptismo         Barroco
# Sor Juana           poesía barroca americana           Barroco
# ```

# ### Ejercicios
# 1. ¿Qué es el culteranismo?
# 2. ¿Quién escribió La vida es sueño?
# 3. ¿Qué es la novela picaresca?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El estilo barroco de Góngora, de lenguaje complejo y adornado
# 2. Calderón de la Barca
# 3. Relato de un pícaro que sirve a varios amos, como el Lazarillo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es considerada la primera novela moderna?
# - A) La vida es sueño
# - B) Don Quijote de la Mancha
# - C) Fuenteovejuna
# - D) Lazarillo de Tormes
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cervantes la publicó en 1605 y 1615.
# 
# </details>

# ## LT2.3 · Romanticismo y Realismo
# 
# ### Explicado fácil
# Primero mandan los sentimientos y la libertad; después los escritores dicen «basta de fantasía: contemos la vida tal como es».
# 
# ### Desarrollo
# El **Romanticismo** (primera mitad del siglo XIX) exalta el sentimiento, la libertad individual, la naturaleza, el nacionalismo, el misterio y el amor imposible; rompe las reglas clásicas. Autores: Goethe (*Werther*), Victor Hugo, Espronceda, Bécquer y, en América, Jorge Isaacs (*María*).
# 
# El **Realismo** (segunda mitad) observa la sociedad con objetividad: Balzac, Dickens, Flaubert, Tolstói, Galdós y Clarín. El **Naturalismo** (Zola) añade el determinismo: herencia y ambiente condicionan al individuo.
# 
# ### Fórmulas y reglas
# 
# ```
# Romanticismo: sentimiento y libertad
# Realismo: sociedad observada
# Naturalismo: determinismo
# ```
# 

# ### Otro ejemplo
# 
# ```
# ROMANTICISMO                     REALISMO
# sentimiento, imaginación         observación, objetividad
# héroe idealizado                 personajes comunes
# amor imposible, misterio         crítica social
# naturaleza como espejo del alma  ciudad, clases sociales
# Isaacs: «María»                  Flaubert: «Madame Bovary»
# Bécquer: «Rimas»                 Galdós: «Fortunata y Jacinta»
# Mera: «Cumandá»                  Clarín: «La Regenta»
# ```

# ### Ejercicios
# 1. ¿Quién escribió Cumandá?
# 2. ¿Qué busca el Realismo?
# 3. ¿Quién escribió Rimas y Leyendas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Juan León Mera
# 2. Retratar la sociedad con objetividad y crítica
# 3. Gustavo Adolfo Bécquer
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué caracteriza al Romanticismo?
# - A) Descripción objetiva de la sociedad
# - B) Imitación de los clásicos
# - C) Experimentación vanguardista
# - D) Exaltación del sentimiento y la libertad
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El realismo, en cambio, busca la objetividad.
# 
# </details>

# ## LT2.4 · Modernismo y vanguardias
# 
# ### Explicado fácil
# Un grupo de poetas decide que la poesía en español debe sonar a música nueva; después otros rompen todas las reglas para ver qué pasa.
# 
# ### Desarrollo
# El **Modernismo** hispanoamericano (1888–1910 aprox.) busca belleza formal, musicalidad, exotismo y renovación del idioma. Lo inicia **Rubén Darío** (Nicaragua) con *Azul…* (1888) y lo consolida con *Prosas profanas* (1896). Otros modernistas: José Martí, José Asunción Silva, Leopoldo Lugones.
# 
# Las **vanguardias** (siglo XX) rompen con la tradición: creacionismo (Vicente Huidobro), ultraísmo, surrealismo. Destacan César Vallejo (*Trilce*) y Pablo Neruda (*Veinte poemas de amor y una canción desesperada*).
# 
# ### Fórmulas y reglas
# 
# ```
# Darío: Azul… / Prosas profanas
# Vallejo: Trilce
# Neruda: Veinte poemas
# Huidobro: creacionismo
# ```
# 

# ### Otro ejemplo
# 
# ```
# MODERNISMO (1888–1910)     VANGUARDIAS (1910–1940)
# belleza y musicalidad       ruptura de reglas
# Darío, Martí, Silva         Huidobro, Vallejo, Neruda
# Medardo Ángel Silva (Ec.)   Pablo Palacio (Ec., narrativa)
# Nobel: Mistral 1945, Neruda 1971, Paz 1990
# ```

# ### Ejercicios
# 1. ¿Qué es el creacionismo?
# 2. ¿Qué obra de Vallejo renovó la lengua poética?
# 3. ¿Qué Nobel de Literatura obtuvo Neruda y en qué año?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La corriente de Huidobro según la cual el poeta crea realidades nuevas
# 2. Trilce
# 3. El Nobel de 1971
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Quién inició el Modernismo con Azul…?
# - A) Jorge Icaza
# - B) Pablo Neruda
# - C) Rubén Darío
# - D) César Vallejo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El poeta nicaragüense la publicó en 1888.
# 
# </details>

# ## LT2.5 · El Boom latinoamericano y el realismo mágico
# 
# ### Explicado fácil
# En los años sesenta, la novela latinoamericana empezó a leerse en todo el mundo, como cuando una banda local llena estadios en otros continentes.
# 
# ### Desarrollo
# El **Boom** fue el auge internacional de la narrativa latinoamericana en los años 60 y 70. Autores y obras:
# 
# - **Julio Cortázar** (Argentina): *Rayuela* (1963), novela que puede leerse en distinto orden.
# - **Gabriel García Márquez** (Colombia): *Cien años de soledad* (1967).
# - **Mario Vargas Llosa** (Perú): *La ciudad y los perros*.
# - **Carlos Fuentes** (México).
# - Antecedentes: **Juan Rulfo**, *Pedro Páramo*.
# 
# El **realismo mágico** presenta lo extraordinario como parte natural de la realidad cotidiana.
# 
# #### 💬 Conversación de estudio: «Épocas literarias»
# 
# **Profesor Ricardo:** ¿Quién escribió El Quijote y en qué época?
# 
# **Alumna Sofía:** Cervantes, en el Siglo de Oro, durante el Renacimiento y el Barroco español.
# 
# **Ricardo:** ¿Qué pasa en el Romanticismo y en el Realismo?
# 
# **Sofía:** El Romanticismo exalta el sentimiento; el Realismo retrata la sociedad con detalle.
# 
# **Ricardo:** ¿Y el Boom?
# 
# **Sofía:** Narrativa latinoamericana del siglo XX, con García Márquez, Cortázar y Vargas Llosa, y el realismo mágico.
# 
# ### Fórmulas y reglas
# 
# ```
# Rayuela
# Cien años de soledad
# La ciudad y los perros
# Pedro Páramo
# realismo mágico
# ```
# 

# ### Otro ejemplo
# 
# ```
# AUTOR              OBRA                        PAÍS        DATO
# García Márquez     Cien años de soledad (1967) Colombia    Nobel 1982
# Vargas Llosa       La ciudad y los perros      Perú        Nobel 2010
# Cortázar           Rayuela (1963)              Argentina   novela «rompecabezas»
# Fuentes            La muerte de Artemio Cruz   México
# Borges             Ficciones (1944)            Argentina   precursor
# Rulfo              Pedro Páramo (1955)         México      precursor
# ```

# ### Ejercicios
# 1. ¿Quién escribió Cien años de soledad?
# 2. ¿Qué particularidad tiene Rayuela?
# 3. ¿Quién es el autor de Pedro Páramo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Gabriel García Márquez
# 2. Puede leerse en distinto orden
# 3. Juan Rulfo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el realismo mágico?
# - A) Solo cuentos de hadas
# - B) Descripción científica de la realidad
# - C) Poesía rimada
# - D) Lo extraordinario se presenta como parte de la vida normal
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Se narra lo irreal sin sorpresa, como algo cotidiano.
# 
# </details>

# # Bloque LT3

# ## LT3.1 · Literatura ecuatoriana: de la Colonia al siglo XIX
# 
# ### Explicado fácil
# Antes de ser república, la gente ya escribía para soñar con libertad; después la pluma sirvió para fundar la patria.
# 
# ### Desarrollo
# **Época colonial:** Eugenio Espejo (Quito, 1747–1795), médico, periodista y precursor de la independencia, autor de *El Nuevo Luciano de Quito* y fundador de *Primicias de la Cultura de Quito* (1792).
# 
# **Independencia y república:** José Joaquín de Olmedo (Guayaquil), autor de *La victoria de Junín*. **Siglo XIX:** Juan Montalvo (Ambato), ensayista de gran estilo y crítico de las tiranías; Juan León Mera, autor de *Cumandá* (novela indigenista romántica) y de la letra del Himno Nacional; Julio Zaldumbide y Numa Pompilio Llona, poetas. Luis A. Martínez escribió *A la costa*, novela realista.
# 
# ### Fórmulas y reglas
# 
# ```
# Espejo
# Olmedo (Junín)
# Montalvo (ensayo)
# Mera (Cumandá, Himno)
# Martínez (A la costa)
# ```
# 

# ### Otro ejemplo
# 
# ```
# AUTOR              OBRA                                  GÉNERO
# Eugenio Espejo     El Nuevo Luciano de Quito             ensayo/sátira
# Olmedo             La victoria de Junín                  poesía épica
# Montalvo           Siete tratados, Las Catilinarias      ensayo
# Mera               Cumandá; letra del Himno Nacional     novela / poesía
# Luis A. Martínez   A la costa (1904)                     novela realista
# Medardo Á. Silva   poesía modernista                     lírica
# ```

# ### Ejercicios
# 1. ¿Quién fue Eugenio Espejo?
# 2. ¿Por qué se llama a Montalvo el «Cervantes americano»?
# 3. ¿Qué novela escribió Mera?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Médico, periodista y precursor de la independencia
# 2. Por su obra Capítulos que se le olvidaron a Cervantes y su estilo
# 3. Cumandá
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Quién escribió la letra del Himno Nacional del Ecuador?
# - A) Eugenio Espejo
# - B) Juan Montalvo
# - C) Juan León Mera
# - D) José Joaquín de Olmedo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La música es de Antonio Neumane.
# 
# </details>

# ## LT3.2 · El realismo social y el Grupo de Guayaquil
# 
# ### Explicado fácil
# En los años treinta unos jóvenes escritores salieron a mirar la injusticia de frente y la pusieron en sus libros sin adornos.
# 
# ### Desarrollo
# En 1930 se publicó *Los que se van*, libro de cuentos de **Demetrio Aguilera Malta, Joaquín Gallegos Lara y Enrique Gil Gilbert**, que dio origen al **Grupo de Guayaquil**: escritores que retratan al montuvio y al cholo de la costa, la explotación y la injusticia social. Se suman José de la Cuadra (*Los Sangurimas*) y Alfredo Pareja Diezcanseco. En la Sierra, **Jorge Icaza** escribió *Huasipungo* (1934), novela de denuncia sobre la explotación del indígena.
# 
# ### Fórmulas y reglas
# 
# ```
# Grupo de Guayaquil: Aguilera Malta
# Gallegos Lara
# Gil Gilbert
# De la Cuadra
# Pareja
# Icaza: Huasipungo
# ```
# 

# ### Otro ejemplo
# 
# ```
# OBRA                          AUTOR                       TEMA
# Los que se van (1930)         Aguilera, Gallegos, Gil     montuvios y cholos
# Don Goyo (1933)               Aguilera Malta              vida del manglar
# El muelle (1933)              Pareja Diezcanseco          obreros del puerto
# Huasipungo (1934)             Jorge Icaza                 explotación indígena
# Los Sangurimas (1934)         José de la Cuadra           familia montuvia
# Juyungo (1943)                Adalberto Ortiz             pueblo afroecuatoriano
# Las cruces sobre el agua      Gallegos Lara               masacre 15-nov-1922
# ```

# ### Ejercicios
# 1. ¿De qué trata Huasipungo?
# 2. ¿Qué hecho narra Las cruces sobre el agua?
# 3. ¿Qué rasgos tiene el realismo social?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. De la explotación de los indígenas por el latifundio
# 2. La masacre obrera del 15 de noviembre de 1922 en Guayaquil
# 3. Denuncia, lenguaje popular y personajes colectivos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué libro dio origen al Grupo de Guayaquil?
# - A) Cumandá
# - B) Los que se van
# - C) A la costa
# - D) Huasipungo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se publicó en 1930.
# 
# </details>

# ## LT3.3 · Poesía ecuatoriana y literatura contemporánea
# 
# ### Explicado fácil
# Después de la denuncia llegan las voces de adentro: poetas que miran el paisaje, el exilio y el misterio, y narradoras que cuentan nuevos mundos.
# 
# ### Desarrollo
# **Jorge Carrera Andrade** (Quito, 1902–1978) es el gran poeta ecuatoriano del siglo XX: poesía clara de objetos cotidianos y paisaje (*Boletines de sol y sombra*, *Microgramas*), con metáforas sorprendentes y el haikú como inspiración. Otros nombres: Gonzalo Escudero, Hugo Mayo, **Alfredo Gangotena**, **César Dávila Andrade**, Jorge Enrique Adoum, el narrador Pablo Palacio (*Un hombre muerto a puntapiés*), y en la narrativa contemporánea Alicia Yánez Cossío.
# 
# ### Fórmulas y reglas
# 
# ```
# Carrera Andrade (poesía del paisaje)
# Dávila Andrade
# Gangotena
# Palacio
# Yánez Cossío
# Adoum
# ```
# 

# ### Otro ejemplo
# 
# ```
# AUTOR/A               OBRA DESTACADA                  ESTILO
# Carrera Andrade       Microgramas                     poesía clara, haikú
# Gangotena             poesía en francés y español     simbolismo
# Dávila Andrade        Catedral salvaje                visión metafísica
# Pablo Palacio         Un hombre muerto a puntapiés    vanguardia narrativa
# Yánez Cossío          Bruna, soroche y los tíos       humor, realismo mágico
# Adoum                 Entre Marx y una mujer desnuda  poesía/novela
# Veintimilla           poesía romántica                pionera femenina
# ```

# ### Ejercicios
# 1. ¿Quién es el poeta ecuatoriano de Microgramas?
# 2. ¿Qué aportó Pablo Palacio?
# 3. ¿Qué es el Premio Eugenio Espejo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Jorge Carrera Andrade
# 2. La narrativa de vanguardia
# 3. El reconocimiento nacional a la trayectoria cultural
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué obra escribió Alicia Yánez Cossío?
# - A) Bruna, soroche y los tíos
# - B) Huasipungo
# - C) Cumandá
# - D) Catedral salvaje
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es una novela de 1971 con humor y elementos fantásticos.
# 
# </details>

# ## LT3.4 · Cómo analizar una obra literaria y escribir un comentario
# 
# ### Explicado fácil
# Analizar un libro es como desarmar un reloj: miras cada pieza para entender por qué funciona y qué hora marca.
# 
# ### Desarrollo
# Pasos para analizar una obra:
# 
# 1. **Datos:** autor, época, género, corriente.
# 2. **Tema** (idea central), **argumento** (qué pasa) y estructura.
# 3. **Elementos:** en narrativa, narrador, personajes, tiempo y espacio; en poesía, yo poético, métrica, rima y figuras.
# 4. **Estilo** y lenguaje.
# 5. **Contexto** histórico y social.
# 6. **Interpretación** personal, sustentada con ejemplos del texto.
# 
# El comentario se escribe en **introducción** (obra y tesis), **desarrollo** (análisis con evidencias) y **conclusión**. Cita con comillas y explica cada cita.
# 
# ### Fórmulas y reglas
# 
# ```
# datos → tema → elementos → estilo → contexto → interpretación
# introducción / desarrollo / conclusión
# ```
# 

# ### Otro ejemplo
# 
# ```
# FICHA DE ANÁLISIS (plantilla)
# Obra: ____  Autor: ____  Año: ____  Género/corriente: ____
# Tema: ____         Argumento (3 líneas): ____
# Narrador: ____     Personajes: ____   Tiempo/espacio: ____
# Recursos importantes (con cita): ____
# Contexto: ____
# Mi interpretación (por qué me importa): ____
# 
# COMENTARIO – ESQUEMA
# 1. Introducción: obra + autor + tesis («La novela denuncia…»)
# 2. Desarrollo: argumento 1 + cita; argumento 2 + cita
# 3. Conclusión: síntesis + valoración personal
# ```

# ### Ejercicios
# 1. ¿Qué es el tema de una obra?
# 2. ¿Cómo se apoya una interpretación?
# 3. ¿Qué partes tiene el comentario?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La idea central que desarrolla
# 2. Con citas breves del texto
# 3. Introducción, desarrollo y conclusión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se hace en el análisis del contexto?
# - A) Contar las sílabas
# - B) Copiar el texto
# - C) Resumir sin interpretar
# - D) Relacionar la obra con su época y sociedad
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El contexto explica por qué se escribió así.
# 
# </details>

# ## LT3.5 · Plan de lectura, reseña y hábito lector
# 
# ### Explicado fácil
# Leer es como entrenar: no empiezas corriendo una maratón, empiezas con diez minutos al día y subes poco a poco.
# 
# ### Desarrollo
# Para formar el **hábito lector**: elige libros que te interesen, fija un horario (por ejemplo, 10–20 minutos antes de dormir), deja el celular lejos, lleva siempre un libro y anota lo leído. Tipos de lectura: **exploratoria** (vistazo general), **comprensiva** (entender) y **crítica** (evaluar). La **reseña** incluye datos de la obra, un resumen breve sin revelar el final, y tu opinión argumentada.
# 
# #### 💬 Conversación de estudio: «Literatura ecuatoriana»
# 
# **Profesora Elena:** El Grupo de Guayaquil escribió realismo social. ¿Qué denuncia Huasipungo, de Jorge Icaza?
# 
# **Alumno Fernando:** La explotación de los indígenas.
# 
# **Elena:** Y para analizar una obra, ¿qué pasos sigues?
# 
# **Fernando:** Contexto, tema, personajes, estilo y mi interpretación apoyada en el texto. Y un plan de lectura constante para formar el hábito.
# 
# ### Fórmulas y reglas
# 
# ```
# 10–20 min diarios
# lectura exploratoria / comprensiva / crítica
# reseña: datos + resumen + opinión
# ```
# 

# ### Otro ejemplo
# 
# ```
# PLAN DE 8 SEMANAS
# S1  Cuentos de Borges y Cortázar (3 cuentos)
# S2  Cuentos de José de la Cuadra (Los Sangurimas, fragmentos)
# S3-4  El coronel no tiene quien le escriba (García Márquez)
# S5  Pedro Páramo (primeros 20 capítulos breves)
# S6  Poemas de Neruda, Mistral y Carrera Andrade
# S7  Don Goyo (Aguilera Malta)
# S8  Reseña de un libro a elección (300 palabras)
# 
# RESEÑA – esquema
# Título/autor/año · Resumen (sin revelar el final) · Lo mejor · Lo mejorable · Recomendación
# ```

# ### Ejercicios
# 1. ¿Cuánto tiempo diario ayuda a crear el hábito?
# 2. ¿Qué es la lectura exploratoria?
# 3. ¿Qué mejora la lectura además de la comprensión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 10 a 20 minutos constantes
# 2. Mirar portada, índice y prólogo antes de leer
# 3. Ortografía, vocabulario y redacción
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es una reseña?
# - A) Una lista de palabras
# - B) El resumen completo con el final
# - C) Un texto breve que presenta y valora un libro
# - D) Una biografía del autor
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Combina información y opinión argumentada.
# 
# </details>
