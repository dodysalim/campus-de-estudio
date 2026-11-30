#!/usr/bin/env python
# coding: utf-8

# # Lógica Matemática
# 
# Proposiciones, conectivos, tablas de verdad, equivalencias, inferencias, cuantificadores, demostraciones, inducción, circuitos y límites de la lógica.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **LM1**: 1. Proposiciones y valores de verdad; 2. Conectivos: negación, conjunción y disyunción; 3. Condicional y bicondicional; 4. Tablas de verdad, tautologías y contradicciones
# - **LM2**: 1. Equivalencias lógicas y leyes de De Morgan; 2. Inferencias: modus ponens, modus tollens y silogismos; 3. Cuantificadores: para todo y existe; 4. Negación de cuantificadores y lenguaje matemático
# - **LM3**: 1. Métodos de demostración: directa, contrarrecíproca y contradicción; 2. Inducción matemática; 3. Lógica, circuitos y álgebra booleana; 4. Lógica y computación: SAT, verificación y límites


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


# # Bloque LM1

# ## LM1.1 · Proposiciones y valores de verdad
# 
# ### Idea intuitiva
# Una proposición es una frase que es verdadera o falsa, pero no las dos cosas. «Quito es la capital de Ecuador» es verdadera; «¡Ven acá!» no es proposición.
# 
# ### Desarrollo
# **Definición.** Una **proposición** es un enunciado declarativo con un valor de verdad definido: verdadero (V, $1$) o falso (F, $0$). No lo son las preguntas, órdenes, exclamaciones ni los enunciados con variables sin valor («$x+2=5$» es un *enunciado abierto*). Se nombran con $p,q,r$. Principios: *tercero excluido* (es V o es F) y *no contradicción* (no ambas).
# 
# **Ejemplo resuelto.** «Quito es la capital de Ecuador»: proposición, V. «$2+2=5$»: proposición, F. «¡Ven acá!»: no es proposición. «$x+1=3$»: no es proposición hasta dar valor a $x$.
# 
# ### Conceptos clave
# 
# - p, q, r
# - V/F (1/0)
# - tercero excluido
# - no contradicción
# 


frases = {"Quito es la capital de Ecuador": True, "2 + 2 = 5": False, "¡Ven acá!": None, "x + 1 = 3": None}
for f, v in frases.items(): print(f"{f!r:36s} →", "proposición," if v is not None else "NO es proposición", ("V" if v else "F") if v is not None else "")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 'Quito es la capital de Ecuador'     → proposición, V
# '2 + 2 = 5'                          → proposición, F
# '¡Ven acá!'                          → NO es proposición 
# 'x + 1 = 3'                          → NO es proposición 
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una proposición?
# 2. ¿Es «¿Cómo estás?» una proposición?
# 3. ¿Y «7 es primo»?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un enunciado que es verdadero o falso
# 2. No
# 3. Sí, verdadera
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es una proposición?
# - A) Cierra la puerta
# - B) Hoy es lunes
# - C) $x + 3$
# - D) ¿Qué hora es?
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se puede decir V o F.
# 
# </details>

# ## LM1.2 · Conectivos: negación, conjunción y disyunción
# 
# ### Idea intuitiva
# «No» invierte, «y» exige las dos cosas, «o» basta con una. Así hablas todos los días.
# 
# ### Desarrollo
# **Conectivos.**
# 
# | $p$ | $q$ | $\neg p$ | $p\wedge q$ | $p\vee q$ | $p\oplus q$ |
# |---|---|---|---|---|---|
# | V | V | F | V | V | F |
# | V | F | F | F | V | V |
# | F | V | V | F | V | V |
# | F | F | V | F | F | F |
# 
# $\neg p$ invierte el valor; $p\wedge q$ solo es V si ambas lo son; $p\vee q$ (inclusiva) es V si al menos una lo es; $p\oplus q$ (exclusiva) es V si exactamente una lo es. En español «o» puede ser cualquiera de las dos: en lógica se aclara. **Precedencia:** $\neg$, luego $\wedge$, luego $\vee$; ante la duda, paréntesis.
# 
# ### Conceptos clave
# 
# - $\neg p$
# - $p \wedge q$
# - $p \vee q$
# - p ⊕ q
# - precedencia ¬ > ∧ > ∨
# 


