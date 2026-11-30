#!/usr/bin/env python
# coding: utf-8

# # Gramática Inglesa por Niveles A0–C2
# 
# Todos los conceptos gramaticales del inglés, explicados en español por niveles: de to be y los artículos (A0) a la inversión, la elipsis y el registro académico (C2), con ejemplos en diálogos y práctica.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **GR1**: 1. A0 · Alfabeto, sonidos y números; 2. A0 · Pronombres personales y el verbo to be; 3. A0 · Artículos y plurales
# - **GR2**: 1. A1 · Presente simple; 2. A1 · Preguntas: yes/no y palabras WH; 3. A1 · There is / There are, this/that y posesivos; 4. A1 · Can, imperativos y preposiciones básicas
# - **GR3**: 1. A2 · Pasado simple; 2. A2 · Presente continuo y presente simple; 3. A2 · Futuro: will y be going to; 4. A2 · Comparativos, superlativos y cantidades; 5. A2 · Verbos modales y 'have to'
# - **GR4**: 1. B1 · Present perfect; 2. B1 · Pasado continuo y 'used to'; 3. B1 · Condicionales cero, primero y segundo; 4. B1 · Voz pasiva; 5. B1 · Gerundios e infinitivos; 6. B1 · Oraciones de relativo y estilo indirecto básico
# - **GR5**: 1. B2 · Past perfect y perfectos continuos; 2. B2 · Tercer condicional, mixtos y wish; 3. B2 · Pasiva avanzada y causativa; 4. B2 · Estilo indirecto completo y modales de deducción
# - **GR6**: 1. C1 · Inversión y énfasis; 2. C1 · Oraciones hendidas (cleft) y focalización; 3. C1 · Cláusulas de participio y reducción; 4. C1 · Conectores y cohesión del discurso; 5. C1 · Registro formal y académico
# - **GR7**: 1. C2 · Elipsis, sustitución y referencia; 2. C2 · Matices de modales, futuro y subjuntivo; 3. C2 · Phrasal verbs, idioms y colocaciones; 4. C2 · Puntuación, párrafos y estilo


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


# # Bloque GR1

# ## GR1.1 · A0 · Alfabeto, sonidos y números
# 
# ### Explicado fácil
# El inglés no se escribe como se pronuncia. Aprende el alfabeto por sonido y los números del 0 al 100, y vas a poder deletrear tu nombre y dar tu teléfono.
# 
# ### Explicación completa
# El alfabeto tiene 26 letras: 5 vocales (A E I O U) y 21 consonantes. Cada vocal tiene sonido corto y largo (cat /kæt/, cake /keɪk/). Combinaciones frecuentes: th (/θ/ think, /ð/ this), sh (/ʃ/ she), ch (/tʃ/ chair), ph (/f/ phone), ng (/ŋ/ sing). La letra h casi siempre se pronuncia; en hour y honest es muda. Números: 0 zero, 1 one, 2 two, 3 three, 4 four, 5 five, 6 six, 7 seven, 8 eight, 9 nine, 10 ten, 11 eleven, 12 twelve, 13 thirteen… 19 nineteen, 20 twenty, 30 thirty, 40 forty, 50 fifty, 100 one hundred. Diferencia: thirteen (acento en la segunda sílaba) y thirty (acento en la primera). Para deletrear: «How do you spell it?» — «J-O-H-N». Teléfono: se dicen dígito por dígito, 0 = «oh» o «zero».
# 
# ### Fórmulas y reglas
# 
# ```
# 26 letras
# 5 vocales
# th, sh, ch, ph, ng
# thirteen ≠ thirty
# ```
# 

# ### Ejemplo
# 
# ```
# Spelling:
# A: How do you spell your name?
# B: M-A-R-I-A.
# A: And your phone number?
# B: Oh-nine-eight, seven-six-five, four-three-two.
# ```

# ### Ejercicios
# 1. ¿Cuántas letras tiene el alfabeto inglés?
# 2. ¿Cómo se dice 13 en inglés?
# 3. ¿Cómo se pregunta cómo se escribe algo?
# 4. ¿Qué sonido tiene 'sh' en she?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 26
# 2. Thirteen
# 3. How do you spell it?
# 4. /ʃ/
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuántas vocales tiene el alfabeto inglés?
# - A) Veintiuna
# - B) Seis
# - C) Cinco
# - D) Siete
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. A, E, I, O, U. Las otras 21 son consonantes.
# 
# </details>

# ## GR1.2 · A0 · Pronombres personales y el verbo to be
# 
# ### Explicado fácil
# To be es 'ser' o 'estar'. Es el verbo más importante del inglés: con él te presentas, dices de dónde eres y cómo te sientes.
# 
# ### Explicación completa
# Pronombres sujeto: I, you, he, she, it, we, you, they. En inglés el sujeto es obligatorio: no se dice 'Is tall' sino 'He is tall'. Presente de to be: I am (I'm), you are (you're), he is (he's), she is (she's), it is (it's), we are (we're), you are, they are (they're). Negativo: I am not (I'm not), he is not (isn't), we are not (aren't). Pregunta: se invierte el orden: Are you a student? Is she at home? Am I late? Respuestas cortas: Yes, I am. / No, she isn't. Usos: identidad (I'm Ana), profesión (He's a nurse), nacionalidad (We're Ecuadorian), edad (I'm 20: en inglés se 'es', no se 'tiene'), estados (She's tired), lugar (They're at school). It se usa para cosas y animales: It is a dog. Para el clima y la hora: It's sunny. It's 5 o'clock.
# 
# ### Fórmulas y reglas
# 
# ```
# I am
# you are
# he/she/it is
# we/you/they are
# pregunta: To be + sujeto
# ```
# 

# ### Ejemplo
# 
# ```
# Hello! I'm Carla. I'm from Quito. I'm 20 years old.
# — Are you a student?
# — Yes, I am. And you?
# — I'm a nurse. My brother isn't a nurse; he's an engineer.
# ```

# ### Ejercicios
# 1. ¿Cómo se dice 'Tengo 20 años'?
# 2. ¿Cómo se forma la pregunta con to be?
# 3. ¿Qué forma de to be va con they?
# 4. ¿Es obligatorio el pronombre sujeto en inglés?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. I am 20 years old
# 2. Invirtiendo: Are you...?
# 3. Are
# 4. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) She is tired
# - B) She are tired
# - C) She am tired
# - D) She be tired
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Con she se usa is.
# 
# </details>

# ## GR1.3 · A0 · Artículos y plurales
# 
# ### Explicado fácil
# A, an y the son las palabritas que van antes de un sustantivo. Los plurales casi siempre terminan en -s.
# 
# ### Explicación completa
# A se usa antes de sonido consonante (a book, a university: /juː/); an antes de sonido vocal (an apple, an hour: la h es muda). Se usan para algo singular y no específico. The se usa cuando ya sabes cuál es (the book on the table) o es único (the sun). No se usa artículo con plurales o incontables en general (I like music. Dogs are loyal) ni con la mayoría de nombres propios. Plurales regulares: + s (cars); + es si termina en s, x, ch, sh, z (boxes, watches); consonante + y → ies (city → cities); f/fe → ves (knife → knives); vocal + y → ys (day → days). Irregulares: man → men, woman → women, child → children, person → people, foot → feet, tooth → teeth, mouse → mice. Sin cambio: sheep, fish. This/that (singular) y these/those (plural): this is near, that is far.
# 
# ### Fórmulas y reglas
# 
# ```
# a + consonante
# an + vocal
# the = específico
# plurales: -s, -es, -ies, irregulares
# ```
# 

