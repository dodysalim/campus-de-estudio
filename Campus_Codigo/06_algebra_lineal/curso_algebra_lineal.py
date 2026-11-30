#!/usr/bin/env python
# coding: utf-8

# # Álgebra Lineal
# 
# Sistemas y Gauss, matrices, determinantes, LU, espacios vectoriales, transformaciones, mínimos cuadrados, autovalores, SVD, PCA, Markov y álgebra lineal numérica.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **AL1**: 1. Sistemas de ecuaciones lineales y eliminación de Gauss; 2. Matrices: operaciones y propiedades; 3. Inversa y determinante; 4. Factorización LU y eficiencia numérica
# - **AL2**: 1. Espacios vectoriales, independencia lineal y base; 2. Los cuatro subespacios y el teorema de rango–nulidad; 3. Transformaciones lineales y matrices; 4. Ortogonalidad, proyecciones y mínimos cuadrados
# - **AL3**: 1. Autovalores y autovectores; 2. Descomposición en valores singulares (SVD); 3. PCA desde el álgebra lineal; 4. Sistemas dinámicos, Markov y PageRank; 5. Álgebra lineal en la práctica: NumPy, dispersas y visión senior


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


# # Bloque AL1

# ## AL1.1 · Sistemas de ecuaciones lineales y eliminación de Gauss
# 
# ### Idea intuitiva
# Si 2 manzanas y 1 pera cuestan \$5, y 1 manzana con 3 peras cuestan \$5,50, ¿cuánto cuesta cada fruta? Un sistema lineal es un rompecabezas de varias pistas a la vez.
# 
# ### Desarrollo
# **Definición.** Un **sistema lineal** $A\mathbf x=\mathbf b$ con $A\in\mathbb R^{m\times n}$ tiene $0$, $1$ o infinitas soluciones. Se representa con la **matriz aumentada** $[A\,|\,\mathbf b]$.
# 
# **Eliminación de Gauss.** Se aplican *operaciones elementales de fila* (intercambiar dos filas, multiplicar una fila por $c\neq0$, sumar a una fila un múltiplo de otra) hasta obtener una forma escalonada; Gauss–Jordan llega a la forma escalonada *reducida*. Estas operaciones no cambian el conjunto de soluciones.
# 
# **Teorema (Rouché–Frobenius).** El sistema es consistente $\iff\operatorname{rango}(A)=\operatorname{rango}[A|\mathbf b]$. Si además ese rango es $n$ (número de incógnitas), la solución es única; si es menor, hay infinitas con $n-\operatorname{rango}$ parámetros libres.
# 
# **Interpretación geométrica.** En $\mathbb R^2$, cada ecuación es una recta; en $\mathbb R^3$, un plano. La solución es su intersección.
# 
# **Ejemplo resuelto.** $\begin{pmatrix}2&1\\1&3\end{pmatrix}\mathbf x=\begin{pmatrix}5\\5{,}5\end{pmatrix}$: de la segunda, $x_1=5{,}5-3x_2$; en la primera, $11-6x_2+x_2=5\Rightarrow x_2=1{,}2$ y $x_1=1{,}9$ (coincide con la salida del código).
# 
# ### Conceptos clave
# 
# - $Ax = b$
# - [A|b]
# - operaciones de fila
# - rango
# - 0, 1 o infinitas soluciones
# 


import numpy as np, sympy as sp
A = np.array([[2,1],[1,3]]); b = np.array([5,5.5])
print("solución:", np.linalg.solve(A,b))
M = sp.Matrix([[1,2,1,4],[2,4,2,8],[1,1,0,3]])
print("forma escalonada reducida:", M.rref()[0].tolist(), " rango:", M.rank())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# solución: [1.9 1.2]
# forma escalonada reducida: [[1, 0, -1, 2], [0, 1, 1, 1], [0, 0, 0, 0]]  rango: 2
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el rango?
# 2. ¿Qué operaciones de fila se permiten?
# 3. ¿Qué representa Gauss–Jordan?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El número de pivotes
# 2. Intercambiar, escalar y sumar múltiplos
# 3. La forma escalonada reducida
# 
# </details>
# 
# ### Problema de autoevaluación
# Un sistema consistente con menos pivotes que incógnitas tiene…
# - A) Ninguna solución
# - B) Infinitas soluciones
# - C) Dos soluciones
# - D) Solución única
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Quedan variables libres.
# 
# </details>

