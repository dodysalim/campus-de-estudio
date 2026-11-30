#!/usr/bin/env python
# coding: utf-8

# # Teoría de Conjuntos
# 
# Conjuntos y notación, subconjuntos, operaciones, diagramas de Venn, álgebra de conjuntos, relaciones, funciones, conteo, infinitos y aplicaciones.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **TC1**: 1. Qué es un conjunto y cómo se escribe; 2. Pertenencia, subconjuntos y conjunto vacío; 3. Unión e intersección; 4. Diferencia, complemento y diferencia simétrica; 5. Diagramas de Venn y problemas con conjuntos
# - **TC2**: 1. Leyes del álgebra de conjuntos y De Morgan; 2. Producto cartesiano y relaciones; 3. Funciones como conjuntos: inyectiva, sobreyectiva y biyectiva; 4. Cardinalidad, conjunto potencia y conteo
# - **TC3**: 1. Relaciones de equivalencia y particiones; 2. Conjuntos infinitos: numerables y no numerables; 3. Conjuntos en la práctica: Python, SQL, probabilidad y datos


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


# # Bloque TC1

# ## TC1.1 · Qué es un conjunto y cómo se escribe
# 
# ### Idea intuitiva
# Un conjunto es una bolsa de cosas distintas: las frutas de tu canasta, los números pares, los alumnos de tu curso. Lo importante es saber qué está dentro y qué no.
# 
# ### Desarrollo
# **Definición.** Un **conjunto** es una colección bien definida de objetos llamados **elementos**. No importa el orden ni las repeticiones: $\{1,2,3\}=\{3,2,1,1\}$.
# 
# **Notación.** Por extensión $A=\{1,2,3\}$; por comprensión $A=\{x\mid x\in\mathbb Z,\ 1\le x\le3\}$ («$x$ tal que…»). Mayúsculas para conjuntos, minúsculas para elementos. Conjuntos numéricos: $\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R$. El **universal** $U$ contiene todo lo que se considera.
# 
# **Ejemplo resuelto.** $A=\{1,2,3,3,2\}$ equivale a $\{1,2,3\}$ y tiene tamaño $3$. Los pares hasta $10$: $\{x\mid x\ \text{par},\ 1\le x\le10\}=\{2,4,6,8,10\}$.
# 
# ### Conceptos clave
# 
# - A = {a, b, c}
# - A = {x | propiedad}
# - ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ
# - U (universal)
# 