# ### Ejemplo
# 
# ```
# Singular → Plural
# a book → books
# a box → boxes
# a city → cities
# a child → children
# an hour → hours
# this pen → these pens
# ```

# ### Ejercicios
# 1. ¿Cuál va con 'university'?
# 2. ¿Cuál es el plural de child?
# 3. ¿Cuándo se usa the?
# 4. ¿Cómo se forma el plural de box?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. A
# 2. Children
# 3. Cuando es específico o único
# 4. Boxes
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es el plural de 'city'?
# - A) Cities
# - B) Citys
# - C) Cityes
# - D) Cityies
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Consonante + y cambia a -ies.
# 
# </details>

# # Bloque GR2

# ## GR2.1 · A1 · Presente simple
# 
# ### Explicado fácil
# Se usa para hábitos, rutinas y hechos: lo que haces siempre o lo que es verdad. La clave es la -s de he, she, it.
# 
# ### Explicación completa
# Afirmativo: sujeto + verbo base; con he/she/it se añade -s o -es (works, watches, goes, studies). Reglas: verbos terminados en o, s, x, ch, sh → -es; consonante + y → -ies; has es la forma irregular de have. Negativo: do not (don't) / does not (doesn't) + verbo base (She doesn't work). Pregunta: Do/Does + sujeto + verbo base (Does he work here?). Cuando usas does, el verbo NO lleva -s. Adverbios de frecuencia (always, usually, often, sometimes, rarely, never) van antes del verbo principal y después de to be: I always study; She is never late. Expresiones: every day, on Mondays, once a week. Usos: rutinas, hechos científicos (Water boils at 100 °C), horarios (The train leaves at 7), gustos (I like coffee).
# 
# ### Fórmulas y reglas
# 
# ```
# He/She/It + -s
# don't/doesn't + verbo base
# Do/Does + sujeto + verbo base
# ```
# 

# ### Ejemplo
# 
# ```
# A: Do you work on Saturdays?
# B: No, I don't. I work from Monday to Friday.
# A: And your sister?
# B: She works in a bank. She starts at 8 and finishes at 5.
# ```

# ### Ejercicios
# 1. ¿Qué se añade al verbo con he/she/it?
# 2. ¿Cómo se forma la pregunta?
# 3. ¿Dónde van los adverbios de frecuencia?
# 4. ¿Cuál es la forma de have con she?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. -s o -es
# 2. Do/Does + sujeto + verbo base
# 3. Antes del verbo principal
# 4. Has
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) He doesn't work here
# - B) He doesn't works here
# - C) He don't work here
# - D) He not works here
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Con doesn't el verbo va en forma base.
# 
# </details>

# ## GR2.2 · A1 · Preguntas: yes/no y palabras WH
# 
# ### Explicado fácil
# Para preguntar en inglés casi siempre hace falta un auxiliar (do, does, is, are, can). Las palabras WH piden información concreta.
# 
# ### Explicación completa
# Preguntas de sí/no: auxiliar + sujeto + verbo (Do you like pizza? Is it cold? Can she swim?). Palabras WH: what (qué), where (dónde), when (cuándo), who (quién), whose (de quién), which (cuál), why (por qué), how (cómo). Combinaciones: how much (incontable/precio), how many (contable), how old, how often, how long, what time. Orden: palabra WH + auxiliar + sujeto + verbo: Where do you live? What does she do? Cuando la palabra WH es el sujeto, no hay auxiliar: Who lives here? What happened? Respuesta con because: Why are you late? Because the bus was late. Entonación: sube en preguntas de sí/no y baja en las de WH.
# 
# ### Fórmulas y reglas
# 
# ```
# WH + auxiliar + sujeto + verbo
# Who/What como sujeto: sin auxiliar
# ```
# 

# ### Ejemplo
# 
# ```
# Where do you work?
# How long does it take?
# What time does the class start?
# Who lives next door?
# How many students are there?
# ```

# ### Ejercicios
# 1. ¿Qué palabra pregunta por el precio o cantidad incontable?
# 2. ¿Qué palabra pregunta 'por qué'?
# 3. ¿Cuál es el orden de una pregunta WH?
# 4. ¿Cuándo no se usa auxiliar en una pregunta WH?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. How much
# 2. Why
# 3. WH + auxiliar + sujeto + verbo
# 4. Cuando WH es el sujeto
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) Where does she live?
# - B) Where she lives?
# - C) Where does she lives?
# - D) Where is she live?
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. WH + does + sujeto + verbo base.
# 
# </details>

# ## GR2.3 · A1 · There is / There are, this/that y posesivos
# 
# ### Explicado fácil
# There is/are sirve para decir qué hay en un lugar. Los posesivos indican de quién es algo.
# 
# ### Explicación completa
# There is + singular o incontable (There is a park; There is some water). There are + plural (There are two chairs). Negativo: There isn't / There aren't. Pregunta: Is there a bank near here? Are there any seats? Con any en negativo y pregunta, some en afirmativo. Adjetivos posesivos (van antes del sustantivo): my, your, his, her, its, our, your, their. Pronombres posesivos (sustituyen al sustantivo): mine, yours, his, hers, ours, theirs. Genitivo sajón: Maria's car; the students' books (plural terminado en s). Whose book is this? It's mine. Diferencia: its (posesivo) vs it's (it is). This/that/these/those como demostrativos.
# 
# ### Fórmulas y reglas
# 
# ```
# There is + singular
# There are + plural
# my/your/his/her...
# 's
# ```
# 

# ### Ejemplo
# 
# ```
# Is there a supermarket near here?
# Yes, there is. It's next to the bank.
# Are there any restaurants?
# Yes, there are two. Theirs is cheaper than ours.
# ```

# ### Ejercicios
# 1. ¿Qué va después de there is?
# 2. ¿Cuál es el posesivo de she?
# 3. ¿Cómo se diferencia its de it's?
# 4. ¿Cómo se dice 'el carro de María'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un sustantivo singular o incontable
# 2. Her
# 3. its es posesivo; it's es it is
# 4. Maria's car
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) There are three books on the table
# - B) There is three books on the table
# - C) There be three books
# - D) It has three books on the table
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Plural → there are.
# 
# </details>

# ## GR2.4 · A1 · Can, imperativos y preposiciones básicas
# 
# ### Explicado fácil
# Can expresa habilidad y permiso. El imperativo da órdenes e instrucciones. In, on y at sitúan en tiempo y lugar.
# 
# ### Explicación completa
# Can: habilidad (I can swim), posibilidad y permiso (Can I open the window?). Negativo: cannot / can't. Pregunta: Can you help me? Después de can va el verbo base, sin to ni -s (She can sing). Imperativo: verbo base (Open the door), negativo con Don't (Don't run), cortés con please. Preposiciones de lugar: in (dentro de: in the room, in Quito), on (sobre/en superficie: on the table), at (punto: at home, at school, at the bus stop), under, next to, between, behind, in front of. Preposiciones de tiempo: in + meses/años/estaciones/partes del día (in May, in 2025, in the morning), on + días y fechas (on Monday, on June 5), at + hora (at 7:30, at night).
# 
# ### Fórmulas y reglas
# 
# ```
# can + verbo base
# Imperativo = verbo base
# in/on/at
# ```
# 

# ### Ejemplo
# 
# ```
# Turn left. Walk two blocks. The bank is on your right, next to the pharmacy.
# Can you help me, please?
# Sorry, I can't. I'm at work until 6.
# ```