# ## AL1.2 · Matrices: operaciones y propiedades
# 
# ### Idea intuitiva
# Una matriz es una tabla de números que representa un sistema, una transformación o los datos de una empresa. Multiplicar matrices es combinar filas con columnas.
# 
# ### Desarrollo
# **Definiciones.** Suma y producto por escalar se hacen elemento a elemento. El **producto** $AB$ exige que las columnas de $A$ igualen las filas de $B$:
# 
# $$(AB)_{ij}=\sum_k a_{ik}b_{kj}.$$
# 
# **Propiedades.** Asociativo $(AB)C=A(BC)$ y distributivo $A(B+C)=AB+AC$, pero **no conmutativo**: en general $AB\neq BA$. Transpuesta: $(AB)^\top=B^\top A^\top$. Tipos: identidad $I$, diagonal, simétrica ($A=A^\top$), triangular, ortogonal ($Q^\top Q=I$). La **traza** es la suma de la diagonal.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ (intercambia columnas):
# 
# $$AB=\begin{pmatrix}2&1\\4&3\end{pmatrix},\qquad BA=\begin{pmatrix}3&4\\1&2\end{pmatrix}\ne AB .$$
# 
# **Uso.** Transformar datos, representar grafos, capas de redes neuronales y gráficos 3D.
# 
# ### Conceptos clave
# 
# - (AB)ᵢⱼ = Σ aᵢₖ bₖⱼ
# - $AB \ne BA$
# - (AB)ᵀ = BᵀAᵀ
# - QᵀQ $= I$
# - traza
# 


import numpy as np
A = np.array([[1,2],[3,4]]); B = np.array([[0,1],[1,0]])
print("AB =", (A@B).tolist(), " BA =", (B@A).tolist(), "→ no conmutativo")
print("Aᵀ =", A.T.tolist(), " traza =", np.trace(A))
print("(AB)ᵀ = BᵀAᵀ:", np.array_equal((A@B).T, B.T@A.T))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# AB = [[2, 1], [4, 3]]  BA = [[3, 4], [1, 2]] → no conmutativo
# Aᵀ = [[1, 3], [2, 4]]  traza = 5
# (AB)ᵀ = BᵀAᵀ: True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuándo se pueden multiplicar A y B?
# 2. ¿Qué es una matriz simétrica?
# 3. ¿Qué es una ortogonal?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Si columnas de A = filas de B
# 2. Aquella con A = Aᵀ
# 3. QᵀQ $= I$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Es siempre AB = BA?
# - A) Solo si son cuadradas
# - B) No
# - C) Solo con ceros
# - D) Sí
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El producto no es conmutativo.
# 
# </details>

# ## AL1.3 · Inversa y determinante
# 
# ### Idea intuitiva
# La inversa 'deshace' lo que hizo la matriz, como el botón deshacer. El determinante dice cuánto la matriz estira o encoge el área y si se puede deshacer o no.
# 
# ### Desarrollo
# **Definición.** $A$ (cuadrada) es **invertible** si existe $A^{-1}$ con $AA^{-1}=A^{-1}A=I$. Condiciones equivalentes: $\det A\neq0$; rango completo; $A\mathbf x=\mathbf b$ con solución única para todo $\mathbf b$.
# 
# **Determinante.** $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$; en general, por cofactores o eliminación. Propiedades: $\det(AB)=\det A\det B$; $\det A^\top=\det A$; intercambiar dos filas cambia el signo; $|\det A|$ es el factor de cambio de área (volumen). Inversa $2\times2$:
# 
# $$A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}4&7\\2&6\end{pmatrix}$: $\det A=24-14=10$ y $A^{-1}=\frac1{10}\begin{pmatrix}6&-7\\-2&4\end{pmatrix}=\begin{pmatrix}0{,}6&-0{,}7\\-0{,}2&0{,}4\end{pmatrix}$. Para $\begin{pmatrix}1&2\\2&4\end{pmatrix}$, $\det=0$: sus filas son proporcionales y no es invertible.
# 
# **Buena práctica.** Resolver $A\mathbf x=\mathbf b$ **sin** calcular $A^{-1}$ (es más lento y menos preciso).
# 
# ### Conceptos clave
# 
# - $AA^{-1} = I$
# - det $A \ne 0$ ⇔ invertible
# - det(AB) = det A det B
# - |det| = factor de área
# - A⁻¹ = adj(A)/det A
# 


import numpy as np
A = np.array([[4,7],[2,6]])
print("det A =", round(np.linalg.det(A),3))
Ai = np.linalg.inv(A); print("A⁻¹ =", Ai.round(3).tolist())
print("A A⁻¹ = I:", np.allclose(A@Ai, np.eye(2)))
S = np.array([[1,2],[2,4]]); print("det de una matriz singular =", round(np.linalg.det(S),10))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# det A = 10.0
# A⁻¹ = [[0.6, -0.7], [-0.2, 0.4]]
# A A⁻¹ = I: True
# det de una matriz singular = 0.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide |det A|?
# 2. ¿Cuánto es det(AB)?
# 3. ¿Se calcula la inversa para resolver $Ax = b$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El factor de cambio de área o volumen
# 2. det A por det B
# 3. No necesariamente; es más eficiente eliminar
# 
# </details>
# 
# ### Problema de autoevaluación
# Si det $A = 0$, entonces A…
# - A) Es ortogonal
# - B) Es la identidad
# - C) No es invertible
# - D) Es simétrica
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es singular.
# 
# </details>