A = {1, 2, 3, 3, 2}
print("A =", A, "→ los repetidos no cuentan; tamaño =", len(A))
pares = {x for x in range(1, 11) if x % 2 == 0}
print("pares hasta 10:", sorted(pares))
print("¿{1,2,3} == {3,2,1}?", {1,2,3} == {3,2,1}, "(el orden no importa)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A = {1, 2, 3} → los repetidos no cuentan; tamaño = 3
# pares hasta 10: [2, 4, 6, 8, 10]
# ¿{1,2,3} == {3,2,1}? True (el orden no importa)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se escribe el conjunto de pares hasta 6?
# 2. ¿Qué significa U?
# 3. ¿ℤ qué conjunto es?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. {2, 4, 6}
# 2. El conjunto universal
# 3. Los enteros
# 
# </details>
# 
# ### Problema de autoevaluación
# En un conjunto…
# - A) Solo hay números
# - B) Importa el orden
# - C) No importa el orden ni las repeticiones
# - D) Se repiten elementos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cada elemento cuenta una sola vez y sin orden.
# 
# </details>

# ## TC1.2 · Pertenencia, subconjuntos y conjunto vacío
# 
# ### Idea intuitiva
# Si tu canasta tiene manzanas y peras, una manzana pertenece a la canasta. Y las manzanas solas forman una canasta más pequeña dentro de la grande: un subconjunto.
# 
# ### Desarrollo
# **Pertenencia y contención.** $x\in A$: «$x$ pertenece a $A$»; $x\notin A$: no. $A\subseteq B$ si todo elemento de $A$ está en $B$; es *propio* ($A\subset B$) si además $A\ne B$. El **vacío** $\varnothing$ no tiene elementos y está contenido en todo conjunto. Igualdad: $A=B\iff A\subseteq B$ y $B\subseteq A$.
# 
# $$\begin{gathered}|\mathcal P(A)|=2^{n} \\ (\text{un conjunto de }n\text{ elementos tiene }2^n\text{ subconjuntos}).\end{gathered}$$
# 
# No confundir $\in$ (elemento de) con $\subseteq$ (subconjunto de).
# 
# **Ejemplo resuelto.** $A=\{1,2,3\}$ tiene $8=2^3$ subconjuntos: $\varnothing,\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}$. Se cumple $\{1,2\}\subseteq A$, $\varnothing\subseteq A$ y $2\in A$.
# 
# ### Conceptos clave
# 
# - $x \in A$
# - $A \subseteq B$
# - ∅ $\subseteq A$
# - $A = B$ ⇔ $A \subseteq B$ y $B \subseteq A$
# - |P(A)| $= 2^{n}$
# 


from itertools import combinations
A = {1, 2, 3}
subs = [set(c) for r in range(len(A)+1) for c in combinations(sorted(A), r)]
print("subconjuntos de A:", subs)
print("cantidad:", len(subs), "= 2^3 =", 2**3)
print("¿{1,2} ⊆ A?", {1,2} <= A, "  ¿∅ ⊆ A?", set() <= A, "  ¿2 ∈ A?", 2 in A)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# subconjuntos de A: [set(), {1}, {2}, {3}, {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}]
# cantidad: 8 = 2^3 = 8
# ¿{1,2} ⊆ A? True   ¿∅ ⊆ A? True   ¿2 ∈ A? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuántos subconjuntos tiene un conjunto de 4 elementos?
# 2. ¿Qué es un subconjunto propio?
# 3. ¿{1} ∈ {1, 2}?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 16
# 2. Un subconjunto distinto del conjunto total
# 3. No, 1 ∈ {1, 2} pero {1} ⊆ {1, 2}
# 
# </details>
# 
# ### Problema de autoevaluación
# El conjunto vacío es…
# - A) Un elemento
# - B) Subconjunto de todo conjunto
# - C) Infinito
# - D) Igual a {0}
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. No tiene elementos que falten en otro conjunto.
# 
# </details>

# ## TC1.3 · Unión e intersección
# 
# ### Idea intuitiva
# Unir dos canastas es juntar todo lo que hay en ambas. Intersectarlas es mirar solo lo que tienen en común.
# 
# ### Desarrollo
# **Definiciones.**
# 
# $$A\cup B=\{x\mid x\in A\ \text{o}\ x\in B\},\qquad A\cap B=\{x\mid x\in A\ \text{y}\ x\in B\}.$$
# 
# Si $A\cap B=\varnothing$ los conjuntos son **disjuntos**. Propiedades: conmutativa, asociativa, idempotente ($A\cup A=A$), identidad ($A\cup\varnothing=A$, $A\cap U=A$) y distributiva: $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$.
# 
# **Ejemplo resuelto.** $A=\{1,2,3,4\}$, $B=\{3,4,5,6\}$: $A\cup B=\{1,2,3,4,5,6\}$ y $A\cap B=\{3,4\}$. $\{1,2\}$ y $\{7,8\}$ son disjuntos.
# 
# ### Conceptos clave
# 
# - $A \cup B (o)$
# - $A \cap B (y)$
# - disjuntos: A ∩ B = ∅
# 


A = {1, 2, 3, 4}; B = {3, 4, 5, 6}
print("A ∪ B =", sorted(A | B))
print("A ∩ B =", sorted(A & B))
print("¿{1,2} y {7,8} son disjuntos?", {1,2}.isdisjoint({7,8}))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A ∪ B = [1, 2, 3, 4, 5, 6]
# A ∩ B = [3, 4]
# ¿{1,2} y {7,8} son disjuntos? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la unión?
# 2. ¿Cuándo son disjuntos?
# 3. ¿A ∪ ∅ =?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Todos los elementos de A o de B
# 2. Cuando su intersección es vacía
# 3. A
# 
# </details>
# 
# ### Problema de autoevaluación
# $A \cap B$ contiene…
# - A) Todos los elementos
# - B) Los de A que no están en B
# - C) Ninguno siempre
# - D) Los elementos comunes
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Los que están en A y en B a la vez.
# 
# </details>

# ## TC1.4 · Diferencia, complemento y diferencia simétrica
# 
# ### Idea intuitiva
# La diferencia es lo que tengo yo y tú no. El complemento es todo lo que falta respecto al universo.
# 
# ### Desarrollo
# **Definiciones.**
# 
# $$A-B=\{x\mid x\in A,\ x\notin B\},\qquad A'=U-A,\qquad A\,\triangle\,B=(A-B)\cup(B-A)=(A\cup B)-(A\cap B).$$
# 
# Relaciones útiles: $A-B=A\cap B'$, $(A')'=A$, $A\cup A'=U$, $A\cap A'=\varnothing$. La diferencia simétrica reúne los elementos que están en uno solo de los dos.
# 
# **Ejemplo resuelto.** $U=\{1,\dots,10\}$, $A=\{1,2,3,4,5\}$, $B=\{4,5,6,7\}$: $A-B=\{1,2,3\}$; $A'=\{6,7,8,9,10\}$; $A\triangle B=\{1,2,3,6,7\}$. Comprobación: $A\cap B'=\{1,2,3\}=A-B$.
# 
# ### Conceptos clave
# 
# - $A - B = A \cap B'$
# - $A' = U - A$
# - $A \Delta B = (A \cup B) - (A \cap B)$
# 


U = set(range(1, 11)); A = {1, 2, 3, 4, 5}; B = {4, 5, 6, 7}
print("A − B =", sorted(A - B))
print("complemento de A =", sorted(U - A))
print("A Δ B =", sorted(A ^ B))
print("A − B == A ∩ B′ ?", (A - B) == (A & (U - B)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A − B = [1, 2, 3]
# complemento de A = [6, 7, 8, 9, 10]
# A Δ B = [1, 2, 3, 6, 7]
# A − B == A ∩ B′ ? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el complemento?
# 2. ¿Qué es $A \Delta$ B?
# 3. ¿(A′)′ =?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Los elementos del universo que no están en A
# 2. Los elementos que están en exactamente uno de los dos
# 3. A
# 
# </details>
# 
# ### Problema de autoevaluación
# A − B son los elementos…
# - A) De ambos
# - B) De B
# - C) De A que no están en B
# - D) Comunes
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se quitan de A los que están en B.
# 
# </details>

# ## TC1.5 · Diagramas de Venn y problemas con conjuntos
# 
# ### Idea intuitiva
# Un dibujo con círculos ayuda a contar: cuántos estudian inglés, cuántos programación y cuántos ambos.
# 
# ### Desarrollo
# **Diagramas de Venn.** Representan conjuntos como regiones dentro del rectángulo universal. Para contar se empieza por la intersección y se completa hacia afuera, verificando que las regiones sumen el total.
# 
# $$|A\cup B|=|A|+|B|-|A\cap B|,$$
# $$|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|.$$
# 
# **Ejemplo resuelto.** De $40$ personas, $25$ estudian inglés, $18$ programación y $8$ ambas. Solo inglés: $25-8=17$; solo programación: $18-8=10$; ambas: $8$. Unión: $25+18-8=35$, así que no estudian ninguna $40-35=5$.
# 
# #### 💬 Conversación de estudio: «Contar con conjuntos»
# 
# **Profesora Ana:** En un curso de 40 alumnos, 25 estudian inglés y 18 francés; 8 estudian ambos. ¿Cuántos estudian al menos uno?
# 
# **Alumno Luis:** Unión: 25 + 18 − 8 = 35.
# 
# **Ana:** ¿Y ninguno?
# 
# **Luis:** 40 − 35 = 5. Con un diagrama de Venn lo veo mejor: la intersección tiene 8, solo inglés 17 y solo francés 10.
# 
# **Ana:** Y A − B, ¿qué es?
# 
# **Luis:** Lo que está en A y no en B: la diferencia.
# 
# ### Conceptos clave
# 
# - |A∪B| = |A| + |B| $- |A \cap B|$
# - inclusión–exclusión
# 


total, ingles, prog, ambos = 40, 25, 18, 8
solo_ingles = ingles - ambos; solo_prog = prog - ambos
ninguno = total - (solo_ingles + solo_prog + ambos)
print("solo inglés:", solo_ingles, " solo programación:", solo_prog, " ambos:", ambos, " ninguno:", ninguno)
print("|A ∪ B| =", ingles + prog - ambos)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# solo inglés: 17  solo programación: 10  ambos: 8  ninguno: 5
# |A ∪ B| = 35
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Por qué se resta la intersección?
# 2. ¿Por dónde se empieza en un problema?
# 3. ¿Qué es el rectángulo del diagrama?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Porque se contó dos veces
# 2. Por la intersección de todos
# 3. El universo
# 
# </details>
# 
# ### Problema de autoevaluación
# Para contar |A ∪ B| se hace…
# - A) |A| × |B|
# - B) |A| + |B|
# - C) |A| + |B| − |A ∩ B|
# - D) |A| − |B|
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se resta lo contado dos veces.
# 
# </details>

# # Bloque TC2

# ## TC2.1 · Leyes del álgebra de conjuntos y De Morgan
# 
# ### Idea intuitiva
# Igual que en aritmética hay reglas para operar, con conjuntos también: por ejemplo, lo que NO es «A o B» es «no A y no B».
# 
# ### Desarrollo
# **Leyes.** Conmutativa, asociativa, distributiva, identidad, complemento, idempotente y **absorción** ($A\cup(A\cap B)=A$). Leyes de **De Morgan**:
# 
# $$(A\cup B)'=A'\cap B',\qquad (A\cap B)'=A'\cup B'.$$
# 
# **Cómo demostrar.** (1) Doble contenido: si $x$ está en el lado izquierdo entonces está en el derecho, y al revés; (2) diagrama de Venn; (3) tabla de pertenencia.
# 
# **Ejemplo resuelto.** $U=\{1,\dots,10\}$, $A=\{1,2,3,4\}$, $B=\{3,4,5,6\}$: $(A\cup B)'=\{7,8,9,10\}=A'\cap B'$ y $(A\cap B)'=\{1,2,5,6,7,8,9,10\}=A'\cup B'$. Absorción: $A\cup(A\cap B)=A\cup\{3,4\}=A$.
# 
# ### Conceptos clave
# 
# - $(A \cup B)' = A' \cap B'$
# - $(A \cap B)' = A' \cup B'$
# - absorción
# 


U = set(range(1, 11)); A = {1,2,3,4}; B = {3,4,5,6}
print("(A∪B)′ =", sorted(U-(A|B)), "  A′∩B′ =", sorted((U-A)&(U-B)))
print("(A∩B)′ =", sorted(U-(A&B)), "  A′∪B′ =", sorted((U-A)|(U-B)))
print("absorción A ∪ (A ∩ B) == A ?", (A | (A & B)) == A)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (A∪B)′ = [7, 8, 9, 10]   A′∩B′ = [7, 8, 9, 10]
# (A∩B)′ = [1, 2, 5, 6, 7, 8, 9, 10]   A′∪B′ = [1, 2, 5, 6, 7, 8, 9, 10]
# absorción A ∪ (A ∩ B) == A ? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué dice la ley de absorción?
# 2. ¿Cómo se prueba A = B?
# 3. ¿Qué es una tabla de pertenencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $A \cup (A \cap B) = A$
# 2. Mostrando $A \subseteq B$ y $B \subseteq A$
# 3. Una tabla que revisa cada región con 1 o 0
# 
# </details>
# 
# ### Problema de autoevaluación
# (A ∪ B)′ es igual a…
# - A) $A' \cup B'$
# - B) $A \cap B$
# - C) U
# - D) $A' \cap B'$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. De Morgan: el complemento de una unión es la intersección de complementos.
# 
# </details>

# ## TC2.2 · Producto cartesiano y relaciones
# 
# ### Idea intuitiva
# Si tienes 3 camisas y 2 pantalones, hay 6 conjuntos posibles de ropa. Eso es un producto cartesiano.
# 
# ### Desarrollo
# **Producto cartesiano.** Un **par ordenado** $(a,b)$ distingue el orden. $A\times B=\{(a,b)\mid a\in A,\ b\in B\}$ y $|A\times B|=|A|\cdot|B|$. Una **relación** de $A$ en $B$ es cualquier subconjunto de $A\times B$ (con dominio, imagen e inversa).
# 
# **Propiedades de una relación en $A$.** Reflexiva ($aRa$), simétrica ($aRb\Rightarrow bRa$), antisimétrica y transitiva ($aRb$, $bRc\Rightarrow aRc$).
# 
# **Ejemplo resuelto.** $3$ camisas y $2$ pantalones dan $3\cdot2=6$ combinaciones. La relación «menor que» en $\{1,2,3,4\}$ es $\{(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)\}$: transitiva pero no simétrica ni reflexiva.
# 
# ### Conceptos clave
# 
# - $A \times B$
# - $|A \times B| = |A| \cdot |B|$
# - $R \subseteq A \times B$
# - reflexiva, simétrica, transitiva
# 


from itertools import product
A = {"camisa roja", "camisa azul", "camisa blanca"}; B = {"jean", "negro"}
print("combinaciones:", len(list(product(A, B))))
R = {(a, b) for a in range(1, 5) for b in range(1, 5) if a < b}
print("relación «menor que»:", sorted(R))
print("¿simétrica?", all((b, a) in R for a, b in R), " ¿transitiva?", all((a, d) in R for a, b in R for c, d in R if b == c))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# combinaciones: 6
# relación «menor que»: [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
# ¿simétrica? False  ¿transitiva? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un par ordenado?
# 2. ¿Qué es una relación?
# 3. ¿Qué es reflexiva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una pareja donde importa el orden
# 2. Un subconjunto de un producto cartesiano
# 3. Todo elemento se relaciona consigo mismo
# 
# </details>
# 
# ### Problema de autoevaluación
# |A × B| es igual a…
# - A) |A| · |B|
# - B) |A| + |B|
# - C) |A| − |B|
# - D) |A ∩ B|
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cada elemento de A se empareja con cada uno de B.
# 
# </details>

# ## TC2.3 · Funciones como conjuntos: inyectiva, sobreyectiva y biyectiva
# 
# ### Idea intuitiva
# Una función es una regla que a cada entrada le asigna una sola salida, como cada estudiante con un solo número de cédula.
# 
# ### Desarrollo
# **Funciones.** Una función $f:A\to B$ asigna a cada $a\in A$ exactamente una imagen en $B$.
# 
# - **Inyectiva:** elementos distintos tienen imágenes distintas.
# - **Sobreyectiva:** toda salida de $B$ es imagen de algún elemento.
# - **Biyectiva:** ambas; entonces tiene función inversa.
# 
# Composición: $(g\circ f)(x)=g(f(x))$. Imagen directa $f(S)$ e imagen inversa $f^{-1}(T)$.
# 
# **Ejemplo resuelto.** $f=\{1\mapsto a,\ 2\mapsto b,\ 3\mapsto c\}$ de $\{1,2,3\}$ a $\{a,b,c\}$ es biyectiva. En cambio $g=\{1\mapsto a,\ 2\mapsto a,\ 3\mapsto b\}$ no es inyectiva ($g(1)=g(2)$) ni sobreyectiva ($c$ no se alcanza).
# 
# ### Conceptos clave
# 
# - $f: A \to B$
# - inyectiva
# - sobreyectiva
# - biyectiva
# - g∘f
# 


A = {1, 2, 3}; B = {"a", "b", "c"}
f = {1: "a", 2: "b", 3: "c"}
inyectiva = len(set(f.values())) == len(f)
sobre = set(f.values()) == B
print("inyectiva:", inyectiva, " sobreyectiva:", sobre, " biyectiva:", inyectiva and sobre)
g = {1: "a", 2: "a", 3: "b"}
print("g inyectiva:", len(set(g.values())) == len(g), " sobreyectiva:", set(g.values()) == B)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# inyectiva: True  sobreyectiva: True  biyectiva: True
# g inyectiva: False  sobreyectiva: False
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es inyectiva?
# 2. ¿Qué es sobreyectiva?
# 3. ¿Qué tiene una biyección?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Elementos distintos dan imágenes distintas
# 2. Todo elemento de B es imagen de alguno de A
# 3. Función inversa
# 
# </details>
# 
# ### Problema de autoevaluación
# Una función biyectiva es…
# - A) Inyectiva y sobreyectiva
# - B) Solo inyectiva
# - C) Solo sobreyectiva
# - D) Constante
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Emparejamiento perfecto, con inversa.
# 
# </details>

# ## TC2.4 · Cardinalidad, conjunto potencia y conteo
# 
# ### Idea intuitiva
# Contar elementos de un conjunto es medir su tamaño. El conjunto potencia es la colección de todos sus subconjuntos.
# 
# ### Desarrollo
# **Conteo.** $|A|$ es el número de elementos; $|\mathcal P(A)|=2^n$. Principio de la **suma** (casos disjuntos se suman) y del **producto** (pasos independientes se multiplican).
# 
# $$P(n,r)=\frac{n!}{(n-r)!},\qquad \binom nr=\frac{n!}{r!\,(n-r)!}.$$
# 
# **Palomar:** si se reparten más de $n$ objetos en $n$ cajas, alguna caja recibe al menos dos.
# 
# **Ejemplo resuelto.** Un conjunto de $5$ elementos tiene $2^5=32$ subconjuntos. Elegir $3$ de $10$ sin orden: $\binom{10}3=120$; con orden: $10\cdot9\cdot8=720$. Ordenar $5$ personas en fila: $5!=120$. Con $13$ personas y $12$ meses, al menos dos cumplen en el mismo mes.
# 
# #### 💬 Conversación de estudio: «Leyes y relaciones»
# 
# **Tutor Marco:** ¿Cómo se niega «A unión B»?
# 
# **Alumna Sofía:** Con De Morgan: el complemento de A∪B es A^c ∩ B^c.
# 
# **Marco:** Muy bien. ¿Qué es el producto cartesiano A×B?
# 
# **Sofía:** Todos los pares ordenados (a, b). Una relación es un subconjunto de eso, y una función es una relación donde cada entrada tiene una sola salida.
# 
# **Marco:** ¿Y si A tiene 3 elementos?
# 
# **Sofía:** Su conjunto potencia tiene 2³ = 8 subconjuntos.
# 
# ### Conceptos clave
# 
# - |P(A)| $= 2^{n}$
# - C(n,r) = n!/(r!(n−r)!)
# - principio del palomar
# 


from math import comb, perm, factorial
print("|P(A)| con 5 elementos:", 2**5)
print("elegir 3 de 10 sin orden:", comb(10, 3), "  con orden:", perm(10, 3))
print("ordenar 5 personas en fila:", factorial(5))
print("palomar: 13 personas, 12 meses → seguro hay un mes con", -(-13 // 12), "o más cumpleaños")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# |P(A)| con 5 elementos: 32
# elegir 3 de 10 sin orden: 120   con orden: 720
# ordenar 5 personas en fila: 120
# palomar: 13 personas, 12 meses → seguro hay un mes con 2 o más cumpleaños
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una combinación?
# 2. ¿Qué dice el principio del producto?
# 3. ¿Qué es una permutación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Elegir sin importar el orden
# 2. Pasos independientes se multiplican
# 3. Elegir y ordenar
# 
# </details>
# 
# ### Problema de autoevaluación
# Un conjunto de 3 elementos tiene… subconjuntos
# - A) 8
# - B) 6
# - C) 3
# - D) 9
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $2^{3} = 8$.
# 
# </details>

# # Bloque TC3

# ## TC3.1 · Relaciones de equivalencia y particiones
# 
# ### Idea intuitiva
# Agrupar alumnos por el mismo año de nacimiento: cada grupo es una clase y ninguno se mezcla.
# 
# ### Desarrollo
# **Relación de equivalencia.** Es reflexiva, simétrica y transitiva. Divide el conjunto en **clases de equivalencia** disjuntas cuya unión es todo: una **partición**. Ejemplo canónico: congruencia módulo $n$ en $\mathbb Z$, con $a\equiv b\pmod n$ si $n\mid(a-b)$; las clases son los residuos $0,1,\dots,n-1$.
# 
# Una **relación de orden** es reflexiva, antisimétrica y transitiva (por ejemplo $\le$).
# 
# **Ejemplo resuelto.** Módulo $3$ en $\{-6,\dots,9\}$: clase del $0$: $\{-6,-3,0,3,6,9\}$; del $1$: $\{-5,-2,1,4,7\}$; del $2$: $\{-4,-1,2,5,8\}$. Son disjuntas y cubren los $16$ números.
# 
# ### Conceptos clave
# 
# - reflexiva + simétrica + transitiva
# - partición
# - a $\equiv b$ (mod n)
# 


n = 3
clases = {r: [x for x in range(-6, 10) if x % n == r] for r in range(n)}
for r, c in clases.items(): print(f"clase del residuo {r}:", c)
print("¿son disjuntas y cubren todo?", sum(len(c) for c in clases.values()) == len(range(-6, 10)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# clase del residuo 0: [-6, -3, 0, 3, 6, 9]
# clase del residuo 1: [-5, -2, 1, 4, 7]
# clase del residuo 2: [-4, -1, 2, 5, 8]
# ¿son disjuntas y cubren todo? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué condiciones cumple?
# 2. ¿Qué es una partición?
# 3. ¿Qué es congruencia módulo n?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reflexiva, simétrica y transitiva
# 2. Clases disjuntas que cubren el conjunto
# 3. a $\equiv b$ si n divide a − b
# 
# </details>
# 
# ### Problema de autoevaluación
# Una relación de equivalencia produce…
# - A) Un conjunto vacío
# - B) Un orden total
# - C) Una partición en clases disjuntas
# - D) Una función
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cada elemento está en una única clase.
# 
# </details>

# ## TC3.2 · Conjuntos infinitos: numerables y no numerables
# 
# ### Idea intuitiva
# Hay infinitos más grandes que otros: los números naturales se pueden contar uno a uno; los reales, no.
# 
# ### Desarrollo
# **Cardinalidad infinita.** Dos conjuntos tienen igual cardinal si hay una biyección entre ellos. Un conjunto es **numerable** si es biyectivo con $\mathbb N$ ($\mathbb Z$ y $\mathbb Q$ lo son). $\mathbb R$ **no** es numerable (argumento diagonal de Cantor), por lo que $|\mathbb N|<|\mathbb R|$.
# 
# **Teorema de Cantor:** $|A|<|\mathcal P(A)|$ para todo conjunto, así que hay infinitos cada vez mayores. Curiosidades de los fundamentos: hipótesis del continuo y paradoja de Russell.
# 
# **Ejemplo resuelto.** La biyección $\mathbb N\to\mathbb Z$ que envía $0,1,2,3,4,\dots$ en $0,1,-1,2,-2,\dots$ (impares $n\mapsto\frac{n+1}2$, pares $n\mapsto-\frac n2$) enumera todos los enteros.
# 
# ### Conceptos clave
# 
# - ℕ ~ ℤ ~ ℚ
# - ℝ no numerable
# - |A| < |P(A)|
# - argumento diagonal
# 


# Biyección entre ℕ y ℤ: 0,1,2,3,4... → 0,1,-1,2,-2...
def nat_a_ent(n):
    return (n + 1) // 2 if n % 2 else -(n // 2)
print([nat_a_ent(n) for n in range(11)])
print("→ ℤ se puede enumerar, por tanto es numerable")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5]
# → ℤ se puede enumerar, por tanto es numerable
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es numerable?
# 2. ¿Qué dice el teorema de Cantor?
# 3. ¿ℚ es numerable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que se puede poner en correspondencia uno a uno con ℕ
# 2. |A| < |P(A)|
# 3. Sí
# 
# </details>
# 
# ### Problema de autoevaluación
# ℝ es…
# - A) Numerable
# - B) Finito
# - C) Vacío
# - D) No numerable
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. No se puede enumerar (Cantor).
# 
# </details>

# ## TC3.3 · Conjuntos en la práctica: Python, SQL, probabilidad y datos
# 
# ### Idea intuitiva
# Los conjuntos están en todas partes: filtrar clientes, unir tablas, calcular probabilidades.
# 
# ### Desarrollo
# **Conjuntos en la práctica.**
# 
# - **Programación:** `set` en Python (`|`, `&`, `-`, `^`), `HashSet` en Java.
# - **Bases de datos:** `UNION`, `INTERSECT`, `EXCEPT` y `JOIN` son operaciones de conjuntos.
# - **Probabilidad:** los sucesos son subconjuntos de $\Omega$ y $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.
# - **Datos:** cohortes, usuarios activos en dos periodos, filtros.
# - **Lógica difusa:** pertenencia con grados entre $0$ y $1$. **Álgebra booleana:** la misma estructura con $0/1$.
# 
# **Ejemplo resuelto.** Clientes de enero $\{$Ana, Luis, Eva$\}$ y de febrero $\{$Luis, Eva, Raúl$\}$. Fieles (ambos meses): $\{$Luis, Eva$\}$. Nuevos: febrero $-$ enero $=\{$Raúl$\}$. Perdidos: enero $-$ febrero $=\{$Ana$\}$.
# 
# #### 💬 Conversación de estudio: «Infinitos de distinto tamaño»
# 
# **Profesor Rafael:** ¿Hay más números naturales o pares?
# 
# **Estudiante Elena:** Parece que más naturales, pero n ↦ 2n es una biyección: tienen el mismo tamaño, ambos numerables.
# 
# **Rafael:** ¿Y los reales?
# 
# **Elena:** Cantor demostró con su argumento diagonal que no se pueden listar: son no numerables, un infinito mayor.
# 
# **Rafael:** Y una relación de equivalencia, ¿qué hace?
# 
# **Elena:** Reflexiva, simétrica y transitiva: parte el conjunto en clases, una partición.
# 
# ### Resultados y fórmulas
# 
# - Python: | & - ^
# - SQL: UNION / INTERSECT / EXCEPT
# $$\displaystyle P(A \cup B) = P(A) + P(B) - P(A \cap B)$$
# 

# ### Otro ejemplo
# 
# Ejemplo de uso:
# • Clientes enero  = {Ana, Luis, Eva}
# • Clientes febrero = {Luis, Eva, Raúl}
# • Fieles (ambos meses)  = enero ∩ febrero = {Luis, Eva}
# • Nuevos en febrero     = febrero − enero  = {Raúl}
# • Perdidos              = enero − febrero  = {Ana}

# ### Ejercicios propuestos
# 1. ¿Qué operador de Python da la diferencia?
# 2. ¿Qué es un suceso en probabilidad?
# 3. ¿Qué es UNION en SQL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. -
# 2. Un subconjunto del espacio muestral
# 3. La unión de resultados
# 
# </details>
# 
# ### Problema de autoevaluación
# En SQL, INTERSECT equivale a…
# - A) Unión
# - B) Diferencia
# - C) Producto cartesiano
# - D) Intersección de conjuntos
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Filas presentes en ambos resultados.
# 
# </details>