# ### Ejercicios
# 1. ¿Qué preposición va con las horas?
# 2. ¿Qué preposición va con los días de la semana?
# 3. ¿Cómo se niega un imperativo?
# 4. ¿Qué forma lleva el verbo después de can?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. At
# 2. On
# 3. Con Don't
# 4. La forma base
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) I can swim
# - B) I can to swim
# - C) I can swims
# - D) I cans swim
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Can va seguido del verbo base.
# 
# </details>

# # Bloque GR3

# ## GR3.1 · A2 · Pasado simple
# 
# ### Explicado fácil
# Habla de acciones terminadas en un momento del pasado: yesterday, last week, in 2020, two days ago.
# 
# ### Explicación completa
# Regulares: verbo + -ed (worked, played); terminados en e: + d (liked); consonante + y: -ied (studied); consonante-vocal-consonante corta: duplica (stopped). Pronunciación de -ed: /t/ (worked), /d/ (played), /ɪd/ (wanted, needed). Irregulares (hay que memorizarlos): go → went, have → had, see → saw, buy → bought, eat → ate, take → took, make → made, come → came, give → gave, write → wrote. To be en pasado: was (I, he, she, it) y were (you, we, they). Negativo: didn't + verbo base (I didn't go). Pregunta: Did + sujeto + verbo base (Did you see it?). Con did, el verbo vuelve a la forma base. Marcadores: yesterday, last night, ago, in 1999, when I was a child.
# 
# ### Fórmulas y reglas
# 
# ```
# Afirmativo: V2
# Negativo: didn't + V1
# Pregunta: Did + sujeto + V1
# ```
# 

# ### Ejemplo
# 
# ```
# A: Did you go to the party last night?
# B: Yes, I did. I went with my cousin. We danced a lot.
# A: Did you take photos?
# B: No, I didn't. I forgot my phone.
# ```

# ### Ejercicios
# 1. ¿Cuál es el pasado de go?
# 2. ¿Cómo se forma la pregunta en pasado?
# 3. ¿Qué formas tiene to be en pasado?
# 4. ¿Cómo suena -ed en wanted?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Went
# 2. Did + sujeto + verbo base
# 3. Was y were
# 4. /ɪd/
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) She didn't go to school
# - B) She didn't went to school
# - C) She not go to school
# - D) She doesn't went to school
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Después de didn't el verbo va en forma base.
# 
# </details>

# ## GR3.2 · A2 · Presente continuo y presente simple
# 
# ### Explicado fácil
# El continuo habla de lo que está pasando ahora o de planes cercanos. El simple, de lo habitual.
# 
# ### Explicación completa
# Presente continuo: am/is/are + verbo-ing (I'm studying). Reglas del -ing: quita la e final (make → making); duplica consonante en verbos cortos (run → running); ie → ying (lie → lying). Usos: acción en progreso (She is cooking now), situación temporal (I'm living with my aunt this month), planes ya decididos (We're travelling tomorrow), irritación con always (He's always losing his keys). Marcadores: now, at the moment, today, this week, currently. Verbos estáticos que normalmente NO van en continuo: know, like, love, want, need, believe, understand, belong, have (posesión). Se dice I want a coffee, no I'm wanting a coffee. Contraste: I work in a bank (habitual) vs I'm working from home today (temporal).
# 
# ### Fórmulas y reglas
# 
# ```
# am/is/are + V-ing
# estáticos: know, like, want, need
# ```
# 

# ### Ejemplo
# 
# ```
# What are you doing?
# I'm making lunch. My mother is working today, so I'm cooking.
# Do you often cook?
# No, I usually eat out.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma el presente continuo?
# 2. ¿Cuál es el -ing de run?
# 3. ¿Se dice 'I am wanting'?
# 4. ¿Para qué sirve el continuo, además de lo que ocurre ahora?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. am/is/are + verbo-ing
# 2. Running
# 3. No: want es un verbo estático
# 4. Para planes cercanos y situaciones temporales
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) I'm waiting for the bus
# - B) I wait for the bus now
# - C) I am wait for the bus
# - D) I waiting for the bus
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Ahora = am + verbo-ing.
# 
# </details>

# ## GR3.3 · A2 · Futuro: will y be going to
# 
# ### Explicado fácil
# Hay dos formas básicas de hablar del futuro. Going to es para planes y evidencias; will es para decisiones del momento y predicciones.
# 
# ### Explicación completa
# Be going to + verbo base: planes e intenciones (I'm going to study medicine) y predicciones con evidencia (Look at those clouds: it's going to rain). Will + verbo base: decisiones en el momento (The phone is ringing: I'll answer it), promesas (I'll call you), ofertas (I'll help you), predicciones sin evidencia o opiniones (I think it will be sunny). Negativo: won't (will not). Pregunta: Will you come? Present continuous también sirve para citas ya acordadas (I'm meeting Ana at 5). Presente simple para horarios (The film starts at 8). Marcadores: tomorrow, next week, soon, in two days, tonight.
# 
# ### Fórmulas y reglas
# 
# ```
# going to: plan/evidencia
# will: decisión espontánea, promesa, opinión
# ```
# 

# ### Ejemplo
# 
# ```
# A: We have no milk.
# B: I'll buy some on my way home.
# A: Are you going to make pancakes tomorrow?
# B: Yes, I'm going to try a new recipe.
# ```

# ### Ejercicios
# 1. ¿Qué forma se usa para un plan ya decidido?
# 2. ¿Cuál es la forma negativa de will?
# 3. ¿Qué se usa para una promesa?
# 4. ¿Qué tiempo se usa para un horario de tren?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Be going to
# 2. Won't
# 3. Will
# 4. Presente simple
# 
# </details>
# 
# ### Pregunta de práctica
# 'The phone is ringing!' 'I ___ answer it.'
# - A) am going to
# - B) am answering
# - C) answer
# - D) will
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Es una decisión en el momento: will.
# 
# </details>

# ## GR3.4 · A2 · Comparativos, superlativos y cantidades
# 
# ### Explicado fácil
# Comparas cosas con -er than o more … than. Para lo mejor de todo usas -est o the most. Las cantidades se dicen con much, many, some, any, a lot of.
# 
# ### Explicación completa
# Adjetivos cortos (1 sílaba): -er / -est (tall → taller → the tallest). Terminados en consonante-vocal-consonante: duplica (big → bigger → the biggest). Terminados en y: -ier / -iest (happy → happier → the happiest). Largos (2 o más sílabas): more … / the most … (expensive → more expensive → the most expensive). Irregulares: good → better → the best; bad → worse → the worst; far → farther/further → the farthest/furthest. Igualdad: as … as (as tall as); not as … as. Contables (apples): many, a few, how many. Incontables (water): much, a little, how much. Ambos: a lot of, some (afirmativo), any (negativo y preguntas), no. Too (demasiado) y enough (suficiente): too hot; not big enough.
# 
# ### Fórmulas y reglas
# 
# ```
# -er than / more … than
# the -est / the most
# much (incontable)
# many (contable)
# ```
# 

# ### Ejemplo
# 
# ```
# Quito is higher than Guayaquil.
# Guayaquil is hotter and bigger.
# This is the best coffee in town.
# There isn't much sugar, but there are a lot of apples.
# ```