# ## AL1.4 · Factorización LU y eficiencia numérica
# 
# ### Idea intuitiva
# Resolver muchos sistemas con la misma matriz y distintos lados derechos es como tener la receta preparada: se factoriza una vez y se reutiliza.
# 
# ### Desarrollo
# **Definición.** La **factorización LU** escribe $PA=LU$ con $L$ triangular inferior (unos en la diagonal), $U$ triangular superior y $P$ una permutación (pivoteo parcial). Resolver $A\mathbf x=\mathbf b$ se reduce a dos sustituciones:
# 
# $$L\mathbf y=P\mathbf b\ (\text{hacia adelante}),\qquad U\mathbf x=\mathbf y\ (\text{hacia atrás}).$$
# 
# **Costo.** Factorizar $\approx\frac23n^3$ operaciones; cada resolución posterior $\approx2n^2$. Si $A$ es simétrica definida positiva: **Cholesky** $A=LL^\top$ (la mitad de costo).
# 
# **Condicionamiento.** El número de condición $\kappa(A)=\|A\|\,\|A^{-1}\|$ mide cuánto se amplifican los errores: $\kappa$ grande $\Rightarrow$ sistema mal condicionado.
# 
# **Ejemplo resuelto.** Para $\begin{pmatrix}1&1\\1&1{,}0001\end{pmatrix}$, $\kappa\approx4\times10^4$: perder $4$ dígitos de precisión es normal; un cambio mínimo en $\mathbf b$ altera mucho $\mathbf x$.
# 
# #### 💬 Conversación de estudio: «Resolver sistemas sin miedo»
# 
# **Profesora Camila:** Tenemos x + y = 5 y 2x − y = 1. ¿Cómo lo resolvemos con matrices?
# 
# **Alumno Daniel:** Armo la matriz aumentada y aplico eliminación de Gauss.
# 
# **Camila:** Bien. ¿Y cuándo hay una inversa?
# 
# **Daniel:** Cuando el determinante no es cero. Si es cero, la matriz es singular.
# 
# **Camila:** ¿Y para qué la factorización LU?
# 
# **Daniel:** Para resolver muchos sistemas con la misma matriz: se factoriza una vez y se resuelve rápido. Además, en el código no se calcula la inversa explícita: se resuelve el sistema.
# 
# **Camila:** Exacto: más estable y más eficiente.
# 
# ### Conceptos clave
# 
# - $A = LU$
# - $PA = LU$
# - Cholesky A = LLᵀ
# - κ(A) $= \Vert A\Vert \Vert A^{-1}\Vert$
# - costo $(\frac{2}{3})n^{3}$
# 


import numpy as np, scipy.linalg as la
A = np.array([[2.,1,1],[4,3,3],[8,7,9]]); b = np.array([4.,10,24])
P,L,U = la.lu(A)
print("L =", L.round(2).tolist()); print("U =", U.round(2).tolist())
print("solución:", la.solve(A,b))
H = np.array([[1,1],[1,1.0001]]); print("κ(H) =", f"{np.linalg.cond(H):.1e}", "→ muy mal condicionada")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# L = [[1.0, 0.0, 0.0], [0.25, 1.0, 0.0], [0.5, 0.67, 1.0]]
# U = [[8.0, 7.0, 9.0], [0.0, -0.75, -1.25], [0.0, 0.0, -0.67]]
# solución: [1. 1. 1.]
# κ(H) = 4.0e+04 → muy mal condicionada
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué se resuelve con LU?
# 2. ¿Cuándo usar Cholesky?
# 3. ¿Qué mide κ(A)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dos sistemas triangulares
# 2. Con matrices simétricas definidas positivas
# 3. La sensibilidad a errores
# 
# </details>
# 
# ### Problema de autoevaluación
# Un número de condición muy grande indica…
# - A) Un sistema muy sensible a errores
# - B) Un sistema fácil
# - C) Una matriz identidad
# - D) Rango cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Mal condicionado.
# 
# </details>

# # Bloque AL2

# ## AL2.1 · Espacios vectoriales, independencia lineal y base
# 
# ### Idea intuitiva
# Una base es el conjunto mínimo de direcciones desde el cual puedes llegar a cualquier punto: en el plano, 'este' y 'norte' bastan.
# 
# ### Desarrollo
# **Definición.** Un **espacio vectorial** es un conjunto con suma y producto por escalar que cumplen ocho axiomas ($\mathbb R^n$, polinomios, matrices, funciones). Una **combinación lineal** es $c_1\mathbf v_1+\cdots+c_k\mathbf v_k$.
# 
# - **Generador:** sus combinaciones llenan el espacio.
# - **Independencia lineal:** la única combinación que da $\mathbf 0$ es la trivial.
# - **Base:** conjunto independiente que genera; su número de elementos es la **dimensión**.
# - **Subespacio:** subconjunto no vacío cerrado bajo suma y producto por escalar (contiene a $\mathbf 0$).
# 
# **Ejemplo resuelto.** $\mathbf v_1=(1,0,2)$, $\mathbf v_2=(0,1,1)$, $\mathbf v_3=(1,1,3)$: como $\mathbf v_1+\mathbf v_2=\mathbf v_3$, son **dependientes** y la matriz que los tiene por columnas tiene rango $2$.
# 
# ### Conceptos clave
# 
# - combinación lineal
# - independencia
# - generador
# - base
# - dimensión
# - subespacio
# 