from itertools import product
print("p q | ¬p  p∧q  p∨q  p⊕q")
for p, q in product([True, False], repeat=2):
    f = lambda b: "V" if b else "F"
    print(f"{f(p)} {f(q)} |  {f(not p)}    {f(p and q)}    {f(p or q)}    {f(p != q)}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# p q | ¬p  p∧q  p∨q  p⊕q
# V V |  F    V    V    F
# V F |  F    F    V    V
# F V |  V    F    V    V
# F F |  V    F    F    F
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué hace la negación?
# 2. ¿Cuándo es falsa p ∨ q?
# 3. ¿Qué es la disyunción exclusiva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Invierte el valor de verdad
# 2. Solo cuando ambas son falsas
# 3. Verdadera si exactamente una es verdadera
# 
# </details>
# 
# ### Problema de autoevaluación
# $p \wedge q$ es verdadera cuando…
# - A) Ambas son falsas
# - B) Ambas son verdaderas
# - C) p es falsa
# - D) Alguna es verdadera
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La conjunción exige las dos.
# 
# </details>

# ## LM1.3 · Condicional y bicondicional
# 
# ### Idea intuitiva
# «Si llueve, me mojo». Solo es mentira si llueve y no me mojo. Si no llueve, la promesa no se rompe.
# 
# ### Desarrollo
# **Condicional.** $p\to q$ («si $p$ entonces $q$») es falso **solo** cuando $p$ es V y $q$ es F. $p$ es el antecedente y $q$ el consecuente. Variantes: recíproco $q\to p$, inverso $\neg p\to\neg q$ y **contrarrecíproco** $\neg q\to\neg p$ (equivalente al original). Además
# 
# $$p\to q\equiv\neg p\vee q,\qquad p\leftrightarrow q\ \text{es V cuando ambos tienen el mismo valor}.$$
# 
# **Ejemplo resuelto.**
# 
# | $p$ | $q$ | $p\to q$ | $q\to p$ | $p\leftrightarrow q$ | $\neg q\to\neg p$ |
# |---|---|---|---|---|---|
# | V | V | V | V | V | V |
# | V | F | F | V | F | F |
# | F | V | V | F | F | V |
# | F | F | V | V | V | V |
# 
# Observa que $p\to q$ y $q\to p$ **no** coinciden (filas 2 y 3), mientras que $p\to q$ y su contrarrecíproco $\neg q\to\neg p$ sí tienen los mismos valores en cada fila.
# 
# ### Conceptos clave
# 
# - $p \to q \equiv \neg p \vee q$
# - contrarrecíproco $\neg q \to \neg p$
# - p ↔ q
# 


from itertools import product
f = lambda b: "V" if b else "F"
print("p q | p→q  q→p  p↔q  ¬q→¬p")
for p, q in product([True, False], repeat=2):
    imp = (not p) or q
    print(f"{f(p)} {f(q)} |  {f(imp)}    {f((not q) or p)}    {f(p == q)}     {f(q or (not p))}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# p q | p→q  q→p  p↔q  ¬q→¬p
# V V |  V    V    V     V
# V F |  F    V    F     F
# F V |  V    F    F     V
# F F |  V    V    V     V
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuál es el contrarrecíproco de p → q?
# 2. ¿Es equivalente al original?
# 3. ¿Cuándo p ↔ q es verdadera?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\neg q \to \neg p$
# 2. Sí
# 3. Cuando tienen el mismo valor de verdad
# 
# </details>
# 
# ### Problema de autoevaluación
# $p \to q$ es falsa solo cuando…
# - A) p es V y q es F
# - B) p es F
# - C) q es V
# - D) ambas son V
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Promesa rota.
# 
# </details>

# ## LM1.4 · Tablas de verdad, tautologías y contradicciones
# 
# ### Idea intuitiva
# Una tabla de verdad prueba todos los casos posibles para ver cuándo una frase compuesta es verdadera.
# 
# ### Desarrollo
# **Tablas de verdad.** Con $n$ proposiciones simples hay $2^n$ filas. Se evalúan las subexpresiones de adentro hacia afuera.
# 
# - **Tautología:** siempre V (por ejemplo $p\vee\neg p$).
# - **Contradicción:** siempre F ($p\wedge\neg p$).
# - **Contingencia:** a veces V, a veces F.
# 
# Dos fórmulas son **equivalentes** ($\equiv$) si tienen la misma tabla.
# 
# **Ejemplo resuelto.** $p\vee\neg p$: tautología. $p\wedge\neg p$: contradicción. $(p\to q)\vee(q\to p)$: tautología (si $p$ es V, $q\to p$ lo es; si $p$ es F, $p\to q$ lo es). $p\wedge q$: contingencia.
# 
# #### 💬 Conversación de estudio: «Verdadero o falso»
# 
# **Profesor Armando:** p: «llueve»; q: «hay clase». ¿Cuándo es falso p → q?
# 
# **Alumna Camila:** Solo cuando p es verdadero y q es falso: llueve y no hay clase.
# 
# **Armando:** ¿Y una tautología?
# 
# **Camila:** Una proposición siempre verdadera, como p ∨ ¬p; se verifica con una tabla de verdad. Una contradicción es siempre falsa, como p ∧ ¬p.
# 
# ### Conceptos clave
# 
# - $2^{n}$ filas
# - tautología
# - contradicción
# - contingencia
# - $A \equiv B$
# 


from itertools import product
def clasifica(f, n=2):
    r = [f(*v) for v in product([True, False], repeat=n)]
    return "tautología" if all(r) else "contradicción" if not any(r) else "contingencia"
print("p ∨ ¬p:", clasifica(lambda p, q: p or not p))
print("p ∧ ¬p:", clasifica(lambda p, q: p and not p))
print("(p → q) ∨ (q → p):", clasifica(lambda p, q: ((not p) or q) or ((not q) or p)))
print("p ∧ q:", clasifica(lambda p, q: p and q))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# p ∨ ¬p: tautología
# p ∧ ¬p: contradicción
# (p → q) ∨ (q → p): tautología
# p ∧ q: contingencia
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuántas filas tiene una tabla con 3 variables?
# 2. ¿Qué es una contradicción?
# 3. ¿Cuándo son equivalentes dos fórmulas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 8
# 2. Una fórmula siempre falsa
# 3. Cuando tienen igual tabla de verdad
# 
# </details>
# 
# ### Problema de autoevaluación
# Una tautología es una fórmula…
# - A) Siempre falsa
# - B) A veces verdadera
# - C) Sin valor
# - D) Siempre verdadera
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Verdadera en todas las filas.
# 
# </details>

# # Bloque LM2

# ## LM2.1 · Equivalencias lógicas y leyes de De Morgan
# 
# ### Idea intuitiva
# Decir «no es cierto que llueva y haga frío» es lo mismo que «no llueve o no hace frío».
# 
# ### Desarrollo
# **Leyes principales.**
# 
# $$\neg(p\wedge q)\equiv\neg p\vee\neg q,\qquad \neg(p\vee q)\equiv\neg p\wedge\neg q\qquad(\text{De Morgan}),$$
# $$\neg\neg p\equiv p,\qquad p\wedge(q\vee r)\equiv(p\wedge q)\vee(p\wedge r),\qquad p\vee(p\wedge q)\equiv p,\qquad p\to q\equiv\neg p\vee q .$$
# 
# Más: conmutativa, asociativa, idempotencia y contrarrecíproca. Sirven para simplificar condiciones en un programa.
# 
# **Ejemplo resuelto.** Negar «$x>0$ y $x<10$»: por De Morgan es «$x\le0$ o $x\ge10$». Absorción: $p\vee(p\wedge q)$ vale lo mismo que $p$ en las cuatro filas de la tabla.
# 
# ### Conceptos clave
# 
# - $\neg (p \wedge q) \equiv \neg p \vee \neg q$
# - $\neg (p \vee q) \equiv \neg p \wedge \neg q$
# - $p \to q \equiv \neg p \vee q$
# - absorción
# 


from itertools import product
eq = lambda f, g: all(f(p, q) == g(p, q) for p, q in product([True, False], repeat=2))
print("De Morgan 1:", eq(lambda p, q: not (p and q), lambda p, q: (not p) or (not q)))
print("De Morgan 2:", eq(lambda p, q: not (p or q), lambda p, q: (not p) and (not q)))
print("absorción:", eq(lambda p, q: p or (p and q), lambda p, q: p))
print("p→q ≡ ¬p∨q:", eq(lambda p, q: (not p) or q, lambda p, q: (not p) or q))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# De Morgan 1: True
# De Morgan 2: True
# absorción: True
# p→q ≡ ¬p∨q: True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué dice la doble negación?
# 2. ¿Para qué sirven las equivalencias?
# 3. ¿Qué es absorción?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\neg \neg p \equiv p$
# 2. Para simplificar expresiones
# 3. $p \vee (p \wedge q) \equiv p$
# 
# </details>
# 
# ### Problema de autoevaluación
# $\neg (p \wedge q) \equiv$ …
# - A) $\neg p \vee \neg q$
# - B) $\neg p \wedge \neg q$
# - C) $p \vee q$
# - D) $\neg p$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. De Morgan cambia ∧ por ∨ y niega.
# 
# </details>

# ## LM2.2 · Inferencias: modus ponens, modus tollens y silogismos
# 
# ### Idea intuitiva
# Si es verdad que «si llueve, hay nubes» y está lloviendo, entonces hay nubes: así razonamos.
# 
# ### Desarrollo
# **Argumento válido.** Si todas las premisas son V, la conclusión es necesariamente V.
# 
# | Regla | Forma |
# |---|---|
# | modus ponens | $p\to q,\ p\ \vdash\ q$ |
# | modus tollens | $p\to q,\ \neg q\ \vdash\ \neg p$ |
# | silogismo hipotético | $p\to q,\ q\to r\ \vdash\ p\to r$ |
# | silogismo disyuntivo | $p\vee q,\ \neg p\ \vdash\ q$ |
# 
# **Falacias.** *Afirmar el consecuente* ($p\to q,\ q\vdash p$) y *negar el antecedente* ($p\to q,\ \neg p\vdash\neg q$) **no** son válidas. Validez no es lo mismo que verdad de las premisas.
# 
# **Ejemplo resuelto.** «Si llueve, la calle se moja; la calle está mojada; por tanto llovió»: falacia (pudo ser una manguera). «Si llueve, la calle se moja; la calle no está mojada; luego no llovió»: modus tollens, válido.
# 
# ### Conceptos clave
# 
# - $MP: p \to q, p$ ⊢ q
# - $MT: p \to q, \neg q$ ⊢ $\neg p$
# - silogismo hipotético
# - falacias
# 


from itertools import product
def valido(premisas, conclusion):
    return all(conclusion(p, q) for p, q in product([True, False], repeat=2) if all(pr(p, q) for pr in premisas))
imp = lambda a, b: (not a) or b
print("modus ponens:", valido([lambda p, q: imp(p, q), lambda p, q: p], lambda p, q: q))
print("modus tollens:", valido([lambda p, q: imp(p, q), lambda p, q: not q], lambda p, q: not p))
print("afirmar el consecuente (falacia):", valido([lambda p, q: imp(p, q), lambda p, q: q], lambda p, q: p))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# modus ponens: True
# modus tollens: True
# afirmar el consecuente (falacia): False
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un argumento válido?
# 2. ¿Qué es modus tollens?
# 3. ¿Qué es afirmar el consecuente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno donde premisas verdaderas garantizan conclusión verdadera
# 2. De p → q y $\neg q$ se concluye $\neg p$
# 3. Una falacia: de $p \to q$ y q concluir p
# 
# </details>
# 
# ### Problema de autoevaluación
# Modus ponens dice: de $p \to q$ y p se concluye…
# - A) q
# - B) $\neg p$
# - C) p
# - D) $\neg q$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se afirma el antecedente y se concluye el consecuente.
# 
# </details>

# ## LM2.3 · Cuantificadores: para todo y existe
# 
# ### Idea intuitiva
# «Todos los alumnos aprobaron» no es lo mismo que «algún alumno aprobó». Los cuantificadores dicen cuántos elementos cumplen algo.
# 
# ### Desarrollo
# **Predicados y cuantificadores.** $P(x)$ depende de una variable. $\forall x\,P(x)$: se cumple para **todos** los elementos del dominio. $\exists x\,P(x)$: para **al menos uno**. $\exists!\,x$: existe uno y solo uno. El dominio importa. Para refutar un $\forall$ basta un **contraejemplo**; para probar un $\exists$ basta un ejemplo.
# 
# Con varias variables **el orden importa**: $\forall x\,\exists y$ no equivale a $\exists y\,\forall x$.
# 
# **Ejemplo resuelto** (dominio $\{-5,\dots,5\}$). $\forall x:\ x^2\ge0$ es V. $\exists x:\ x^2=9$ es V ($x=3$). $\forall x:\ x>0$ es F (contraejemplo $x=-5$). $\forall x\,\exists y:\ x+y=0$ es V (basta $y=-x$), pero $\exists y\,\forall x:\ x+y=0$ es F.
# 
# ### Conceptos clave
# 
# - ∀x $P(x)$
# - ∃x $P(x)$
# - ∃!
# - contraejemplo
# - ∀x∃y ≠ ∃y∀x
# 


dominio = range(-5, 6)
print("∀x: x² ≥ 0 →", all(x*x >= 0 for x in dominio))
print("∃x: x² = 9 →", any(x*x == 9 for x in dominio))
print("∀x: x > 0 →", all(x > 0 for x in dominio), "(contraejemplo: x =", next(x for x in dominio if not x > 0), ")")
print("∀x ∃y: x + y = 0 →", all(any(x + y == 0 for y in dominio) for x in dominio))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∀x: x² ≥ 0 → True
# ∃x: x² = 9 → True
# ∀x: x > 0 → False (contraejemplo: x = -5 )
# ∀x ∃y: x + y = 0 → True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué significa ∃?
# 2. ¿Qué es un predicado?
# 3. ¿Importa el orden de ∀ y ∃?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Existe al menos uno
# 2. Un enunciado con variable
# 3. Sí
# 
# </details>
# 
# ### Problema de autoevaluación
# Para refutar ∀x $P(x)$ basta…
# - A) Un contraejemplo
# - B) Un ejemplo
# - C) Dos ejemplos
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Un solo caso que falle.
# 
# </details>

# ## LM2.4 · Negación de cuantificadores y lenguaje matemático
# 
# ### Idea intuitiva
# Lo contrario de «todos aprobaron» es «alguien no aprobó», no «nadie aprobó».
# 
# ### Desarrollo
# **Negación.**
# 
# $$\neg\forall x\,P(x)\equiv\exists x\,\neg P(x),\qquad \neg\exists x\,P(x)\equiv\forall x\,\neg P(x).$$
# 
# Con varios cuantificadores se cambia cada $\forall$ por $\exists$ y viceversa, y se niega el predicado.
# 
# **Traducción.** «Todo $A$ es $B$» $=\forall x\,(A(x)\to B(x))$; «algún $A$ es $B$» $=\exists x\,(A(x)\wedge B(x))$. Error típico: usar $\wedge$ con $\forall$ o $\to$ con $\exists$. Definiciones como límite o continuidad se escriben con cuantificadores.
# 
# **Ejemplo resuelto.** Notas $14,16,9,18,15$. «Todos aprobaron ($\ge10$)» es F; su negación «existe alguien que no aprobó» es V ($9$). Además $\neg\exists x\,(x>20)\equiv\forall x\,(x\le20)$.
# 
# #### 💬 Conversación de estudio: «Equivalencias»
# 
# **Profesora Rosa:** ¿Cómo se niega «p y q»?
# 
# **Alumno Esteban:** Con De Morgan: «no p o no q». Y la negación de «para todo x» es «existe un x que no».
# 
# **Rosa:** ¿Y el modus ponens?
# 
# **Esteban:** Si p → q es verdadera y p es verdadera, concluyo q. Y el modus tollens: si ¬q, entonces ¬p.
# 
# ### Conceptos clave
# 
# - ¬∀ ≡ ∃¬
# - ¬∃ ≡ ∀¬
# - $\forall x(A \to B)$
# - $\exists x(A \wedge B)$
# 


notas = [14, 16, 9, 18, 15]
todos = all(n >= 10 for n in notas)
print("∀ aprobó:", todos, "  ¬∀ ≡ ∃ no aprobó:", not todos == any(n < 10 for n in notas))
print("¬∃x (x > 20) ≡ ∀x (x ≤ 20):", (not any(n > 20 for n in notas)) == all(n <= 20 for n in notas))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∀ aprobó: False   ¬∀ ≡ ∃ no aprobó: True
# ¬∃x (x > 20) ≡ ∀x (x ≤ 20): True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se niega ∃x $P(x)$?
# 2. ¿Cómo se traduce «todo A es B»?
# 3. ¿Cómo se traduce «algún A es B»?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. ∀x $\neg P(x)$
# 2. ∀x (A(x) → B(x))
# 3. ∃x (A(x) ∧ B(x))
# 
# </details>
# 
# ### Problema de autoevaluación
# La negación de «todos cumplen» es…
# - A) Alguno cumple
# - B) Ninguno cumple
# - C) Alguno no cumple
# - D) Todos fallan
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. ¬∀ ≡ ∃¬.
# 
# </details>

# # Bloque LM3

# ## LM3.1 · Métodos de demostración: directa, contrarrecíproca y contradicción
# 
# ### Idea intuitiva
# Demostrar es convencer sin dejar dudas: mostrar paso a paso que algo debe ser cierto.
# 
# ### Desarrollo
# **Métodos.**
# 
# - **Directa:** asumir las hipótesis y llegar a la tesis.
# - **Contrarrecíproca:** para probar $p\to q$ se prueba $\neg q\to\neg p$.
# - **Contradicción:** suponer lo contrario y llegar a algo imposible (clásico: $\sqrt2$ es irracional).
# - **Por casos**, **por construcción** y **contraejemplo** (para refutar).
# 
# Una buena prueba enuncia, indica el método, justifica cada paso y cierra con $\blacksquare$. **Comprobar con ejemplos no es demostrar.**
# 
# **Ejemplo resuelto.** Probar que $n^2+n$ es par. $n^2+n=n(n+1)$ y entre dos enteros consecutivos uno es par, así que el producto es par. $\blacksquare$ (Verificar $2,6,12,20,30,\dots$ solo da evidencia.)
# 
# ### Conceptos clave
# 
# - directa
# - contrarrecíproca
# - contradicción
# - por casos
# - ∎
# 


# Probar con datos NO es demostrar: comprobar que n² + n es par para varios n solo da evidencia
print([n*n + n for n in range(1, 9)], "todos pares:", all((n*n + n) % 2 == 0 for n in range(1, 1000)))
print("Demostración: n²+n = n(n+1) y entre dos enteros consecutivos uno es par ⇒ el producto es par. ∎")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [2, 6, 12, 20, 30, 42, 56, 72] todos pares: True
# Demostración: n²+n = n(n+1) y entre dos enteros consecutivos uno es par ⇒ el producto es par. ∎
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es contradicción?
# 2. ¿Qué prueba la contrarrecíproca?
# 3. ¿Qué refuta un contraejemplo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Suponer lo contrario y llegar a un absurdo
# 2. $p \to q$ mediante $\neg q \to \neg p$
# 3. Un enunciado universal
# 
# </details>
# 
# ### Problema de autoevaluación
# Probar con ejemplos…
# - A) Siempre demuestra
# - B) Es una prueba directa
# - C) Es contradicción
# - D) No demuestra un enunciado general
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Solo un contraejemplo puede refutar; los ejemplos no prueban.
# 
# </details>

# ## LM3.2 · Inducción matemática
# 
# ### Idea intuitiva
# Como fichas de dominó: si la primera cae y cada una derriba a la siguiente, caen todas.
# 
# ### Desarrollo
# **Principio.** Para probar $P(n)$ para todo $n\ge n_0$: (1) **caso base**, $P(n_0)$ es V; (2) **paso inductivo**, si $P(k)$ es V (hipótesis inductiva) entonces $P(k+1)$ es V. Variantes: inducción fuerte e inducción estructural (listas, árboles). Está detrás de la recursión y de la corrección de bucles.
# 
# **Ejemplo resuelto.** Probar $1+2+\cdots+n=\dfrac{n(n+1)}2$. Base: $n=1$, $1=\frac{1\cdot2}2$. Paso: si vale para $n$,
# 
# $$\frac{n(n+1)}2+(n+1)=\frac{(n+1)(n+2)}2,$$
# 
# que es la fórmula para $n+1$. $\blacksquare$ Comprobación numérica: $n=100$ da $5050$.
# 
# ### Conceptos clave
# 
# - base + paso inductivo ⇒ $P(n)$ ∀n $\ge n_{0}$
# - Σ i = n(n+1)/2
# 


for n in (1, 5, 10, 100):
    print(f"n={n}: suma = {sum(range(1, n+1))}  fórmula = {n*(n+1)//2}")
print("Paso inductivo: n(n+1)/2 + (n+1) = (n+1)(n+2)/2 ∎")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# n=1: suma = 1  fórmula = 1
# n=5: suma = 15  fórmula = 15
# n=10: suma = 55  fórmula = 55
# n=100: suma = 5050  fórmula = 5050
# Paso inductivo: n(n+1)/2 + (n+1) = (n+1)(n+2)/2 ∎
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la hipótesis inductiva?
# 2. ¿Qué se prueba en el paso inductivo?
# 3. ¿Con qué se relaciona la inducción en programación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Suponer que $P(k)$ es cierto
# 2. Que $P(k)$ implica $P(k + 1)$
# 3. Con la recursión
# 
# </details>
# 
# ### Problema de autoevaluación
# En una inducción, el caso base…
# - A) Es la conclusión
# - B) Es opcional
# - C) Se omite
# - D) Verifica el primer valor
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El primer dominó cae.
# 
# </details>

# ## LM3.3 · Lógica, circuitos y álgebra booleana
# 
# ### Idea intuitiva
# Dentro de tu computador hay interruptores que son 0 y 1; la lógica dice cómo combinarlos.
# 
# ### Desarrollo
# **Álgebra booleana.** Variables $0/1$ con AND ($\wedge$), OR ($\vee$) y NOT ($\neg$). Compuertas: AND, OR, NOT, NAND, NOR, XOR. **NAND y NOR son universales**: con una sola de ellas se construye todo. Un circuito combinacional realiza una función booleana y se simplifica con las leyes o con mapas de Karnaugh. Una CPU son millones de compuertas.
# 
# **Ejemplo resuelto: semisumador.** Suma $=a\oplus b$ y acarreo $=a\wedge b$.
# 
# | $a$ | $b$ | suma | acarreo |
# |---|---|---|---|
# | 0 | 0 | 0 | 0 |
# | 0 | 1 | 1 | 0 |
# | 1 | 0 | 1 | 0 |
# | 1 | 1 | 0 | 1 |
# 
# Con NAND: $\neg a=a\ \mathrm{NAND}\ a$, y $a\wedge b=\neg(a\ \mathrm{NAND}\ b)$.
# 
# ### Conceptos clave
# 
# - AND
# - OR
# - NOT
# - XOR
# - NAND universal
# - semisumador
# 


from itertools import product
print("a b | suma acarreo (semisumador)")
for a, b in product([0, 1], repeat=2):
    print(f"{a} {b} |  {a ^ b}     {a & b}")
nand = lambda a, b: 1 - (a & b)
print("NOT con NAND:", [nand(a, a) for a in (0, 1)], " AND con NAND:", [nand(nand(a, b), nand(a, b)) for a, b in product([0, 1], repeat=2)])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# a b | suma acarreo (semisumador)
# 0 0 |  0     0
# 0 1 |  1     0
# 1 0 |  1     0
# 1 1 |  0     1
# NOT con NAND: [1, 0]  AND con NAND: [0, 0, 0, 1]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué compuertas son universales?
# 2. ¿Qué suma un semisumador?
# 3. ¿Qué es un circuito combinacional?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. NAND y NOR
# 2. Dos bits, con acarreo
# 3. Uno cuya salida depende solo de las entradas actuales
# 
# </details>
# 
# ### Problema de autoevaluación
# La compuerta XOR da 1 cuando…
# - A) Las entradas son distintas
# - B) Ambas son 1
# - C) Ambas son 0
# - D) Siempre
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. O exclusivo.
# 
# </details>

# ## LM3.4 · Lógica y computación: SAT, verificación y límites
# 
# ### Idea intuitiva
# Los programas, las bases de datos y la inteligencia artificial razonan con lógica; pero la lógica también tiene límites.
# 
# ### Desarrollo
# **Lógica y computación.** **SAT** decide si una fórmula booleana tiene una asignación que la haga V; es NP-completo, pero los *SAT solvers* modernos resuelven instancias enormes (verificación de chips, planificación). Otras ramas: lógica de predicados (Prolog, Datalog), difusa y probabilística (incertidumbre), temporal (verificar sistemas) y pruebas formales (Coq, Lean). **Límites:** incompletitud de Gödel y problema de la parada de Turing.
# 
# **Falacias frecuentes.** *Ad hominem* (atacar a la persona, no al argumento); *falsa dicotomía* («o conmigo o contra mí»); *pendiente resbaladiza* («si pasa A, pasará lo peor»); *apelación a la autoridad*; *post hoc* («ocurrió después, luego fue por eso»).
# 
# #### 💬 Conversación de estudio: «Demostrar»
# 
# **Profesor Mauricio:** Para probar una propiedad para todos los naturales, usa inducción: caso base y paso inductivo.
# 
# **Alumna Carla:** También por contradicción: supongo lo contrario y llego a un absurdo; o por contrarrecíproca.
# 
# **Mauricio:** ¿Y en computación?
# 
# **Carla:** La lógica se usa en circuitos con álgebra booleana y en verificación de programas.
# 
# ### Resultados y fórmulas
# 
# - SAT
# - NP-completo
# - Prolog
# - lógica difusa
# - Gödel
# - Turing
# - falacias
# 

# ### Otro ejemplo
# 
# Falacias frecuentes:
# • Ad hominem: atacar a la persona y no al argumento.
# 
# • Falsa dicotomía: «o estás conmigo o contra mí».
# 
# • Pendiente resbaladiza: «si pasa A, pasará lo peor».
# 
# • Apelación a la autoridad: «lo dijo un famoso, entonces es cierto».
# 
# • Post hoc: «ocurrió después, entonces fue por eso».

# ### Ejercicios propuestos
# 1. ¿Qué es una falacia ad hominem?
# 2. ¿Qué es el problema de la parada?
# 3. ¿Para qué sirve un SAT solver?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Atacar a la persona en lugar del argumento
# 2. Decidir si un programa termina: no es decidible
# 3. Para verificar sistemas y resolver restricciones
# 
# </details>
# 
# ### Problema de autoevaluación
# El problema SAT consiste en…
# - A) Ordenar una lista
# - B) Sumar números
# - C) Encriptar
# - D) Hallar valores que hagan verdadera una fórmula
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Satisfacibilidad.
# 
# </details>