# ### Ejercicios
# 1. ¿Cuál es el comparativo de good?
# 2. ¿Cuál es el superlativo de bad?
# 3. ¿Se usa much o many con agua?
# 4. ¿Cómo se forma el comparativo de adjetivos largos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Better
# 2. The worst
# 3. Much
# 4. more + adjetivo + than
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) This book is more interesting than that one
# - B) This book is interestinger than that one
# - C) This book is most interesting than that one
# - D) This book is more interesting that that one
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Adjetivo largo: more + adjetivo + than.
# 
# </details>

# ## GR3.5 · A2 · Verbos modales y 'have to'
# 
# ### Explicado fácil
# Los modales expresan obligación, consejo y posibilidad. Siempre van seguidos del verbo base.
# 
# ### Explicación completa
# Must: obligación fuerte o deducción (You must wear a helmet). Mustn't: prohibición (You mustn't smoke here). Have to: obligación por reglas externas (I have to wear a uniform); don't have to = no es necesario (not 'prohibido'). Should: consejo (You should see a doctor). Could / might / may: posibilidad (It might rain; She could be at home). Can / could / may para permiso y peticiones (Could you help me? May I come in?). Would para ofertas y cortesía (Would you like some tea?). No llevan -s en he/she/it ni do/does en preguntas: Can she swim? Should he go?
# 
# ### Fórmulas y reglas
# 
# ```
# must
# mustn't
# have to
# don't have to
# should
# might
# ```
# 

# ### Ejemplo
# 
# ```
# Doctor: You should rest and drink water.
# Patient: Do I have to stay in bed?
# Doctor: No, you don't have to, but you mustn't exercise for three days.
# ```

# ### Ejercicios
# 1. ¿Qué diferencia hay entre mustn't y don't have to?
# 2. ¿Qué modal da consejos?
# 3. ¿Llevan -s los modales con he/she/it?
# 4. ¿Qué modal es más cortés: can o could?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Mustn't prohíbe; don't have to dice que no es necesario
# 2. Should
# 3. No
# 4. Could
# 
# </details>
# 
# ### Pregunta de práctica
# 'No es necesario venir' se dice…
# - A) You haven't to come
# - B) You mustn't come
# - C) You don't have to come
# - D) You can't have to come
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Don't have to = no hace falta; mustn't = prohibido.
# 
# </details>

# # Bloque GR4

# ## GR4.1 · B1 · Present perfect
# 
# ### Explicado fácil
# Conecta el pasado con el presente: experiencias, resultados y lo que empezó antes y sigue hasta hoy.
# 
# ### Explicación completa
# Forma: have/has + participio pasado (done, seen, been). Regulares: -ed; irregulares: be → been, go → gone/been, see → seen, write → written, eat → eaten, take → taken. Negativo: haven't/hasn't + participio. Pregunta: Have you …? Usos: 1) Experiencias de vida: I've been to Peru. 2) Resultado presente: I've lost my keys (y no los tengo). 3) Acciones que continúan: I've lived here for ten years; I've known her since 2015. 4) Novedades recientes: She has just arrived. Marcadores: ever, never, already, yet, just, recently, so far, for (duración), since (punto de inicio). NO se usa con un tiempo terminado (yesterday, in 2019, last week): usa pasado simple. Has gone = se fue y no está; has been = fue y volvió.
# 
# ### Fórmulas y reglas
# 
# ```
# have/has + participio
# for + duración
# since + punto de inicio
# ```
# 

# ### Ejemplo
# 
# ```
# A: Have you ever been to Spain?
# B: Yes, I have. I've been there twice.
# A: When did you go?
# B: I went in 2019. I've wanted to return since then.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma el present perfect?
# 2. ¿Qué se usa con since?
# 3. ¿Se usa con yesterday?
# 4. ¿Cuál es la diferencia entre has gone y has been?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. have/has + participio pasado
# 2. Un punto de inicio, como 2015 o Monday
# 3. No: se usa el pasado simple
# 4. Has gone: sigue allí; has been: ya volvió
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) I have lived here since 2015
# - B) I live here since 2015
# - C) I lived here since 2015
# - D) I am living here since 2015
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Duración que llega al presente: present perfect con since.
# 
# </details>

# ## GR4.2 · B1 · Pasado continuo y 'used to'
# 
# ### Explicado fácil
# El pasado continuo describe lo que estaba en progreso en el pasado. Used to habla de hábitos y estados que ya no existen.
# 
# ### Explicación completa
# Pasado continuo: was/were + verbo-ing (I was studying). Usos: acción en progreso en un momento (At 8 I was cooking), acción larga interrumpida por una corta (I was walking when it started to rain: while + continuo, when + simple), dos acciones simultáneas (She was reading while he was cooking), escenarios en una narración. Used to + verbo base: hábitos o estados pasados (We used to live in Cuenca; I used to be shy). Negativo: didn't use to. Pregunta: Did you use to…? Would también expresa hábitos pasados repetidos (every summer we would go to the beach), pero no estados (no: I would be shy). Be/get used to + -ing significa 'estar acostumbrado' (I'm used to getting up early).
# 
# ### Fórmulas y reglas
# 
# ```
# was/were + V-ing
# used to + V1
# be used to + V-ing
# ```
# 

# ### Ejemplo
# 
# ```
# When I was a child, we used to spend summers at my grandmother's house.
# One day, while I was playing in the garden, I found an old coin.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma el pasado continuo?
# 2. ¿Qué significa used to + verbo?
# 3. ¿Cuál es la diferencia entre used to y be used to?
# 4. ¿Cómo se usa while?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. was/were + verbo-ing
# 2. Hábito o estado del pasado que ya no existe
# 3. El segundo es 'estar acostumbrado' y va con -ing
# 4. Con una acción en progreso
# 
# </details>
# 
# ### Pregunta de práctica
# When you called, I ___ a shower.
# - A) have taken
# - B) took
# - C) was taking
# - D) am taking
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Acción en progreso interrumpida: pasado continuo.
# 
# </details>

# ## GR4.3 · B1 · Condicionales cero, primero y segundo
# 
# ### Explicado fácil
# Los condicionales expresan 'si pasa esto, pasa aquello'. Cada tipo cambia la probabilidad.
# 
# ### Explicación completa
# Cero: If + presente, presente → verdades generales (If you heat ice, it melts). Primero: If + presente, will + verbo base → situaciones reales o posibles en el futuro (If it rains, we'll stay home). Segundo: If + pasado, would + verbo base → situaciones hipotéticas o poco probables en el presente/futuro (If I won the lottery, I would travel). En el segundo se usa were para todas las personas en estilo formal: If I were you, I'd study more. Variantes con unless (= if not): Unless you hurry, you'll miss the bus. As long as, provided that: condición necesaria. Cuando la condición va primero se pone coma; si va al final, no. No se usa will en la cláusula if (If it rains, no: If it will rain).
# 
# ### Fórmulas y reglas
# 
# ```
# 0: if + presente, presente
# 1: if + presente, will
# 2: if + pasado, would
# ```
# 

# ### Ejemplo
# 
# ```
# If I had more time, I would learn to play the guitar.
# If you study, you'll pass.
# Unless you leave now, you'll be late.
# ```

# ### Ejercicios
# 1. ¿Qué estructura tiene el primer condicional?
# 2. ¿Qué significa unless?
# 3. ¿Se usa will después de if?
# 4. ¿Qué expresa el segundo condicional?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. If + presente, will + verbo base
# 2. Si no (if not)
# 3. No
# 4. Situaciones hipotéticas o poco probables
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) If I were rich, I would buy a house
# - B) If I will be rich, I would buy a house
# - C) If I was rich, I will buy a house
# - D) If I were rich, I will buy a house
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Segundo condicional: if + pasado, would + verbo.
# 
# </details>

