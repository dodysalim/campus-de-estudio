#!/usr/bin/env python
# coding: utf-8

# # Investigación de Operaciones
# 
# Modelado, programación lineal y simplex, dualidad, transporte y asignación, redes, programación entera, colas, simulación, decisión y optimización avanzada.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **IO1**: 1. Qué es la investigación de operaciones y cómo modelar; 2. Solución gráfica y región factible; 3. Método simplex y dualidad
# - **IO2**: 1. Problema de transporte y asignación; 2. Caminos más cortos, flujo máximo y árbol de expansión; 3. Programación entera y binaria
# - **IO3**: 1. Teoría de colas; 2. Simulación Monte Carlo; 3. Decisión bajo incertidumbre y análisis de inventarios; 4. Optimización no lineal, heurísticas y práctica senior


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


# # Bloque IO1

# ## IO1.1 · Qué es la investigación de operaciones y cómo modelar
# 
# ### Idea intuitiva
# Tienes recursos limitados (tiempo, dinero, material) y muchas decisiones posibles. La IO usa matemática para elegir la mejor.
# 
# ### Desarrollo
# **Definición.** La investigación de operaciones (IO) es la ciencia de tomar decisiones óptimas con modelos matemáticos. Etapas: definir el problema, formular el modelo, resolver, validar e implementar.
# 
# **Elementos del modelo.** Variables de decisión, función objetivo (maximizar o minimizar) y restricciones. En **programación lineal** todo es lineal:
# 
# $$\begin{gathered}\max Z=\mathbf c^\top\mathbf x,\qquad \text{sujeto a} \\ A\mathbf x\le\mathbf b,\ \ \mathbf x\ge0 .\end{gathered}$$
# 
# Supuestos: proporcionalidad, aditividad, divisibilidad y certidumbre.
# 
# **Ejemplo resuelto.** Mesas ($x_1$, ganancia $40$) y sillas ($x_2$, $30$) con carpintería $2x_1+x_2\le100$ y pintura $x_1+2x_2\le80$. Solución: $x_1=40$, $x_2=20$, $Z=40\cdot40+30\cdot20=2200$.
# 
# ### Conceptos clave
# 
# - max $Z = c \cdot x$
# - sujeto a $A \cdot x \le b, x \ge 0$
# - variables
# - restricciones
# 