import sympy as sp
v1,v2,v3 = sp.Matrix([1,0,2]), sp.Matrix([0,1,1]), sp.Matrix([1,1,3])
M = sp.Matrix.hstack(v1,v2,v3)
print("rango =", M.rank(), "→", "independientes" if M.rank()==3 else "dependientes (v3 = v1 + v2)")
print("v1 + v2 == v3:", v1+v2 == v3)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# rango = 2 → dependientes (v3 = v1 + v2)
# v1 + v2 == v3: True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es independencia lineal?
# 2. ¿Qué es la dimensión?
# 3. ¿Qué es un subespacio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que solo la combinación trivial da cero
# 2. El número de vectores de una base
# 3. Un subconjunto cerrado bajo suma y escalares
# 
# </details>
# 
# ### Problema de autoevaluación
# Una base de $\mathbb{R} ^{3}$ tiene…
# - A) Cualquier cantidad
# - B) 2 vectores
# - C) 3 vectores independientes
# - D) 4 vectores
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Dimensión 3.
# 
# </details>

# ## AL2.2 · Los cuatro subespacios y el teorema de rango–nulidad
# 
# ### Idea intuitiva
# Una matriz tiene 'lo que puede producir' (espacio columna) y 'lo que aplasta a cero' (espacio nulo). Entre ambos explican todo sobre el sistema.
# 
# ### Desarrollo
# **Teorema (rango–nulidad).** Para $A\in\mathbb R^{m\times n}$ con rango $r$:
# 
# $$\operatorname{rango}A+\operatorname{nulidad}A=n,\qquad \dim\operatorname{Nul}A=n-r .$$
# 
# **Los cuatro subespacios.** Espacio columna $\operatorname{Col}A$ (dimensión $r$), espacio fila (dim $r$), espacio nulo $\operatorname{Nul}A$ (soluciones de $A\mathbf x=\mathbf 0$, dim $n-r$) y nulo izquierdo (dim $m-r$). El espacio fila y el nulo son **ortogonales**.
# 
# **Consecuencias.** $A\mathbf x=\mathbf b$ tiene solución $\iff\mathbf b\in\operatorname{Col}A$; la solución general es *particular + elemento del espacio nulo*.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}1&2&3\\2&4&6\\1&0&1\end{pmatrix}$: la segunda fila es el doble de la primera, rango $2$, nulidad $3-2=1$, con base del nulo $(-1,-1,1)$: $-1-2+3=0$ ✓.
# 
# ### Conceptos clave
# 
# - rango + nulidad $= n$
# - Col A
# - Nul A
# - solución = particular + nulo
# 


import sympy as sp
A = sp.Matrix([[1,2,3],[2,4,6],[1,0,1]])
print("rango:", A.rank(), " nulidad:", A.cols - A.rank())
print("base de Col A:", [list(c) for c in A.columnspace()])
print("base de Nul A:", [list(v) for v in A.nullspace()])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# rango: 2  nulidad: 1
# base de Col A: [[1, 2, 1], [2, 4, 0]]
# base de Nul A: [[-1, -1, 1]]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué enuncia rango–nulidad?
# 2. ¿Cuándo tiene solución $Ax = b$?
# 3. ¿Qué es el espacio nulo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. rango + nulidad = número de columnas
# 2. Si b está en el espacio columna
# 3. Las soluciones de $Ax = 0$
# 
# </details>
# 
# ### Problema de autoevaluación
# Si una matriz de 5 columnas tiene rango 3, su nulidad es…
# - A) 8
# - B) 3
# - C) 2
# - D) 5
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $5 - 3$.
# 
# </details>

# ## AL2.3 · Transformaciones lineales y matrices
# 
# ### Idea intuitiva
# Rotar, estirar, reflejar o proyectar una imagen son transformaciones lineales: cada una se puede guardar como una matriz.
# 
# ### Desarrollo
# **Definición.** $T:V\to W$ es **lineal** si $T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$ y $T(c\mathbf u)=cT(\mathbf u)$. Toda transformación lineal $\mathbb R^n\to\mathbb R^m$ es $T(\mathbf x)=A\mathbf x$, donde las columnas de $A$ son las imágenes de la base canónica.
# 
# **Ejemplos.** Rotación por $\theta$: $\begin{pmatrix}\cos\theta&-\operatorname{sen}\theta\\\operatorname{sen}\theta&\cos\theta\end{pmatrix}$; escalado, reflexión, proyección, cizalla. La **composición** es el producto de matrices (**el orden importa**). Cambio de base: $A'=P^{-1}AP$.
# 
# **Ejemplo resuelto.** Rotar $(1,0)$ por $90^\circ$ da $(0,1)$; estirar $y$ por $2$ da $(0,2)$. Si primero se estira y luego se rota, el resultado es distinto: $(0,1)$.
# 
# **Nota.** En gráficos se usan coordenadas homogéneas para poder representar traslaciones con matrices.
# 
# ### Conceptos clave
# 
# - T(u+v) = T(u)+T(v)
# - rotación [cos $\theta$ −sen $\theta$; sen $\theta$ cos θ]
# - composición = producto
# - $A' = P^{-1}AP$
# 