# ## GR4.4 · B1 · Voz pasiva
# 
# ### Explicado fácil
# La pasiva se usa cuando importa más la acción o lo que la recibe que quién la hace.
# 
# ### Explicación completa
# Forma: to be (en el tiempo necesario) + participio pasado. Presente: The car is washed every week. Pasado: The window was broken yesterday. Futuro: The report will be finished tomorrow. Present perfect: The house has been sold. Con modales: The form must be signed. El agente (quien hace la acción) se añade con by solo si es importante: The Mona Lisa was painted by Leonardo. Se usa cuando el agente es desconocido, obvio o irrelevante: My bike was stolen. En estilo científico y formal: The samples were heated to 60 °C. Verbos con dos objetos: I was given a gift. Transformación: The chef cooks the meal → The meal is cooked by the chef. Los verbos intransitivos (arrive, happen) no tienen pasiva.
# 
# ### Fórmulas y reglas
# 
# ```
# be + participio pasado
# agente con by
# ```
# 

# ### Ejemplo
# 
# ```
# Active: Someone stole my bike.
# Passive: My bike was stolen.
# The results will be published next month.
# The bridge was built in 1980.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma la voz pasiva?
# 2. ¿Para qué sirve by?
# 3. ¿Tienen pasiva los verbos intransitivos?
# 4. ¿Cuándo se omite el agente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. to be + participio pasado
# 2. Para indicar quien hace la acción
# 3. No
# 4. Cuando es desconocido, obvio o irrelevante
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) The letter was written by Ana
# - B) The letter wrote by Ana
# - C) The letter was write by Ana
# - D) The letter is wrote by Ana
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Pasiva: be + participio pasado.
# 
# </details>

# ## GR4.5 · B1 · Gerundios e infinitivos
# 
# ### Explicado fácil
# Después de algunos verbos va -ing y después de otros va to + verbo. Hay que aprenderlos por grupos.
# 
# ### Explicación completa
# Verbos + -ing: enjoy, avoid, finish, keep, mind, suggest, practise, consider, imagine, give up (I enjoy reading). Verbos + to + verbo: want, need, hope, plan, decide, agree, refuse, promise, learn, manage, afford (I decided to leave). Verbos con ambos y mismo sentido: like, love, hate, start, begin (I like swimming / to swim). Verbos que cambian de sentido: stop (stop smoking = dejar de fumar; stop to smoke = parar para fumar), remember (remember locking = recordar haber cerrado; remember to lock = no olvidar cerrar), try (try adding salt = probar; try to open = intentar). Después de preposiciones siempre -ing (interested in learning). Como sujeto, el gerundio es natural: Swimming is good for you. Infinitivo de propósito: I went to the shop to buy milk.
# 
# ### Fórmulas y reglas
# 
# ```
# enjoy/avoid/finish + -ing
# want/need/decide + to
# preposición + -ing
# ```
# 

# ### Ejemplo
# 
# ```
# I enjoy cooking, but I hate washing the dishes.
# She decided to study medicine.
# I'm interested in learning Japanese.
# ```

# ### Ejercicios
# 1. ¿Qué va después de enjoy?
# 2. ¿Qué va después de want?
# 3. ¿Qué va después de una preposición?
# 4. ¿Qué significa stop doing vs stop to do?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un verbo en -ing
# 2. To + verbo base
# 3. Un verbo en -ing
# 4. Dejar de hacer vs parar para hacer
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) I enjoy playing tennis
# - B) I enjoy to play tennis
# - C) I enjoy play tennis
# - D) I enjoy played tennis
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Enjoy va seguido de -ing.
# 
# </details>

# ## GR4.6 · B1 · Oraciones de relativo y estilo indirecto básico
# 
# ### Explicado fácil
# Los relativos unen información sobre una persona o cosa. El estilo indirecto cuenta lo que alguien dijo.
# 
# ### Explicación completa
# Relativos: who (personas), which (cosas), that (personas o cosas, defining), whose (posesión), where (lugar), when (tiempo). Defining (esenciales, sin comas): The man who lives next door is a doctor. Non-defining (extra, con comas, no usan that): My sister, who lives in Lima, is a nurse. Se puede omitir el relativo cuando es objeto: The book (that) I read was great. Estilo indirecto: se retrocede un tiempo: presente → pasado, pasado → past perfect, will → would, can → could. Cambian pronombres, tiempos (now → then, today → that day, tomorrow → the next day, here → there). Verbos: said (She said she was tired), told + persona (She told me she was tired). Preguntas: He asked if/whether I was ready; She asked where I lived (orden afirmativo, sin do). Órdenes: told me to sit.
# 
# ### Fórmulas y reglas
# 
# ```
# who/which/that/whose
# reported speech: un paso atrás en el tiempo
# ```
# 

# ### Ejemplo
# 
# ```
# Direct: 'I'm tired,' she said.
# Indirect: She said (that) she was tired.
# Direct: 'Where do you live?'
# Indirect: He asked me where I lived.
# ```

# ### Ejercicios
# 1. ¿Qué relativo se usa con personas?
# 2. ¿Cómo cambia will en estilo indirecto?
# 3. ¿Qué cambia now en estilo indirecto?
# 4. ¿Se pueden omitir los relativos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Who
# 2. A would
# 3. A then
# 4. Sí, cuando son objeto
# 
# </details>
# 
# ### Pregunta de práctica
# 'I will call you,' he said → He said he ___ call me.
# - A) would
# - B) will
# - C) can
# - D) is going
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Will retrocede a would.
# 
# </details>

# # Bloque GR5

# ## GR5.1 · B2 · Past perfect y perfectos continuos
# 
# ### Explicado fácil
# El past perfect habla de algo anterior a otro momento del pasado. Los continuos subrayan la duración.
# 
# ### Explicación completa
# Past perfect: had + participio (When I arrived, the film had started). Usos: acción anterior a otra del pasado, y en el tercer condicional y en estilo indirecto. Marcadores: before, after, by the time, already, just, never … before. Present perfect continuous: have/has been + V-ing: acción que empezó en el pasado y sigue o acaba de terminar, con énfasis en la duración o el resultado (I've been waiting for an hour; Your eyes are red: have you been crying?). Past perfect continuous: had been + V-ing (She was exhausted because she had been working all day). Future perfect: will have + participio (By 2030 I will have finished my degree). Future continuous: will be + V-ing (This time tomorrow I'll be flying). Futuro perfecto continuo: will have been + V-ing (In June I'll have been working here for five years).
# 
# ### Fórmulas y reglas
# 
# ```
# had + pp
# have been + V-ing
# had been + V-ing
# will have + pp
# ```
# 

# ### Ejemplo
# 
# ```
# When I got to the station, the train had already left.
# She was tired because she had been working all day.
# By next June, I will have finished my degree.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma el past perfect?
# 2. ¿Qué enfatiza el present perfect continuous?
# 3. ¿Cómo se forma el future perfect?
# 4. ¿Qué tiempo se usa en la otra parte de 'By the time I arrived, …'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. had + participio
# 2. La duración o el resultado reciente
# 3. will have + participio
# 4. Past perfect
# 
# </details>
# 
# ### Pregunta de práctica
# 'Cuando llegué, ellos ya se habían ido' →
# - A) When I arrived, they were leaving already
# - B) When I arrived, they already left
# - C) When I arrived, they had already left
# - D) When I arrived, they have already left
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Acción anterior a otra pasada: past perfect.
# 
# </details>