from scipy.optimize import linprog
# Mesas (x1) y sillas (x2): ganancia 40 y 30; carpintería 2x1+1x2<=100; pintura 1x1+2x2<=80
c = [-40, -30]
A = [[2,1],[1,2]]; b = [100, 80]
r = linprog(c, A_ub=A, b_ub=b, bounds=[(0,None)]*2)
print("mesas =", round(r.x[0],2), " sillas =", round(r.x[1],2), " ganancia máxima =", round(-r.fun,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# mesas = 40.0  sillas = 20.0  ganancia máxima = 2200.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué son las variables de decisión?
# 2. ¿Qué es la función objetivo?
# 3. ¿Qué significa factible?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las cantidades que se pueden elegir
# 2. Lo que se quiere maximizar o minimizar
# 3. Que cumple todas las restricciones
# 
# </details>
# 
# ### Problema de autoevaluación
# Una restricción en PL expresa…
# - A) El error
# - B) Un límite de recursos o requisito
# - C) El costo fijo
# - D) El objetivo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Acota las decisiones factibles.
# 
# </details>

# ## IO1.2 · Solución gráfica y región factible
# 
# ### Idea intuitiva
# Con dos productos, dibujas las restricciones y la mejor solución siempre está en una esquina de la zona permitida.
# 
# ### Desarrollo
# **Región factible.** Con dos variables se grafica cada restricción; la intersección de semiplanos es la región factible (convexa). **Teorema fundamental:** si el óptimo existe, está en un vértice. Se evalúa $Z$ en cada vértice o se desplaza una recta de isoutilidad.
# 
# **Casos especiales.** Solución múltiple (objetivo paralelo a una restricción), infactible (sin región), no acotada ($Z$ crece sin límite) y degenerada.
# 
# **Ejemplo resuelto** ($Z=40x+30y$). Vértices de la región: $(0,0)\to0$; $(0,40)\to1200$; $(40,20)\to2200$; $(50,0)\to2000$. El óptimo es $(40,20)$, intersección de las dos restricciones.
# 
# ### Conceptos clave
# 
# - región factible convexa
# - óptimo en un vértice
# - isoutilidad
# 


import itertools, numpy as np
# vértices de la región: 2x+y<=100, x+2y<=80, x,y>=0
res = [(2,1,100),(1,2,80),(1,0,0),(0,1,0)]
pts = []
for (a1,b1,c1),(a2,b2,c2) in itertools.combinations(res,2):
    M = np.array([[a1,b1],[a2,b2]],float)
    if abs(np.linalg.det(M))>1e-9:
        x,y = np.linalg.solve(M,[c1,c2])
        if x>=-1e-9 and y>=-1e-9 and 2*x+y<=100+1e-9 and x+2*y<=80+1e-9: pts.append((round(float(x),2),round(float(y),2)))
for p in sorted(set(pts)): print("vértice", p, "→ Z =", round(40*p[0]+30*p[1],1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# vértice (0.0, 0.0) → Z = 0.0
# vértice (0.0, 40.0) → Z = 1200.0
# vértice (40.0, 20.0) → Z = 2200.0
# vértice (50.0, 0.0) → Z = 2000.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una solución no acotada?
# 2. ¿Cómo es la región factible?
# 3. ¿Cuándo hay infactibilidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando Z puede crecer indefinidamente
# 2. Convexa
# 3. Cuando las restricciones se contradicen
# 
# </details>
# 
# ### Problema de autoevaluación
# El óptimo de un problema de PL se halla en…
# - A) El origen siempre
# - B) El centro
# - C) Un vértice de la región factible
# - D) Cualquier punto
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Teorema fundamental de la PL.
# 
# </details>

# ## IO1.3 · Método simplex y dualidad
# 
# ### Idea intuitiva
# El simplex es un algoritmo que salta de esquina en esquina, mejorando siempre, hasta que no se puede mejorar más.
# 
# ### Desarrollo
# **Simplex.** Se lleva el modelo a forma estándar con variables de **holgura**. Una solución básica factible corresponde a un vértice. En cada iteración entra la variable de mejor coeficiente y sale la que da el **cociente mínimo**, hasta que todos los costos reducidos son óptimos. Big-M y dos fases se usan con restricciones $\ge$ o $=$.
# 
# **Dualidad.** A todo problema primal le corresponde un dual, con igual valor óptimo (dualidad fuerte). Las variables duales son **precios sombra**: lo que vale una unidad adicional de cada recurso.
# 
# **Ejemplo resuelto.** Óptimo primal $2200$ con ambas restricciones saturadas (holguras $0$). Precios sombra: carpintería $\$16{,}67$ y pintura $\$6{,}67$ por hora adicional. El dual, $\min\,100y_1+80y_2$ con $2y_1+y_2\ge40$ y $y_1+2y_2\ge30$, también da $2200$.
# 
# #### 💬 Conversación de estudio: «Modelar para decidir»
# 
# **Gerente Alba:** Fabrico mesas y sillas, pero tengo horas limitadas. ¿Cómo decido cuántas hacer?
# 
# **Analista Pedro:** Definimos variables, por ejemplo x mesas y y sillas; una función objetivo, como maximizar la ganancia; y restricciones de horas y madera.
# 
# **Alba:** ¿Cómo lo resuelves?
# 
# **Pedro:** Si son dos variables, gráficamente: dibujo la región factible y el óptimo está en uno de sus vértices. Con más variables uso el método simplex.
# 
# **Alba:** ¿Y qué es la dualidad?
# 
# **Pedro:** Cada recurso tiene un precio sombra: cuánto aumentaría la ganancia por una unidad más.
# 
# ### Conceptos clave
# 
# - forma estándar
# - base
# - cociente mínimo
# - dual
# - precio sombra
# 


from scipy.optimize import linprog
c=[-40,-30]; A=[[2,1],[1,2]]; b=[100,80]
r = linprog(c, A_ub=A, b_ub=b, method="highs")
print("óptimo primal:", round(-r.fun,2), " holguras:", r.slack)
print("precios sombra (duales):", [round(float(-v),3) for v in r.ineqlin.marginals])
d = linprog(b, A_ub=[[-2,-1],[-1,-2]], b_ub=[-40,-30], method="highs")
print("óptimo dual:", round(d.fun,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# óptimo primal: 2200.0  holguras: [0. 0.]
# precios sombra (duales): [16.667, 6.667]
# óptimo dual: 2200.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Para qué sirven las variables de holgura?
# 2. ¿Qué dice la dualidad fuerte?
# 3. ¿Qué es el método Big-M?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para convertir desigualdades en igualdades
# 2. Los valores óptimos de primal y dual coinciden
# 3. Penalizar variables artificiales para iniciar el simplex
# 
# </details>
# 
# ### Problema de autoevaluación
# El precio sombra indica…
# - A) El valor de una unidad adicional de recurso
# - B) El costo fijo
# - C) El error
# - D) La holgura
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Mejora de Z por unidad de recurso.
# 
# </details>

# # Bloque IO2

# ## IO2.1 · Problema de transporte y asignación
# 
# ### Idea intuitiva
# Tienes fábricas con producción limitada y ciudades con demanda; hay que decidir cuánto enviar de cada una a cada una al menor costo.
# 
# ### Desarrollo
# **Transporte.** $m$ orígenes con oferta, $n$ destinos con demanda y costo unitario $c_{ij}$: $\min\sum\sum c_{ij}x_{ij}$. Si oferta $\ne$ demanda se añade un origen o destino ficticio. Solución inicial: esquina noroeste, costo mínimo, Vogel; optimización con MODI o *stepping stone*. **Asignación:** cada origen va a un destino (método húngaro). También existe el transbordo.
# 
# **Ejemplo resuelto.** Costos $\begin{pmatrix}8&6&10\\9&12&13\\14&9&16\end{pmatrix}$, ofertas $30,40,20$, demandas $25,35,30$: costo mínimo $840$ con envíos $(1\to2)=15$, $(1\to3)=15$, $(2\to1)=25$, $(2\to3)=15$, $(3\to2)=20$. Asignación con costos $\begin{pmatrix}9&2&7\\6&4&3\\5&8&1\end{pmatrix}$: $(1,2),(2,1),(3,3)$ con costo $2+6+1=9$.
# 
# ### Conceptos clave
# 
# - min ΣΣ cij xij
# - oferta
# - demanda
# - método húngaro
# 


import numpy as np
from scipy.optimize import linprog, linear_sum_assignment
cost = np.array([[8,6,10],[9,12,13],[14,9,16]])
oferta = [30,40,20]; demanda = [25,35,30]
Aeq=[]; beq=[]
for i in range(3):
    row=np.zeros(9); row[i*3:i*3+3]=1; Aeq.append(row); beq.append(oferta[i])
for j in range(3):
    row=np.zeros(9); row[j::3]=1; Aeq.append(row); beq.append(demanda[j])
r = linprog(cost.flatten(), A_eq=Aeq, b_eq=beq, method="highs")
print("costo mínimo de transporte:", round(r.fun,1))
print(np.round(r.x.reshape(3,3),1))
asg = np.array([[9,2,7],[6,4,3],[5,8,1]])
f,c_ = linear_sum_assignment(asg)
print("asignación óptima:", [(int(a),int(b)) for a,b in zip(f,c_)], " costo", int(asg[f,c_].sum()))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# costo mínimo de transporte: 840.0
# [[ 0. 15. 15.]
#  [25.  0. 15.]
#  [ 0. 20.  0.]]
# asignación óptima: [(0, 1), (1, 0), (2, 2)]  costo 9
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué hace el origen ficticio?
# 2. ¿Qué es la esquina noroeste?
# 3. ¿Qué es un problema balanceado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Equilibra oferta y demanda
# 2. Un método para una solución inicial
# 3. Oferta total igual a demanda total
# 
# </details>
# 
# ### Problema de autoevaluación
# El método húngaro resuelve…
# - A) El problema de asignación
# - B) El de transporte con mil nodos
# - C) El simplex
# - D) La dualidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Caso particular uno a uno.
# 
# </details>

# ## IO2.2 · Caminos más cortos, flujo máximo y árbol de expansión
# 
# ### Idea intuitiva
# Redes: ciudades y caminos, tuberías, redes de datos. Preguntas típicas: ¿cuál es la ruta más corta? ¿cuánto pasa como máximo?
# 
# ### Desarrollo
# **Grafos.** *Ruta más corta:* Dijkstra (pesos $\ge0$), Bellman–Ford. *Flujo máximo:* Ford–Fulkerson y el teorema **flujo máximo $=$ corte mínimo**. *Árbol de expansión mínima:* Kruskal, Prim. *Flujo de costo mínimo.*
# 
# **Camino crítico.** En CPM/PERT la ruta crítica es la de mayor duración y sus actividades no tienen holgura. En PERT cada actividad tiene tiempo esperado
# 
# $$t=\frac{a+4m+b}6\quad(a\text{ optimista},\ m\text{ probable},\ b\text{ pesimista}).$$
# 
# **Ejemplo resuelto.** Grafo A–B $4$, A–C $2$, B–C $1$, B–D $5$, C–D $8$, D–E $3$: ruta más corta A→E: A–C–B–D–E con distancia $2+1+5+3=11$. Árbol de expansión mínima: costo $11$. En la red con capacidades s→a $10$, s→b $5$, a→b $15$, a→t $5$, b→t $10$: flujo máximo $15$.
# 
# ### Conceptos clave
# 
# - Dijkstra
# - flujo máximo = corte mínimo
# - Kruskal/Prim
# - CPM
# - PERT $t = \frac{a + 4m + b}{6}$
# 


import networkx as nx
G = nx.Graph()
G.add_weighted_edges_from([("A","B",4),("A","C",2),("B","C",1),("B","D",5),("C","D",8),("D","E",3)])
print("ruta más corta A→E:", nx.shortest_path(G,"A","E",weight="weight"), "distancia", nx.shortest_path_length(G,"A","E",weight="weight"))
T_ = nx.minimum_spanning_tree(G)
print("árbol de expansión mínima:", sorted(T_.edges(data="weight")), "costo", T_.size(weight="weight"))
D = nx.DiGraph()
D.add_edge("s","a",capacity=10); D.add_edge("s","b",capacity=5); D.add_edge("a","b",capacity=15); D.add_edge("a","t",capacity=5); D.add_edge("b","t",capacity=10)
print("flujo máximo:", nx.maximum_flow_value(D,"s","t"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ruta más corta A→E: ['A', 'C', 'B', 'D', 'E'] distancia 11
# árbol de expansión mínima: [('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), ('D', 'E', 3)] costo 11.0
# flujo máximo: 15
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué algoritmo halla rutas más cortas?
# 2. ¿Qué dice flujo máximo = corte mínimo?
# 3. ¿Qué es la ruta crítica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dijkstra
# 2. El flujo máximo iguala la capacidad del corte más pequeño
# 3. La más larga en duración del proyecto
# 
# </details>
# 
# ### Problema de autoevaluación
# El árbol de expansión mínima conecta…
# - A) Todos los nodos con costo total mínimo
# - B) Solo dos nodos
# - C) Sin costo
# - D) Con ciclos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Sin ciclos y de menor peso.
# 
# </details>

# ## IO2.3 · Programación entera y binaria
# 
# ### Idea intuitiva
# A veces no puedes fabricar media máquina ni abrir media planta: las decisiones son enteras o sí/no.
# 
# ### Desarrollo
# **Programación entera.** Algunas o todas las variables son enteras; en la **binaria** valen $0/1$ (invertir o no, abrir o no). La **relajación lineal** da una cota. Métodos: ramificación y acotamiento (*branch & bound*), planos de corte. Modelos clásicos: mochila, cobertura, localización de instalaciones, costos fijos, turnos. Las binarias codifican lógica («si A entonces B»). Muchos problemas son NP-difíciles: se usan heurísticas y metaheurísticas.
# 
# **Ejemplo resuelto (mochila).** Valores $60,100,120$; pesos $10,20,30$; capacidad $50$. Mejor combinación: objetos 2 y 3 (peso $50$, valor $220$). Nótese que la relajación lineal da $240$ (cota superior), distinta del óptimo entero.
# 
# #### 💬 Conversación de estudio: «Redes y enteros»
# 
# **Logística Rita:** Tengo tres almacenes y cuatro tiendas. ¿Cómo reparto al menor costo?
# 
# **Analista Jaime:** Problema de transporte: oferta, demanda y costo por ruta. Si cada almacén atiende una sola tienda, es de asignación.
# 
# **Rita:** ¿Y la ruta más corta entre dos ciudades?
# 
# **Jaime:** Con Dijkstra. Para la mayor cantidad que puede pasar por una red, flujo máximo. Y si las decisiones son sí/no o enteras, como abrir una bodega, programación entera.
# 
# ### Conceptos clave
# 
# - x ∈ {0,1}
# - mochila
# - branch & bound
# - relajación lineal
# 


from scipy.optimize import milp, LinearConstraint, Bounds
import numpy as np
valor = np.array([60,100,120]); peso = np.array([10,20,30])
res = milp(c=-valor, constraints=LinearConstraint([peso], ub=50), integrality=np.ones(3), bounds=Bounds(0,1))
print("objetos elegidos:", res.x.round().astype(int), " valor =", -res.fun, " peso =", int(peso@res.x.round()))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# objetos elegidos: [0 1 1]  valor = 220.0  peso = 50
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es branch & bound?
# 2. ¿Qué es el problema de la mochila?
# 3. ¿Qué es NP-difícil?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ramificar el problema y descartar ramas con cotas
# 2. Elegir objetos de máximo valor sin pasar el peso
# 3. Un problema sin algoritmo eficiente conocido
# 
# </details>
# 
# ### Problema de autoevaluación
# En una variable binaria los valores posibles son…
# - A) Cualquier real
# - B) Solo negativos
# - C) Enteros grandes
# - D) 0 y 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Decisión de sí o no.
# 
# </details>

# # Bloque IO3

# ## IO3.1 · Teoría de colas
# 
# ### Idea intuitiva
# Filas en el banco: cuántos cajeros pongo para que nadie espere demasiado, sin pagar de más.
# 
# ### Desarrollo
# **Colas.** Elementos: tasa de llegadas $\lambda$, de servicio $\mu$, servidores $c$ y disciplina. **Modelo M/M/1**, con $\rho=\dfrac\lambda\mu<1$:
# 
# $$\begin{gathered}L=\frac{\rho}{1-\rho},\qquad L_q=\frac{\rho^2}{1-\rho} \\ W=\frac1{\mu-\lambda},\qquad W_q=\frac{\rho}{\mu-\lambda},\qquad P_0=1-\rho \\ L=\lambda W .\end{gathered}$$
# 
# M/M/c usa la fórmula de Erlang C. La decisión equilibra el costo del servicio y el de la espera (cajas, hospitales, call centers, servidores).
# 
# **Ejemplo resuelto.** $\lambda=8$/h, $\mu=10$/h: $\rho=0{,}8$; $L=4$; $L_q=3{,}2$; $W=30$ min; $W_q=24$ min. Subiendo $\mu$ a $12$, la espera en cola baja a $10$ min; con $\mu=20$, a $2$ min.
# 
# ### Conceptos clave
# 
# - $\rho = \frac{\lambda }{\mu }$
# - $L = \frac{\rho }{1 - \rho}$
# - $W = \frac{1}{\mu - \lambda}$
# - Little $L = \lambda W$
# 


lam, mu = 8, 10
rho = lam/mu
L = rho/(1-rho); Lq = rho**2/(1-rho); W = 1/(mu-lam); Wq = rho/(mu-lam)
print(f"ρ={rho:.2f}  L={L:.2f}  Lq={Lq:.2f}  W={W*60:.1f} min  Wq={Wq*60:.1f} min")
for mu2 in (12, 20): print("si μ =", mu2, "→ espera en cola:", round((lam/mu2)/(mu2-lam)*60,1), "min")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ρ=0.80  L=4.00  Lq=3.20  W=30.0 min  Wq=24.0 min
# si μ = 12 → espera en cola: 10.0 min
# si μ = 20 → espera en cola: 2.0 min
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es $\rho$?
# 2. ¿Qué dice la Ley de Little?
# 3. ¿Qué significa M/M/1?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La utilización del servidor
# 2. $L = \lambda W$
# 3. Llegadas y servicios exponenciales con un servidor
# 
# </details>
# 
# ### Problema de autoevaluación
# Un sistema M/M/1 es estable si…
# - A) $\lambda < \mu$
# - B) $\lambda > \mu$
# - C) $\lambda = 0$ siempre
# - D) $\mu = 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se atiende más rápido de lo que llegan.
# 
# </details>

# ## IO3.2 · Simulación Monte Carlo
# 
# ### Idea intuitiva
# Si un cálculo exacto es difícil, repites el experimento miles de veces con números aleatorios y observas el resultado promedio.
# 
# ### Desarrollo
# **Monte Carlo.** Se modela un sistema con aleatoriedad y se ejecuta muchas veces: generar números pseudoaleatorios, muestrear distribuciones, calcular estadísticos e intervalos de confianza. La **simulación de eventos discretos** cubre colas, inventarios y líneas. Pasos: modelar, validar, correr réplicas, analizar. El error decrece como $\dfrac1{\sqrt n}$. Aplicaciones: riesgo de proyectos, finanzas, logística. Herramientas: Python, @RISK, Arena, SimPy.
# 
# **Ejemplo resuelto.** Proyecto con tres tareas en serie con duraciones triangulares $(4,6,10)$, $(2,3,6)$, $(5,8,14)$ días. Con $100\,000$ réplicas: duración media $19{,}34$ días; $P(>20\ \text{días})=38{,}2\%$; percentil $90$: $22{,}5$ días. Planificar con la media subestimaría el riesgo.
# 
# ### Conceptos clave
# 
# - muestreo
# - réplicas
# - intervalo de confianza
# - error $\propto \frac{1}{\sqrt{n}}$
# 


import numpy as np
rng = np.random.default_rng(42)
n = 100000
# duración de un proyecto con 3 tareas en serie (triangular)
t = sum(rng.triangular(a,m,b,n) for a,m,b in [(4,6,10),(2,3,6),(5,8,14)])
print("duración media:", round(float(t.mean()),2), " P(>20 días):", round(float((t>20).mean()),3), " percentil 90:", round(float(np.percentile(t,90)),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# duración media: 19.34  P(>20 días): 0.382  percentil 90: 22.54
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Para qué sirve Monte Carlo?
# 2. ¿Qué es una réplica?
# 3. ¿Qué es validar un modelo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para estimar resultados con incertidumbre mediante muestreo
# 2. Una ejecución independiente de la simulación
# 3. Comprobar que representa al sistema real
# 
# </details>
# 
# ### Problema de autoevaluación
# El error de Monte Carlo decrece con…
# - A) $n^{2}$
# - B) Nada
# - C) El azar
# - D) $\sqrt{n}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Proporcional a $\frac{1}{\sqrt{n}}$.
# 
# </details>

# ## IO3.3 · Decisión bajo incertidumbre y análisis de inventarios
# 
# ### Idea intuitiva
# Cuando no sabes qué pasará, comparas alternativas con probabilidades o criterios según tu actitud ante el riesgo.
# 
# ### Desarrollo
# **Matriz de pagos.** Criterios: Laplace (promedio), *maximin* (pesimista), *maximax* (optimista), Hurwicz y minimax de arrepentimiento. Con probabilidades: valor esperado $VE=\sum p\cdot\text{pago}$, árboles de decisión y
# 
# $$EVPI=VE_{\text{con información perfecta}}-VE_{\text{sin información}} .$$
# 
# **Vendedor de periódicos:** el nivel óptimo $Q^*$ cumple $F(Q^*)=\dfrac{C_u}{C_u+C_o}$ ($C_u$: costo de faltar; $C_o$: costo de sobrar).
# 
# **Ejemplo resuelto.** Pagos por filas $(100,60,20)$, $(70,70,50)$, $(40,40,40)$ con $p=(0{,}3;0{,}5;0{,}2)$: $VE=64;\ 66;\ 40$. Maximin elige la fila 2; maximax, la 1. Con información perfecta $VE=0{,}3\cdot100+0{,}5\cdot70+0{,}2\cdot50=75$, así que $EVPI=75-66=9$. Newsvendor con $C_u=6$, $C_o=4$, demanda $N(100,20^2)$: $F=0{,}6$ y $Q^*=100+0{,}253\cdot20=105{,}1$.
# 
# ### Conceptos clave
# 
# - VE = Σ p·pago
# - EVPI
# - F(Q*) = Cu/(Cu+Co)
# 


import numpy as np
from scipy.stats import norm
pagos = np.array([[100,60,20],[70,70,50],[40,40,40]])   # filas: decisiones; columnas: estados
p = np.array([0.3,0.5,0.2])
print("valor esperado por decisión:", pagos@p)
print("maximin elige fila:", pagos.min(axis=1).argmax()+1, "  maximax:", pagos.max(axis=1).argmax()+1)
ev_perfecta = (pagos.max(axis=0)*p).sum(); print("EVPI =", ev_perfecta - (pagos@p).max())
Cu, Co, mu, sig = 6, 4, 100, 20
print("vendedor de periódicos Q* =", round(float(norm.ppf(Cu/(Cu+Co), mu, sig)),1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# valor esperado por decisión: [64. 66. 40.]
# maximin elige fila: 2   maximax: 1
# EVPI = 9.0
# vendedor de periódicos Q* = 105.1
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el criterio maximin?
# 2. ¿Qué es un árbol de decisión?
# 3. ¿Qué resuelve el vendedor de periódicos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Elegir la alternativa con el mejor peor resultado
# 2. Un esquema de decisiones y eventos con probabilidades
# 3. La cantidad óptima a pedir con demanda incierta
# 
# </details>
# 
# ### Problema de autoevaluación
# El EVPI mide…
# - A) La desviación
# - B) El riesgo
# - C) Lo que vale tener información perfecta
# - D) La utilidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Diferencia entre decidir con y sin información perfecta.
# 
# </details>

# ## IO3.4 · Optimización no lineal, heurísticas y práctica senior
# 
# ### Idea intuitiva
# Cuando el problema es demasiado grande o no lineal para resolverlo exacto, se busca una muy buena solución con métodos inteligentes.
# 
# ### Desarrollo
# **No lineal.** Gradiente, Newton y condiciones **KKT**; con convexidad, un óptimo local es global. **Programación dinámica:** principio de optimalidad de Bellman (recursión por etapas): rutas, inventarios, mochila. **Metaheurísticas:** recocido simulado, algoritmos genéticos, búsqueda tabú, colonia de hormigas. También programación estocástica y robusta, y optimización multiobjetivo (frente de Pareto). *Solvers:* Gurobi, CPLEX, OR-Tools, HiGHS.
# 
# **Práctica profesional.** Formular bien el problema, validar con datos reales, medir la sensibilidad y comunicar el resultado en términos de negocio.
# 
# **Ejemplo resuelto.** Minimizar $(x-3)^2+(y+1)^2+xy$: el gradiente nulo da $x=4{,}667$, $y=-3{,}333$ ($f=-7{,}33$); como $x+y=1{,}33\le4$, la restricción no está activa. Mochila por programación dinámica: $220$, igual que con enteros.
# 
# #### 💬 Conversación de estudio: «Incertidumbre»
# 
# **Directora Marcela:** En el banco hay colas largas. ¿Cuántas cajas abrimos?
# 
# **Analista Tomás:** Con teoría de colas, a partir de la tasa de llegadas y la de atención: si λ es mayor que la capacidad, la cola crece sin límite.
# 
# **Marcela:** ¿Y cuando hay demasiadas variables inciertas?
# 
# **Tomás:** Simulación Monte Carlo: repito miles de escenarios aleatorios y miro la distribución de resultados. Y para inventarios decido cuánto pedir y cuándo.
# 
# ### Conceptos clave
# 
# - KKT
# - convexidad
# - Bellman
# - recocido simulado
# - algoritmos genéticos
# - frente de Pareto
# 


from scipy.optimize import minimize
f = lambda x: (x[0]-3)**2 + (x[1]+1)**2 + x[0]*x[1]
r = minimize(f, [0,0], constraints={"type":"ineq","fun":lambda x: 4 - x[0]-x[1]})
print("mínimo con restricción x+y<=4:", [round(float(v),3) for v in r.x], " f =", round(float(r.fun),3))
# Programación dinámica: mochila 0/1
v=[60,100,120]; w=[10,20,30]; W=50
dp=[0]*(W+1)
for i in range(3):
    for cap in range(W, w[i]-1, -1): dp[cap]=max(dp[cap], dp[cap-w[i]]+v[i])
print("mochila por programación dinámica:", dp[W])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# mínimo con restricción x+y<=4: [4.667, -3.333]  f = -7.333
# mochila por programación dinámica: 220
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué garantiza la convexidad?
# 2. ¿Qué es un algoritmo genético?
# 3. ¿Qué es un frente de Pareto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que el óptimo local es global
# 2. Una metaheurística inspirada en la evolución
# 3. Soluciones no dominadas en problemas multiobjetivo
# 
# </details>
# 
# ### Problema de autoevaluación
# La programación dinámica se basa en…
# - A) La ruta crítica
# - B) El azar
# - C) El principio de optimalidad de Bellman
# - D) El gradiente
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Subproblemas óptimos forman un óptimo global.
# 
# </details>