import numpy as np
th = np.radians(90)
R = np.array([[np.cos(th), -np.sin(th)],[np.sin(th), np.cos(th)]])
S = np.array([[1,0],[0,2]])
v = np.array([1,0])
print("rotar 90°:", (R@v).round(3), " luego estirar y ×2:", (S@R@v).round(3))
print("orden importa:", (R@S@v).round(3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# rotar 90°: [0. 1.]  luego estirar y ×2: [0. 2.]
# orden importa: [0. 1.]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué dos condiciones define una transformación lineal?
# 2. ¿Cómo se componen?
# 3. ¿Para qué las coordenadas homogéneas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Aditividad y homogeneidad
# 2. Multiplicando matrices
# 3. Para incluir traslaciones en gráficos
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué columnas tiene la matriz de una transformación lineal?
# - A) Los vectores originales
# - B) Ceros
# - C) Las inversas
# - D) Las imágenes de los vectores base
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. $T(e_{1}), T(e_{2})$, …
# 
# </details>

# ## AL2.4 · Ortogonalidad, proyecciones y mínimos cuadrados
# 
# ### Idea intuitiva
# Cuando un sistema no tiene solución exacta (más datos que incógnitas), buscas la 'mejor aproximación': proyectar el resultado sobre lo que sí es posible. Es la base de la regresión.
# 
# ### Desarrollo
# **Definiciones.** Vectores **ortogonales**: $\mathbf u\cdot\mathbf v=0$. Una base **ortonormal** es ortogonal y de vectores unitarios. La **proyección** de $\mathbf b$ sobre $\operatorname{Col}A$ es $\mathbf p=A(A^\top A)^{-1}A^\top\mathbf b$.
# 
# **Mínimos cuadrados.** Para $A\mathbf x=\mathbf b$ sin solución, se minimiza $\|A\mathbf x-\mathbf b\|^2$. La solución $\hat{\mathbf x}$ cumple las **ecuaciones normales**
# 
# $$A^\top A\,\hat{\mathbf x}=A^\top\mathbf b,$$
# 
# y el residuo $\mathbf b-A\hat{\mathbf x}$ es ortogonal a $\operatorname{Col}A$. Con la factorización $A=QR$ se resuelve de forma más estable. **Gram–Schmidt** construye bases ortonormales.
# 
# **Ejemplo resuelto.** Ajustar $y=a+bx$ a $(1;2{,}1),(2;3{,}9),(3;6{,}2),(4;7{,}8),(5;10{,}1)$ da $y\approx0{,}05+1{,}99x$: es la regresión lineal.
# 
# #### 💬 Conversación de estudio: «Los cuatro subespacios»
# 
# **Tutor Rodrigo:** Una matriz de 3×4 tiene rango 2. ¿Qué nulidad tiene?
# 
# **Alumna Lucía:** Por el teorema de rango–nulidad, rango + nulidad = número de columnas: 2 + nulidad = 4, así que 2.
# 
# **Rodrigo:** Perfecto. ¿Qué significa eso en la práctica?
# 
# **Lucía:** Que hay un espacio de dimensión 2 de vectores que la matriz manda a cero.
# 
# **Rodrigo:** Y si tengo más ecuaciones que incógnitas y no hay solución exacta, ¿qué hago?
# 
# **Lucía:** Mínimos cuadrados: proyecto b sobre el espacio columna, así minimizo el error. Es la base de la regresión.
# 
# ### Conceptos clave
# 
# - AᵀAx̂ = Aᵀb
# - $p = A\left(A^{\top }A\right)^{-1}A^{\top }b$
# - $A = QR$
# - residuo $\perp$ Col A
# 


import numpy as np
x = np.array([1,2,3,4,5]); y = np.array([2.1,3.9,6.2,7.8,10.1])
A = np.column_stack([np.ones_like(x), x])
xhat = np.linalg.solve(A.T@A, A.T@y)
print("recta de mínimos cuadrados: y =", xhat.round(3)[0], "+", xhat.round(3)[1], "x")
res = y - A@xhat; print("residuo ⊥ columnas:", np.allclose(A.T@res, 0))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# recta de mínimos cuadrados: y = 0.05 + 1.99 x
# residuo ⊥ columnas: True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué son las ecuaciones normales?
# 2. ¿Qué hace Gram–Schmidt?
# 3. ¿Con qué factorización se resuelve estable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. AᵀAx̂ = Aᵀb
# 2. Construye una base ortonormal
# 3. QR
# 
# </details>
# 
# ### Problema de autoevaluación
# El residuo de mínimos cuadrados es…
# - A) Cero siempre
# - B) Ortogonal al espacio columna
# - C) Igual a x
# - D) Paralelo a b
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Aᵀ(b − Ax̂) $= 0$.
# 
# </details>

# # Bloque AL3

# ## AL3.1 · Autovalores y autovectores
# 
# ### Idea intuitiva
# Casi todos los vectores cambian de dirección al aplicarles una matriz, pero algunos solo se estiran: son los autovectores, y el factor de estirado es el autovalor.
# 
# ### Desarrollo
# **Definición.** $\mathbf v\neq\mathbf 0$ es **autovector** de $A$ con **autovalor** $\lambda$ si $A\mathbf v=\lambda\mathbf v$. Los autovalores son raíces del **polinomio característico**
# 
# $$\det(A-\lambda I)=0,$$
# 
# y los autovectores resuelven $(A-\lambda I)\mathbf v=\mathbf 0$.
# 
# **Propiedades.** $\operatorname{tr}A=\sum\lambda_i$; $\det A=\prod\lambda_i$; las simétricas reales tienen autovalores reales y autovectores ortogonales. Si hay $n$ autovectores independientes, $A=PDP^{-1}$ y $A^k=PD^kP^{-1}$.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$: $\lambda^2-7\lambda+10=0\Rightarrow\lambda=5,\,2$ (traza $7$, determinante $10$ ✓). Usos: vibraciones, estabilidad, PageRank, PCA.
# 
# ### Conceptos clave
# 
# - $Av = \lambda v$
# - det(A − λI) = 0
# - $A = \mathrm{PDP}^{-1}$
# - Aᵏ $= PD^{k}P^{-1}$
# - traza $= \sum \lambda$, det $= \prod \lambda$
# 


import numpy as np
A = np.array([[4,1],[2,3]])
val, vec = np.linalg.eig(A)
print("autovalores:", np.real(val).round(3), " traza =", np.trace(A), " det =", round(np.linalg.det(A),3))
for i in range(2): print(f"A·v = λ·v: {np.allclose(A@vec[:,i], val[i]*vec[:,i])}")
P, D = vec, np.diag(val)
print("A¹⁰ =", np.real(P@np.linalg.matrix_power(D,10)@np.linalg.inv(P)).round(0).astype(int).tolist())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# autovalores: [5. 2.]  traza = 7  det = 10.0
# A·v = λ·v: True
# A·v = λ·v: True
# A¹⁰ = [[6510758, 3254867], [6509734, 3255891]]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se hallan los autovalores?
# 2. ¿Para qué sirve diagonalizar?
# 3. ¿Cómo son los autovalores de una simétrica real?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Resolviendo det(A − λI) = 0
# 2. Para calcular potencias con rapidez
# 3. Reales, con autovectores ortogonales
# 
# </details>
# 
# ### Problema de autoevaluación
# La traza de una matriz es igual a…
# - A) La suma de sus autovalores
# - B) El producto
# - C) El determinante
# - D) Cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. traza $= \sum \lambda$.
# 
# </details>

# ## AL3.2 · Descomposición en valores singulares (SVD)
# 
# ### Idea intuitiva
# La SVD descompone cualquier matriz en tres movimientos simples: girar, estirar y volver a girar. Los 'estirones' más grandes contienen casi toda la información.
# 
# ### Desarrollo
# **Teorema (SVD).** Toda matriz $A\in\mathbb R^{m\times n}$ se factoriza como
# 
# $$A=U\Sigma V^\top,$$
# 
# con $U,V$ ortogonales y $\Sigma$ diagonal con **valores singulares** $\sigma_1\ge\sigma_2\ge\cdots\ge0$, donde $\sigma_i=\sqrt{\lambda_i(A^\top A)}$. El rango es el número de $\sigma_i>0$.
# 
# **Teorema (Eckart–Young).** La mejor aproximación de rango $k$ (en norma de Frobenius y espectral) es $A_k=\sum_{i\le k}\sigma_i\mathbf u_i\mathbf v_i^\top$.
# 
# **Aplicaciones.** Compresión de imágenes, reducción de ruido, recomendadores, pseudoinversa $A^+=V\Sigma^+U^\top$, PCA y análisis semántico latente.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}3&2&2\\2&3&-2\end{pmatrix}$ tiene valores singulares $5$ y $3$.
# 
# ### Conceptos clave
# 
# - $A = U\sum V^{\top }$
# - $\sigma _{i} = \sqrt{\lambda }_{i}(A^{\top }A)$
# - mejor aproximación de rango k
# - pseudoinversa A⁺ = VΣ⁺Uᵀ
# 


import numpy as np
A = np.array([[3,2,2],[2,3,-2]])
U,S,Vt = np.linalg.svd(A)
print("valores singulares:", S.round(3))
print("reconstrucción:", np.allclose((U[:,:2]*S)@Vt[:2], A))
rng = np.random.default_rng(0); M = rng.normal(size=(50,40)) @ np.diag(np.linspace(10,0.1,40))
_, s, _ = np.linalg.svd(M)
print("energía en los 5 primeros valores singulares:", round((s[:5]**2).sum()/(s**2).sum()*100,1), "%")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# valores singulares: [5. 3.]
# reconstrucción: True
# energía en los 5 primeros valores singulares: 49.4 %
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Existe SVD para matrices rectangulares?
# 2. ¿Qué se logra con la SVD en imágenes?
# 3. ¿Qué es la pseudoinversa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sí, para cualquiera
# 2. Compresión conservando lo esencial
# 3. La generalización de la inversa para matrices no cuadradas
# 
# </details>
# 
# ### Problema de autoevaluación
# La mejor aproximación de rango k usa…
# - A) Los k mayores valores singulares
# - B) Los k menores
# - C) Cualquiera
# - D) La traza
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Eckart–Young.
# 
# </details>

# ## AL3.3 · PCA desde el álgebra lineal
# 
# ### Idea intuitiva
# PCA busca las direcciones en que los datos más varían. Matemáticamente son los autovectores de la matriz de covarianza.
# 
# ### Desarrollo
# **Método.** Sea $X\in\mathbb R^{n\times p}$ con columnas centradas. La **matriz de covarianza** $S=\dfrac{X^\top X}{n-1}$ es simétrica; sus autovectores ortogonales son las **componentes principales** y sus autovalores, las varianzas que explican. Equivalentemente, con la SVD $X=U\Sigma V^\top$, las componentes son las columnas de $V$ y la varianza vale $\sigma_i^2/(n-1)$.
# 
# **Reducción de dimensión.** Proyectar sobre las primeras $k$ componentes, $Z=XV_k$, conserva la mayor varianza posible. Hay que **estandarizar** variables con escalas distintas.
# 
# **Ejemplo.** Si dos variables están muy correlacionadas, la primera componente puede explicar casi toda la varianza ($\approx98\%$ en el ejemplo de código), y los datos se pueden resumir en una sola dimensión.
# 
# ### Conceptos clave
# 
# - S = XᵀX/(n−1)
# - autovectores de S = componentes
# - σ²/(n−1) = varianza
# - proyección Z = XV_k
# 


import numpy as np
rng = np.random.default_rng(1)
X = rng.normal(size=(200,2)) @ np.array([[3,1],[0,0.5]])
Xc = X - X.mean(0)
S = Xc.T@Xc/(len(X)-1)
val, vec = np.linalg.eigh(S)
print("varianzas:", val[::-1].round(2), " explicada por el 1.º:", round(val.max()/val.sum()*100,1), "%")
print("primera componente:", vec[:,-1].round(3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# varianzas: [8.25 0.18]  explicada por el 1.º: 97.8 %
# primera componente: [-0.954 -0.299]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Por qué estandarizar?
# 2. ¿Qué relación tiene con la SVD?
# 3. ¿Para qué sirve PCA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que las escalas no dominen
# 2. Las componentes son las columnas de V
# 3. Reducir dimensión y visualizar
# 
# </details>
# 
# ### Problema de autoevaluación
# Las componentes principales son los…
# - A) Rangos
# - B) Promedios
# - C) Autovectores de la matriz de covarianza
# - D) Residuos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ordenados por varianza.
# 
# </details>

# ## AL3.4 · Sistemas dinámicos, Markov y PageRank
# 
# ### Idea intuitiva
# Una población que cambia año a año, o un usuario que salta de página en página, se describen multiplicando por una matriz una y otra vez. El destino lo marca el autovalor dominante.
# 
# ### Desarrollo
# **Sistemas discretos.** $\mathbf x_{k+1}=A\mathbf x_k\Rightarrow\mathbf x_k=A^k\mathbf x_0$: crece si algún $|\lambda|>1$, decae si todos $|\lambda|<1$; a largo plazo domina el autovector del mayor $|\lambda|$. Para $\mathbf x'=A\mathbf x$ (continuo) es estable si $\operatorname{Re}\lambda<0$.
# 
# **Cadenas de Markov.** Con $P$ estocástica (columnas suman $1$), el estado estacionario es el autovector con $\lambda=1$: $P\boldsymbol\pi=\boldsymbol\pi$.
# 
# **PageRank.** El ranking de páginas es el estado estacionario de un «navegante aleatorio» con amortiguamiento $d\approx0{,}85$.
# 
# **Ejemplo resuelto.** $P=\begin{pmatrix}0{,}9&0{,}5\\0{,}1&0{,}5\end{pmatrix}$: $\boldsymbol\pi=(\pi_1,\pi_2)$ con $0{,}1\pi_1=0{,}5\pi_2\Rightarrow\pi_1=5\pi_2$ y $\pi_1+\pi_2=1$: $\boldsymbol\pi=\left(\frac56,\frac16\right)\approx(0{,}833;\,0{,}167)$.
# 
# ### Conceptos clave
# 
# - xₖ $= A^{k}x_{0}$
# - estado estacionario: $P\pi = \pi (\lambda = 1)$
# - PageRank
# - estable si $|\lambda | < 1$
# 


import numpy as np
P = np.array([[0.9,0.5],[0.1,0.5]])     # columnas suman 1: soleado/lluvioso
val, vec = np.linalg.eig(P)
i = np.argmax(val.real); pi = (vec[:,i]/vec[:,i].sum()).real
print("estado estacionario:", pi.round(3), " (λ =", round(val[i].real,3),")")
L = np.array([[0,1,1,0],[0,0,1,1],[1,0,0,1],[0,0,0,0]],float).T
L[:, 3] = 0.25; L = L/L.sum(0)
M = 0.85*L + 0.15/4*np.ones((4,4)); r = np.ones(4)/4
for _ in range(100): r = M@r
print("PageRank de 4 páginas:", r.round(3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# estado estacionario: [0.833 0.167]  (λ = 1.0 )
# PageRank de 4 páginas: [0.221 0.196 0.279 0.304]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuándo decae un sistema xₖ₊₁ = Axₖ?
# 2. ¿Qué es PageRank?
# 3. ¿Qué suman las columnas de una matriz estocástica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Si todos los autovalores tienen $|\lambda | < 1$
# 2. El estado estacionario de un navegante aleatorio en la red
# 3. 1
# 
# </details>
# 
# ### Problema de autoevaluación
# El estado estacionario de una cadena de Markov corresponde al autovalor…
# - A) −1
# - B) 1
# - C) 2
# - D) 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $P\pi = \pi$.
# 
# </details>

# ## AL3.5 · Álgebra lineal en la práctica: NumPy, dispersas y visión senior
# 
# ### Idea intuitiva
# En proyectos reales las matrices son enormes y casi vacías. Un senior sabe qué algoritmo y qué estructura usar para que el cálculo sea rápido y estable.
# 
# ### Desarrollo
# **Buenas prácticas numéricas.**
# 
# - No invertir matrices: resolver con `solve` o con factorizaciones.
# - Aprovechar la estructura (simétrica, banda, dispersa): `scipy.sparse` y métodos iterativos (gradiente conjugado, GMRES) con precondicionadores.
# - Vigilar el número de condición $\kappa(A)$ y la precisión (`float32` vs `float64`).
# - En mínimos cuadrados mal condicionados, preferir QR o SVD en lugar de las ecuaciones normales (que elevan al cuadrado $\kappa$).
# - Usar BLAS/LAPACK optimizados (NumPy ya lo hace) y GPU para matrices grandes; aproximaciones de bajo rango para datos masivos.
# 
# **Aplicaciones.** Aprendizaje automático (regresión, embeddings, factorización de matrices), gráficos 3D, elementos finitos, control, procesamiento de señales y criptografía.
# 
# #### 💬 Conversación de estudio: «Autovalores en acción»
# 
# **Ingeniera Valeria:** Un autovector es una dirección que la matriz solo estira o encoge: A v = λ v.
# 
# **Becario Tomás:** ¿Y eso para qué sirve?
# 
# **Valeria:** PCA: los autovectores de la matriz de covarianza son las direcciones de máxima varianza, y los autovalores dicen cuánta varianza hay en cada una.
# 
# **Tomás:** ¿Y la SVD?
# 
# **Valeria:** Descompone cualquier matriz en U Σ Vᵀ, aunque no sea cuadrada; se usa para compresión y recomendaciones. Y PageRank es el autovector dominante de una matriz de Markov.
# 
# **Tomás:** Todo sale del mismo lugar.
# 
# ### Resultados y fórmulas
# 
# - no invertir: usar solve
# - scipy.sparse
# - gradiente conjugado
# - κ(A)
# - QR / SVD
# - bajo rango
# - GPU
# 

# ### Otro ejemplo
# 
# Reglas de oro del álgebra lineal numérica:
# 1.
# 
# Resolver $Ax = b$ con solve / LU, no con inv(A)@b
# 2.
# 
# Si A es simétrica definida positiva → Cholesky
# 3.
# 
# Si A es dispersa (muchos ceros) → scipy.sparse
# 4.
# 
# Mínimos cuadrados mal condicionados → QR o SVD, no ecuaciones normales
# 5.
# 
# Revisar siempre cond(A) antes de confiar en una solución

# ### Ejercicios propuestos
# 1. ¿Qué librería maneja matrices dispersas?
# 2. ¿Cuándo preferir QR o SVD?
# 3. ¿Para qué sirven los precondicionadores?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. scipy.sparse
# 2. En mínimos cuadrados mal condicionados
# 3. Para acelerar la convergencia de métodos iterativos
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es la forma recomendada de resolver Ax = b?
# - A) Con la regla de Cramer
# - B) Calculando $A^{-1}$ siempre
# - C) Con una factorización (solve), no calculando la inversa
# - D) Con determinantes
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Más rápida y estable.
# 
# </details>