# ## GR5.2 · B2 · Tercer condicional, mixtos y wish
# 
# ### Explicado fácil
# Hablan de lo irreal en el pasado y de deseos. Son la forma de expresar arrepentimiento y críticas.
# 
# ### Explicación completa
# Tercero: If + past perfect, would have + participio → pasado irreal (If I had studied, I would have passed). Variantes con might/could have. Mixto (pasado → presente): If I had taken that job, I would be rich now. Mixto (presente → pasado): If I were more careful, I wouldn't have broken it. Wish / if only: 1) Presente irreal: wish + pasado (I wish I had more time; I wish I were taller). 2) Pasado: wish + past perfect (I wish I had listened). 3) Quejas o cambios deseados: wish + would (I wish you would stop shouting). Evita wish + would con el propio sujeto. Had better + verbo base: consejo fuerte (You'd better hurry). It's time + pasado: It's time we left. Would rather + pasado (preferencia sobre otros): I'd rather you stayed.
# 
# ### Fórmulas y reglas
# 
# ```
# 3.º: if + had + pp, would have + pp
# wish + pasado/past perfect/would
# ```
# 

# ### Ejemplo
# 
# ```
# If I had known about the exam, I would have studied more.
# I wish I had more free time.
# I wish he wouldn't talk so loudly.
# ```

# ### Ejercicios
# 1. ¿Qué estructura tiene el tercer condicional?
# 2. ¿Qué se usa con wish para el presente?
# 3. ¿Qué se usa con wish para quejarse de algo?
# 4. ¿Qué significa had better?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. If + had + participio, would have + participio
# 2. El pasado simple
# 3. Wish + would
# 4. Es mejor que (consejo fuerte)
# 
# </details>
# 
# ### Pregunta de práctica
# 'Si hubiera estudiado, habría aprobado'
# - A) If I have studied, I would passed
# - B) If I studied, I would pass
# - C) If I had studied, I would have passed
# - D) If I would have studied, I had passed
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Tercer condicional: past perfect + would have + participio.
# 
# </details>

# ## GR5.3 · B2 · Pasiva avanzada y causativa
# 
# ### Explicado fácil
# La pasiva con verbos de opinión, con modales y la causativa (have something done) son típicas del nivel B2.
# 
# ### Explicación completa
# Pasiva con modales y perfectos: The work must be finished; The window has been broken; The project should have been completed. Pasiva con verbos de opinión: It is said that he is rich = He is said to be rich; She is believed to have left. Pasiva con -ing: I hate being told what to do. Causativa: have/get + objeto + participio: I had my car repaired (alguien lo reparó); She's having her hair cut. Para experiencias desagradables: He had his wallet stolen. Get something done es más informal. Con make y let: People were made to wait (con make, la pasiva usa to). Pasiva impersonal: It was announced that the shop would close. Se usa mucho en prensa y escritos científicos.
# 
# ### Fórmulas y reglas
# 
# ```
# be + pp
# have + objeto + pp
# He is said to…
# ```
# 

# ### Ejemplo
# 
# ```
# I need to have my car serviced.
# She had her hair cut yesterday.
# He is believed to be the best player in the world.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma la causativa?
# 2. ¿Cómo se dice 'se dice que es rico'?
# 3. ¿Qué indica I had my wallet stolen?
# 4. ¿Para qué sirve la pasiva en la ciencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. have/get + objeto + participio
# 2. He is said to be rich
# 3. Que alguien me robó la billetera
# 4. Para centrarse en el proceso, no en quien lo hace
# 
# </details>
# 
# ### Pregunta de práctica
# 'Me cortaron el pelo' (otra persona lo hizo) →
# - A) I had cut my hair
# - B) I had my hair cut
# - C) I have cut hair
# - D) I cut my hair
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Causativa: have + objeto + participio.
# 
# </details>

# ## GR5.4 · B2 · Estilo indirecto completo y modales de deducción
# 
# ### Explicado fácil
# Con el estilo indirecto cuentas lo que otro dijo. Los modales de deducción dicen qué tan seguro estás de algo.
# 
# ### Explicación completa
# Estilo indirecto: retroceso de tiempos (presente simple → pasado simple; presente continuo → pasado continuo; pasado simple y present perfect → past perfect; will → would; can → could; may → might; must → had to). No se retrocede si lo dicho sigue siendo verdad o el verbo introductor está en presente (He says he is busy). Verbos introductorios: advise, warn, admit, deny, suggest, promise, offer, refuse, accuse… (She admitted taking the money; He suggested going out). Deducción: must be (seguro), may/might/could be (posible), can't be (imposible). En el pasado: must have + pp (seguro), might/could have + pp (posible), can't/couldn't have + pp (imposible), should have + pp (crítica o arrepentimiento: You should have called), needn't have + pp (innecesario que hizo).
# 
# ### Fórmulas y reglas
# 
# ```
# must/might/can't have + pp
# retroceso de tiempos
# ```
# 

# ### Ejemplo
# 
# ```
# She's not answering. She must be sleeping.
# He can't have left: his car is here.
# You should have told me earlier.
# ```

# ### Ejercicios
# 1. ¿Qué modal expresa certeza?
# 2. ¿Qué modal expresa imposibilidad?
# 3. ¿Qué expresa should have + participio?
# 4. ¿Cómo se retrocede must en estilo indirecto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Must
# 2. Can't
# 3. Crítica o arrepentimiento
# 4. Had to
# 
# </details>
# 
# ### Pregunta de práctica
# 'Seguro que se fue' (deducción)
# - A) He should leave
# - B) He must have left
# - C) He might leaving
# - D) He can't have left
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Seguridad sobre el pasado: must have + participio.
# 
# </details>

# # Bloque GR6

# ## GR6.1 · C1 · Inversión y énfasis
# 
# ### Explicado fácil
# Para enfatizar, el inglés formal invierte el orden del sujeto y el auxiliar después de ciertas expresiones negativas o restrictivas.
# 
# ### Explicación completa
# Inversión tras adverbios negativos o restrictivos: never, rarely, seldom, hardly … when, no sooner … than, not only … but also, under no circumstances, only after, little. Se coloca un auxiliar antes del sujeto: Never have I seen such a view; No sooner had she arrived than it started to rain; Not only did he forget, but he also lied. Condicionales sin if: Should you need help, call me; Were I you, I'd accept; Had I known, I would have helped. Inversión con so/such: So tired was he that he fell asleep. Énfasis con do: I do like it. Estructuras con so/neither: So do I; Neither can she. Este registro es formal o literario; en conversación es raro.
# 
# ### Fórmulas y reglas
# 
# ```
# Never have I…
# No sooner had… than…
# Should you…
# Had I known…
# ```
# 

# ### Ejemplo
# 
# ```
# Hardly had I closed the door when the phone rang.
# Under no circumstances should you open this file.
# Had I known, I would have helped.
# ```

# ### Ejercicios
# 1. ¿Qué pasa después de never al inicio de la frase?
# 2. ¿Cómo se dice 'Si necesitas ayuda' de forma formal?
# 3. ¿Cómo se completa 'No sooner had she arrived …'?
# 4. ¿Para qué sirve do en I do like it?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Se invierte el auxiliar y el sujeto
# 2. Should you need help
# 3. than it started to rain
# 4. Para enfatizar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) Never have I seen such a beautiful place
# - B) Never I have seen such a beautiful place
# - C) Never I saw such a beautiful place
# - D) Never have seen I such a beautiful place
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Adverbio negativo al inicio: auxiliar + sujeto.
# 
# </details>

# ## GR6.2 · C1 · Oraciones hendidas (cleft) y focalización
# 
# ### Explicado fácil
# Las oraciones hendidas permiten poner el foco en una parte de la información.
# 
# ### Explicación completa
# It-cleft: It + be + elemento enfatizado + that/who …: It was Maria who solved the problem. It was in Quito that we met. Wh-cleft (pseudo-cleft): What + sujeto + verbo + be + elemento: What I need is a holiday; What he did was (to) call the police. Reverse wh-cleft: A holiday is what I need. All/the thing/the reason: All I want is peace; The reason why I'm here is to learn. Se usan para contrastar, corregir o destacar. También: There's/It's … that …; It's not … but …. En la escritura académica ayudan a presentar tesis y contrastes con claridad.
# 
# ### Fórmulas y reglas
# 
# ```
# It was … that …
# What … is …
# All I want is …
# ```
# 

# ### Ejemplo
# 
# ```
# It wasn't the price that surprised me; it was the quality.
# What I like most about the course is the variety.
# ```

# ### Ejercicios
# 1. ¿Cómo se forma una it-cleft?
# 2. ¿Cómo empieza una wh-cleft?
# 3. ¿Para qué sirven las hendidas?
# 4. ¿Cómo se completa 'All I want is …'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. It + be + elemento + that/who
# 2. What + sujeto + verbo
# 3. Para dar énfasis o contraste
# 4. Con la cosa deseada: All I want is peace
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál enfatiza 'Ana'?
# - A) It broke the window Ana
# - B) Ana broke it the window
# - C) It was Ana who broke the window
# - D) Was Ana who broke
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. It-cleft: It was + elemento + who/that.
# 
# </details>

# ## GR6.3 · C1 · Cláusulas de participio y reducción
# 
# ### Explicado fácil
# Los participios y gerundios permiten acortar oraciones y escribir con más fluidez.
# 
# ### Explicación completa
# Participio presente (-ing): acciones simultáneas o causa (Walking home, I saw an accident; Feeling tired, she went to bed). Participio pasado: pasiva o estado (Written in 1850, the book is still popular; Given more time, we could finish). Perfecto: Having finished the exam, he left. Con after, before, while, on: On arriving, she called him. Reducir relativas: The man talking to Ana is my boss (who is talking); the books written by him. El sujeto de la cláusula participial debe ser el mismo que el de la oración principal; si no, queda 'colgante' (error: Walking down the street, the sun was shining). Mucho uso en el inglés escrito y en las lecturas de examen.
# 
# ### Fórmulas y reglas
# 
# ```
# V-ing / V-ed / Having + pp
# mismo sujeto
# ```
# 

# ### Ejemplo
# 
# ```
# Having finished her homework, she went out.
# The students asked to leave were upset.
# Feeling sick, he stayed in bed.
# ```

# ### Ejercicios
# 1. ¿Para qué sirve Having + participio?
# 2. ¿Qué es una cláusula colgante?
# 3. ¿Cómo se reduce who is talking?
# 4. ¿Qué se usa para acciones simultáneas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para indicar una acción anterior a otra
# 2. Una cuyo sujeto no coincide con el de la oración principal
# 3. Talking
# 4. El participio presente (-ing)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) Having eaten, we went for a walk
# - B) Having ate, we went for a walk
# - C) Have eaten, we went for a walk
# - D) Eaten, we go for a walk
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Having + participio pasado.
# 
# </details>

# ## GR6.4 · C1 · Conectores y cohesión del discurso
# 
# ### Explicado fácil
# Los conectores marcan la relación entre ideas: adición, contraste, causa, consecuencia, concesión y secuencia.
# 
# ### Explicación completa
# Adición: moreover, furthermore, in addition, besides. Contraste: however, nevertheless, on the other hand, whereas, while, in contrast. Concesión: although, even though, despite / in spite of (+ sustantivo o -ing), albeit. Causa: because, since, as, due to, owing to. Consecuencia: therefore, thus, consequently, as a result, hence. Propósito: so that, in order to. Ejemplificación: for instance, such as. Conclusión: in conclusion, to sum up, overall. Diferencias: although + cláusula; despite + sustantivo (Despite the rain, we went out); however va entre comas o después de punto y coma: …; however, … Evita repetir 'and' y 'but' en textos académicos.
# 
# ### Fórmulas y reglas
# 
# ```
# however
# moreover
# nevertheless
# despite + noun
# therefore
# ```
# 

# ### Ejemplo
# 
# ```
# The project was expensive. However, it was successful.
# Despite being tired, she kept working.
# Although it rained, we went out.
# ```

# ### Ejercicios
# 1. ¿Qué conector expresa consecuencia?
# 2. ¿Qué va después de despite?
# 3. ¿Qué conector expresa contraste?
# 4. ¿Cómo se concluye un texto formal?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Therefore o consequently
# 2. Un sustantivo o un -ing
# 3. However
# 4. In conclusion
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) Despite the rain, we went out
# - B) Despite it rained, we went out
# - C) Despite of the rain, we went out
# - D) Despite that rained, we went out
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Despite va con sustantivo o -ing, sin 'of'.
# 
# </details>

# ## GR6.5 · C1 · Registro formal y académico
# 
# ### Explicado fácil
# Una misma idea se dice distinto en una conversación y en un artículo. Elegir el registro es parte de hablar bien.
# 
# ### Explicación completa
# Formal: voz pasiva (It was observed that…), nominalización (The growth of the economy), verbos de una palabra (ask → inquire; start → commence; get → obtain; need → require), sin contracciones, hedging para suavizar (It appears that; This may suggest; tends to). Informal: contracciones, phrasal verbs (look into), vocabulario corto, 'you' impersonal. Correo formal: Dear Sir/Madam,… I am writing to enquire about…; Yours faithfully (si no conoces el nombre) / Yours sincerely (si lo conoces). Estructuras: It is widely believed that…; There is evidence that…; The findings indicate…. Evita: slang, exclamaciones, 'a lot of' (usa numerous/a great deal of). La claridad sigue siendo la meta: la oración larga no es mejor por serlo.
# 
# ### Fórmulas y reglas
# 
# ```
# Formal: pasiva, nominalización, hedging
# Yours faithfully / sincerely
# ```
# 

# ### Ejemplo
# 
# ```
# Informal: We need to look into this.
# Formal: This matter requires further investigation.
# The results suggest that the method may be effective.
# ```

# ### Ejercicios
# 1. ¿Qué cierre se usa si no conoces el nombre?
# 2. ¿Qué es el hedging?
# 3. ¿Se usan contracciones en inglés formal?
# 4. ¿Cuál es el sinónimo formal de need?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Yours faithfully
# 2. Suavizar afirmaciones con expresiones como may o it appears
# 3. No
# 4. Require
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es más formal?
# - A) The committee will kick off the review
# - B) The committee will commence the review
# - C) The committee is gonna begin
# - D) The committee will start the review
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Commence es la opción más formal.
# 
# </details>

# # Bloque GR7

# ## GR7.1 · C2 · Elipsis, sustitución y referencia
# 
# ### Explicado fácil
# Los hablantes expertos evitan repetir: omiten o reemplazan palabras cuando el contexto las aclara.
# 
# ### Explicación completa
# Elipsis: omitir palabras repetidas: She can sing and (she can) dance; I wanted to go, but she didn't (want to). Auxiliares: A: Have you finished? B: Yes, I have (finished). Sustitución: one/ones (I like the red one); do so (He asked her to leave, and she did so); so/not (I think so; I hope not); the same. Referencia: this/that para referirse a lo dicho antes (That's what I meant), such, the former/the latter (en textos formales: the former = el primero, the latter = el segundo). Pronombres de relativo con referencia a toda la cláusula: He passed, which surprised everyone. Cuidado con la ambigüedad: si el lector puede dudar a qué se refiere, repite el sustantivo.
# 
# ### Fórmulas y reglas
# 
# ```
# one/ones
# do so
# so/not
# the former / the latter
# ```
# 

# ### Ejemplo
# 
# ```
# A: Are you coming?
# B: I'd like to, but I can't.
# A: Which jacket do you prefer?
# B: The black one.
# He lost the match, which surprised nobody.
# ```

# ### Ejercicios
# 1. ¿Qué reemplaza one en 'the red one'?
# 2. ¿Qué se usa para 'el primero de dos' en un texto formal?
# 3. ¿Cómo se dice 'espero que no'?
# 4. ¿Para qué sirve which al final, como en 'He passed, which surprised everyone'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un sustantivo ya mencionado
# 2. The former
# 3. I hope not
# 4. Para referirse a toda la oración anterior
# 
# </details>
# 
# ### Pregunta de práctica
# 'Creo que sí.'
# - A) I think that yes
# - B) I think it
# - C) I think so
# - D) I think yes
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Sustitución con so.
# 
# </details>

# ## GR7.2 · C2 · Matices de modales, futuro y subjuntivo
# 
# ### Explicado fácil
# Pequeñas diferencias de forma cambian el significado y el grado de cortesía.
# 
# ### Explicación completa
# Futuros en matices: will (decisión, predicción), going to (plan), present continuous (arreglo), be about to (inminente), be to + verbo (orden, plan oficial: The president is to visit Peru), be due to (programado), will be -ing (algo que estará en curso), will have + pp (completado antes de). Modales: may (formal, permiso, posible), might (más remoto), could (posible), shall (ofertas y sugerencias con I/we: Shall I open the window?), would (hábitos pasados, cortesía, condicionales), ought to (casi igual a should; menos común), needn't (British) / don't need to. Subjuntivo formal: suggest/insist/recommend/demand + (that) + sujeto + verbo base (I suggest that he go; It is essential that she be present); en el uso informal: he goes / should go. Were en condicionales y wishes (If I were…).
# 
# ### Fórmulas y reglas
# 
# ```
# be about to
# be to
# shall
# ought to
# subjuntivo: recommend that he go
# ```
# 

# ### Ejemplo
# 
# ```
# The train is about to leave.
# I suggest that he apply immediately.
# Shall we begin?
# The CEO is to announce the results tomorrow.
# ```

# ### Ejercicios
# 1. ¿Qué expresa be about to?
# 2. ¿Qué modal sirve para ofertas con I/we?
# 3. ¿Qué forma lleva el verbo tras 'recommend that'?
# 4. ¿Qué expresa be to + verbo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que algo está a punto de ocurrir
# 2. Shall
# 3. La forma base
# 4. Un plan oficial o una orden
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es el subjuntivo formal?
# - A) I insist that she attends the meeting
# - B) I insist that she attending the meeting
# - C) I insist she to attend the meeting
# - D) I insist that she attend the meeting
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Insist that + sujeto + verbo base.
# 
# </details>

# ## GR7.3 · C2 · Phrasal verbs, idioms y colocaciones
# 
# ### Explicado fácil
# Hablar como nativo es combinar palabras como lo hacen ellos: no se dice 'do a mistake' sino 'make a mistake'.
# 
# ### Explicación completa
# Phrasal verbs: verbo + partícula que cambia el sentido. Separables (el objeto va en medio si es pronombre): turn off the light / turn it off. Inseparables: look after her, run into him. Con tres partes: look forward to, get along with, put up with. Frecuentes: give up (rendirse), find out (descubrir), carry on (continuar), come up with (idear), turn down (rechazar), set up (establecer), figure out (resolver). Colocaciones: make a decision / do homework / take a break / have a look / pay attention / catch a cold / heavy rain / strong coffee / deeply concerned / highly likely. Idioms: break the ice (romper el hielo), a piece of cake (algo muy fácil), once in a blue moon (rara vez), hit the nail on the head (dar en el clavo). Se aprenden en contexto, en frases completas, no por listas sueltas.
# 
# ### Fórmulas y reglas
# 
# ```
# make/do
# phrasal verbs separables
# collocations
# ```
# 

# ### Ejemplo
# 
# ```
# We have to come up with a plan.
# She turned the offer down.
# I'm looking forward to seeing you.
# He made a big mistake, but he won't give up.
# ```

# ### Ejercicios
# 1. ¿Qué significa give up?
# 2. ¿Se dice 'do a mistake'?
# 3. ¿Qué es un phrasal verb?
# 4. ¿Cómo se dice 'apagar la luz'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Rendirse
# 2. No: make a mistake
# 3. Un verbo con una partícula que cambia su sentido
# 4. Turn off the light
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es correcta?
# - A) make a decision
# - B) do a decision
# - C) take a decision of
# - D) have a decide
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Colocación: make a decision.
# 
# </details>

# ## GR7.4 · C2 · Puntuación, párrafos y estilo
# 
# ### Explicado fácil
# La puntuación y la estructura del párrafo cambian el sentido. Un buen texto tiene claridad, ritmo y precisión.
# 
# ### Explicación completa
# Coma: en listas (Oxford comma opcional), tras expresiones introductorias (However, …), con cláusulas no restrictivas (My brother, who lives in Lima, is a nurse), entre adjetivos coordinados (a cold, dark night). No separes sujeto y verbo con coma. Punto y coma: une dos oraciones relacionadas (I was tired; I went to bed). Dos puntos: introducen lista o explicación. Apóstrofo: posesión (the teacher's desk, the teachers' room) y contracciones; nunca para plurales (not 'apple's'). Párrafo: idea principal (topic sentence), desarrollo con ejemplos, cierre. Ensayo: introducción con tesis, desarrollo, conclusión. Claridad: oraciones activas, verbos fuertes, evitar la nominalización excesiva y la repetición. Revisión: leer en voz alta, cortar lo innecesario.
# 
# ### Fórmulas y reglas
# 
# ```
# coma
# punto y coma
# apóstrofo
# idea principal + ejemplos
# ```
# 

# ### Ejemplo
# 
# ```
# I need three things: a pen, a notebook, and a ruler.
# The students' books were on the teacher's desk.
# He was late; however, he was calm.
# ```

# ### Ejercicios
# 1. ¿Para qué sirve el punto y coma?
# 2. ¿Se usa apóstrofo para formar plurales?
# 3. ¿Qué es la oración temática?
# 4. ¿Cuándo se separa con comas una cláusula de relativo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para unir dos oraciones relacionadas
# 2. No
# 3. La que expresa la idea principal del párrafo
# 4. Cuando es no restrictiva
# 
# </details>
# 
# ### Pregunta de práctica
# 'Los libros de los alumnos' (varios alumnos):
# - A) The students' books
# - B) The student's books
# - C) The students book's
# - D) The students books'
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Plural terminado en s: apóstrofo después.
# 
# </details>
