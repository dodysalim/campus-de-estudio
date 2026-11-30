#!/usr/bin/env python
# coding: utf-8

# # Cálculo Multivariable
# 
# Vectores, rectas y planos, derivadas parciales y gradiente, optimización con Lagrange, integrales dobles y triples, cambios de coordenadas y cálculo vectorial (Green, Stokes y Gauss).
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **CM1**: 1. Vectores en el espacio: producto punto y cruz; 2. Rectas, planos y superficies cuádricas; 3. Funciones de varias variables, límites y continuidad; 4. Derivadas parciales, gradiente y plano tangente
# - **CM2**: 1. Máximos y mínimos: puntos críticos y Hessiana; 2. Multiplicadores de Lagrange (optimización con restricciones); 3. Integrales dobles; 4. Coordenadas polares, cilíndricas y esféricas; integrales triples
# - **CM3**: 1. Campos vectoriales, divergencia y rotacional; 2. Integrales de línea y trabajo; 3. Teorema de Green y de Stokes; 4. Teorema de la divergencia (Gauss) y aplicaciones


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


# # Bloque CM1

# ## CM1.1 · Vectores en el espacio: producto punto y cruz
# 
# ### Idea intuitiva
# Un vector es una flecha: tiene tamaño y dirección, como 'camina 3 km al este y 4 al norte'. Con dos vectores puedes medir el ángulo entre ellos (punto) o hallar uno perpendicular (cruz).
# 
# ### Desarrollo
# **Definiciones.** Para $\mathbf a,\mathbf b\in\mathbb R^3$: la longitud es $\|\mathbf a\|=\sqrt{a_1^2+a_2^2+a_3^2}$.
# 
# - **Producto punto:** $\mathbf a\cdot\mathbf b=\sum a_ib_i=\|\mathbf a\|\|\mathbf b\|\cos\theta$. Es un número; vale $0$ si y solo si son perpendiculares.
# - **Proyección** de $\mathbf a$ sobre $\mathbf b$: $\dfrac{\mathbf a\cdot\mathbf b}{\|\mathbf b\|^2}\mathbf b$.
# - **Producto cruz:** $\mathbf a\times\mathbf b=\det\begin{pmatrix}\mathbf i&\mathbf j&\mathbf k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{pmatrix}$ es perpendicular a ambos (regla de la mano derecha) y $\|\mathbf a\times\mathbf b\|=\|\mathbf a\|\|\mathbf b\|\operatorname{sen}\theta$ es el área del paralelogramo.
# - **Triple escalar:** $\mathbf a\cdot(\mathbf b\times\mathbf c)$ es (con signo) el volumen del paralelepípedo.
# 
# **Ejemplo resuelto.** $\mathbf a=(1,2,3)$, $\mathbf b=(4,-1,2)$: $\mathbf a\cdot\mathbf b=4-2+6=8$; $\|\mathbf a\|=\sqrt{14}\approx3{,}742$; $\mathbf a\times\mathbf b=(2\cdot2-3\cdot(-1),\ 3\cdot4-1\cdot2,\ 1\cdot(-1)-2\cdot4)=(7,10,-9)$, y $\mathbf a\cdot(\mathbf a\times\mathbf b)=7+20-27=0$ ✓.
# 
# ### Conceptos clave
# 
# - a·b = ‖a‖‖b‖cos $\theta$
# - a × b = det[i j k; a; b]
# - ‖a × b‖ = área
# - a·(b×c) = volumen
# 


import numpy as np
a, b = np.array([1,2,3]), np.array([4,-1,2])
print("a·b =", a@b, " ‖a‖ =", round(np.linalg.norm(a),3))
ang = np.degrees(np.arccos(a@b/(np.linalg.norm(a)*np.linalg.norm(b))))
print("ángulo =", round(ang,1), "°")
c = np.cross(a,b); print("a × b =", c, " perpendicular a a:", c@a == 0, " área =", round(np.linalg.norm(c),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# a·b = 8  ‖a‖ = 3.742
# ángulo = 62.2 °
# a × b = [ 7 10 -9]  perpendicular a a: True  área = 15.166
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué da el producto cruz?
# 2. ¿Qué mide ‖a × b‖?
# 3. ¿Qué mide el triple producto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un vector perpendicular a los dos
# 2. El área del paralelogramo
# 3. El volumen del paralelepípedo
# 
# </details>
# 
# ### Problema de autoevaluación
# Si a·b = 0, los vectores son…
# - A) Iguales
# - B) Perpendiculares
# - C) Opuestos
# - D) Paralelos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. cos $90^\circ = 0$.
# 
# </details>

# ## CM1.2 · Rectas, planos y superficies cuádricas
# 
# ### Idea intuitiva
# En 3D, una recta se describe con un punto y una dirección; un plano, con un punto y una flecha perpendicular (su normal).
# 
# ### Desarrollo
# **Rectas y planos.** Una **recta** es $\mathbf r(t)=\mathbf r_0+t\mathbf v$. Un **plano** con normal $\mathbf n=(A,B,C)$ por $\mathbf r_0$ cumple $\mathbf n\cdot(\mathbf r-\mathbf r_0)=0$, es decir $Ax+By+Cz=D$. Distancia de un punto $P$ a un plano:
# 
# $$d=\frac{|\mathbf n\cdot(P-\mathbf r_0)|}{\|\mathbf n\|}.$$
# 
# El ángulo entre planos es el de sus normales.
# 
# **Cuádricas.** Esfera, elipsoide, paraboloide, hiperboloide y cono; se reconocen por sus *trazas* (cortes con planos). Las coordenadas cilíndricas $(r,\theta,z)$ y esféricas $(\rho,\varphi,\theta)$ simplifican cuerpos con simetría.
# 
# **Ejemplo resuelto.** Plano $x+2y+2z=1$ y $P=(3,4,1)$: $d=\frac{|1(3-1)+2\cdot4+2\cdot1|}{3}=\frac{12}{3}=4$. La recta $(1,0,0)+t(2,1,-1)$ en $t=1{,}5$ es $(4;\,1{,}5;\,-1{,}5)$.
# 
# ### Conceptos clave
# 
# - $r(t) = r_{0} + tv$
# - $n \cdot (r - r_{0}) = 0$
# - $d = |n \cdot \frac{(P - r_{0})|}{\Vert n\Vert }$
# - cilíndricas
# - esféricas
# 


import numpy as np
r0, n = np.array([1,0,0]), np.array([1,2,2])      # plano x + 2y + 2z = 1
P = np.array([3,4,1])
d = abs(n@(P-r0))/np.linalg.norm(n)
print("distancia del punto al plano:", round(d,3))
v = np.array([2,1,-1]); t = 1.5
print("punto de la recta en t=1.5:", r0 + t*v)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# distancia del punto al plano: 4.0
# punto de la recta en t=1.5: [ 4.   1.5 -1.5]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se describe una recta?
# 2. ¿Cuál es la distancia punto–plano?
# 3. ¿Qué es una traza?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Punto más dirección con parámetro t
# 2. $|n \cdot \frac{(P - r_{0})|}{\Vert n\Vert }$
# 3. El corte de una superficie con un plano
# 
# </details>
# 
# ### Problema de autoevaluación
# El vector normal de 2x − y $+ 3z = 7$ es…
# - A) (2, −1, 3)
# - B) (7, 0, 0)
# - C) (1, 1, 1)
# - D) (2, 1, 3)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Coeficientes de x, y, z.
# 
# </details>

# ## CM1.3 · Funciones de varias variables, límites y continuidad
# 
# ### Idea intuitiva
# La temperatura de una habitación depende de tres cosas: x, y, z. Una función de varias variables asigna un número a cada punto del espacio.
# 
# ### Desarrollo
# **Definición.** Una función $f:\mathbb R^n\to\mathbb R$ de varias variables tiene por gráfica $z=f(x,y)$ una superficie. Las **curvas de nivel** $f(x,y)=c$ forman un mapa de contorno (isobaras, isotermas).
# 
# **Límite.** $\lim_{(x,y)\to(a,b)}f(x,y)=L$ exige que $f\to L$ por **todos** los caminos. Si dos caminos dan valores distintos, el límite **no existe**. Para estudiarlos se usan trayectorias, coordenadas polares y el teorema del sándwich. $f$ es continua si el límite coincide con el valor.
# 
# **Ejemplo resuelto.** $f=\dfrac{xy}{x^2+y^2}$ en $(0,0)$: por $y=mx$, $f=\frac{m}{1+m^2}$: $0$ si $m=0$, $\frac12$ si $m=1$, $\frac25$ si $m=2$. Los valores difieren, así que el límite no existe.
# 
# ### Conceptos clave
# 
# - curvas de nivel $f = c$
# - límite por todos los caminos
# - polares: $x = r$ cos $\theta$, y $= r$ sen $\theta$
# 


import numpy as np
f = lambda x,y: x*y/(x**2+y**2)
for m in (0, 1, 2):
    t = 1e-6
    print(f"camino y = {m}x → f ≈ {f(t, m*t):.3f}")
print("distintos caminos dan distinto valor → el límite en (0,0) NO existe")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# camino y = 0x → f ≈ 0.000
# camino y = 1x → f ≈ 0.500
# camino y = 2x → f ≈ 0.400
# distintos caminos dan distinto valor → el límite en (0,0) NO existe
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué son curvas de nivel?
# 2. ¿Qué es continuidad?
# 3. ¿Qué ayuda a calcular límites?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Puntos donde f es constante
# 2. Que el límite coincida con el valor
# 3. Coordenadas polares
# 
# </details>
# 
# ### Problema de autoevaluación
# Si dos caminos dan límites distintos, entonces…
# - A) La función es continua
# - B) El límite es el promedio
# - C) El límite no existe
# - D) El límite es 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El límite debe ser único.
# 
# </details>

# ## CM1.4 · Derivadas parciales, gradiente y plano tangente
# 
# ### Idea intuitiva
# Si caminas por una montaña, la pendiente depende de hacia dónde mires. La derivada parcial es la pendiente si caminas solo hacia el este o solo hacia el norte; el gradiente apunta hacia donde sube más rápido.
# 
# ### Desarrollo
# **Definiciones.** $\dfrac{\partial f}{\partial x}$ es la derivada respecto a $x$ con $y$ fija. El **gradiente** $\nabla f=(f_x,f_y,f_z)$ apunta hacia el máximo crecimiento, su longitud es esa tasa y es perpendicular a las curvas de nivel. La **derivada direccional** es $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ (con $\mathbf u$ unitario).
# 
# $$z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)\ \ (\text{plano tangente}),\qquad \frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}\ \ (\text{cadena}),\qquad df=f_xdx+f_ydy .$$
# 
# **Ejemplo resuelto.** $f=x^2y+\operatorname{sen}(xy)$: $f_x=2xy+y\cos(xy)$, $f_y=x^2+x\cos(xy)$. En $(1,2)$: $\nabla f\approx(3{,}168;\,0{,}584)$. En la dirección $\mathbf u=(\frac35,\frac45)$: $D_{\mathbf u}f\approx0{,}6\cdot3{,}168+0{,}8\cdot0{,}584\approx2{,}368$.
# 
# #### 💬 Conversación de estudio: «Vectores en el espacio»
# 
# **Profesor Ernesto:** Tenemos a = (1, 2, 3) y b = (4, 0, −1). ¿Qué te da el producto punto?
# 
# **Alumna Paola:** 1·4 + 2·0 + 3·(−1) = 1. Un número.
# 
# **Ernesto:** Sirve para ángulos y proyecciones. ¿Y el producto cruz?
# 
# **Paola:** Un vector perpendicular a ambos, con magnitud igual al área del paralelogramo.
# 
# **Ernesto:** ¿Y el gradiente de una función de varias variables?
# 
# **Paola:** Apunta en la dirección de máximo crecimiento y es perpendicular a las curvas de nivel.
# 
# ### Conceptos clave
# 
# - ∇f = (f_x, f_y)
# - D_u $f = \nabla f \cdot u$
# - plano tangente
# - dz/dt = f_x x′ + f_y $y'$
# - df = f_x dx + f_y dy
# 


import sympy as sp
x,y = sp.symbols("x y")
f = x**2*y + sp.sin(x*y)
grad = [sp.diff(f,x), sp.diff(f,y)]
print("∇f =", grad)
pt = {x:1, y:2}
g = [float(c.subs(pt)) for c in grad]
print("∇f(1,2) =", [round(v,3) for v in g])
u = (3/5, 4/5)
print("derivada direccional hacia (3/5,4/5):", round(g[0]*u[0]+g[1]*u[1],3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∇f = [2*x*y + y*cos(x*y), x**2 + x*cos(x*y)]
# ∇f(1,2) = [3.168, 0.584]
# derivada direccional hacia (3/5,4/5): 2.368
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se calcula D_u f?
# 2. ¿A qué es perpendicular el gradiente?
# 3. ¿Qué es una derivada parcial?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. ∇f · u con u unitario
# 2. A las curvas de nivel
# 3. La derivada respecto a una variable con las demás fijas
# 
# </details>
# 
# ### Problema de autoevaluación
# El gradiente apunta hacia…
# - A) Donde f es cero
# - B) Donde f decrece
# - C) Al origen
# - D) Donde f crece más rápido
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Máximo crecimiento.
# 
# </details>

# # Bloque CM2

# ## CM2.1 · Máximos y mínimos: puntos críticos y Hessiana
# 
# ### Idea intuitiva
# Para hallar la cima o el valle de un terreno, buscas los puntos donde no sube ni baja (gradiente $= 0$) y luego ves si el terreno se curva hacia arriba o hacia abajo.
# 
# ### Desarrollo
# **Teorema (prueba de la segunda derivada).** Un **punto crítico** cumple $\nabla f=\mathbf 0$. Sea $D=f_{xx}f_{yy}-f_{xy}^2$ (determinante de la **Hessiana**):
# 
# | $D$ | $f_{xx}$ | Conclusión |
# |---|---|---|
# | $>0$ | $>0$ | mínimo local |
# | $>0$ | $<0$ | máximo local |
# | $<0$ | — | punto silla |
# | $=0$ | — | inconcluso |
# 
# En una región cerrada y acotada, los extremos absolutos se buscan comparando los puntos críticos interiores y la frontera. Es la base de la optimización y del aprendizaje automático.
# 
# **Ejemplo resuelto.** $f=x^3-3x+y^2$: $\nabla f=(3x^2-3,\ 2y)=\mathbf 0\Rightarrow(\pm1,0)$. $f_{xx}=6x$, $f_{yy}=2$, $f_{xy}=0$. En $(1,0)$: $D=12>0$ y $f_{xx}=6>0$, mínimo local $f=-2$. En $(-1,0)$: $D=-12<0$, punto silla.
# 
# ### Conceptos clave
# 
# - $\nabla f = 0$
# - D = f_xx f_yy $- f_{\mathrm{xy}}^{2}$
# - $D > 0$, f_xx > 0 → mínimo
# - D < 0 → silla
# 


import sympy as sp
x,y = sp.symbols("x y")
f = x**3 - 3*x + y**2
crit = sp.solve([sp.diff(f,x), sp.diff(f,y)], [x,y], dict=True)
for p in crit:
    D = (sp.diff(f,x,2)*sp.diff(f,y,2) - sp.diff(f,x,y)**2).subs(p)
    fxx = sp.diff(f,x,2).subs(p)
    tipo = "mínimo local" if D>0 and fxx>0 else "máximo local" if D>0 and fxx<0 else "punto silla" if D<0 else "inconcluso"
    print(p, "D =", D, "→", tipo, " f =", f.subs(p))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {x: -1, y: 0} D = -12 → punto silla  f = 2
# {x: 1, y: 0} D = 12 → mínimo local  f = -2
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se hallan los puntos críticos?
# 2. ¿Qué es la Hessiana?
# 3. ¿Dónde buscar extremos absolutos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Haciendo $\nabla f = 0$
# 2. La matriz de segundas derivadas
# 3. En puntos críticos interiores y en la frontera
# 
# </details>
# 
# ### Problema de autoevaluación
# Si D < 0 en un punto crítico, es…
# - A) Un mínimo
# - B) Un máximo
# - C) Un cero
# - D) Un punto silla
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Curvatura de signos opuestos.
# 
# </details>

# ## CM2.2 · Multiplicadores de Lagrange (optimización con restricciones)
# 
# ### Idea intuitiva
# Quieres el mayor volumen de una caja con una cantidad fija de cartón. No puedes ir a cualquier parte: debes moverte sobre la 'restricción'. Lagrange te dice dónde.
# 
# ### Desarrollo
# **Teorema.** Para optimizar $f$ sujeta a $g=c$, en un óptimo los gradientes son paralelos:
# 
# $$\nabla f=\lambda\nabla g,\qquad g=c .$$
# 
# Se resuelve este sistema. El multiplicador $\lambda$ es la **sensibilidad**: cuánto cambia el óptimo por unidad de cambio de $c$ («precio sombra»). Con varias restricciones, $\nabla f=\lambda_1\nabla g_1+\lambda_2\nabla g_2$.
# 
# **Ejemplo resuelto.** Maximizar el área $xy$ con $80$ m de cerca ($2x+4y=80$): $y=\lambda\cdot2$, $x=\lambda\cdot4$, de donde $x=2y$; entonces $4y+4y=80\Rightarrow y=10$, $x=20$, $\lambda=5$ y el área máxima es $200\ \mathrm m^2$. El precio sombra $\lambda=5$ indica que un metro más de cerca aumenta el área óptima en unos $5\ \mathrm m^2$.
# 
# ### Conceptos clave
# 
# - $\nabla f = \lambda \nabla g$
# - $g = c$
# - sistema de ecuaciones
# - λ = sensibilidad (precio sombra)
# 


import sympy as sp
x,y,l = sp.symbols("x y l")
f, g = x*y, 2*x + 4*y - 80      # maximizar el área x·y con 80 m de cerca: 2 lados de x y 4 de y
sol = sp.solve([sp.diff(f,x)-l*sp.diff(g,x), sp.diff(f,y)-l*sp.diff(g,y), g], [x,y,l], dict=True)[0]
print(sol, " área máxima =", f.subs(sol))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {l: 5, x: 20, y: 10}  área máxima = 200
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué interpreta $\lambda$?
# 2. ¿Qué sistema se resuelve?
# 3. ¿Dónde se usa en economía?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La sensibilidad del óptimo a la restricción
# 2. $\nabla f = \lambda \nabla g$ y $g = c$
# 3. Maximizar utilidad con restricción de presupuesto
# 
# </details>
# 
# ### Problema de autoevaluación
# En el óptimo con restricción, los gradientes $\nabla f$ y $\nabla g$ son…
# - A) Opuestos
# - B) Perpendiculares
# - C) Paralelos
# - D) Iguales a cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\nabla f = \lambda \nabla g$.
# 
# </details>

# ## CM2.3 · Integrales dobles
# 
# ### Idea intuitiva
# Sumar alturas sobre una región es como medir el volumen de arena sobre un terreno: cortas en tiras finas, sumas y obtienes el total.
# 
# ### Desarrollo
# **Definición.** $\displaystyle\iint_Rf(x,y)\,dA$ es el volumen bajo la superficie $z=f$ sobre la región $R$ (si $f=1$, el área de $R$).
# 
# **Teorema de Fubini.** Se calcula como integral iterada, $\int\!\!\int f\,dy\,dx$, eligiendo el orden más cómodo y dibujando $R$.
# 
# **Aplicaciones.** Masa $M=\iint\rho\,dA$; centro de masa $\bar x=\frac1M\iint x\rho\,dA$; momento de inercia $\iint r^2\rho\,dA$; valor promedio $\frac1A\iint f\,dA$; probabilidad conjunta.
# 
# **Ejemplo resuelto.** $\displaystyle\int_0^2\!\!\int_0^xxy^2\,dy\,dx=\int_0^2\frac{x^4}{3}dx=\frac{32}{15}$. Placa $[0,2]\times[0,1]$ con $\rho=1+x$: masa $=\int_0^2(1+x)dx=4$; $\bar x=\frac14\int_0^2x(1+x)dx=\frac14\left(2+\frac83\right)=\frac76$.
# 
# ### Conceptos clave
# 
# - ∬f $dA = \int \int f dy dx$
# - área = ∬1 dA
# - masa $= \iint \rho dA$
# - promedio = (1/A)∬f dA
# 


import sympy as sp
x,y = sp.symbols("x y")
V = sp.integrate(sp.integrate(x*y**2, (y, 0, x)), (x, 0, 2))
print("∫₀² ∫₀ˣ x y² dy dx =", V)
rho = 1 + x
M = sp.integrate(sp.integrate(rho, (y,0,1)), (x,0,2))
xbar = sp.integrate(sp.integrate(x*rho, (y,0,1)), (x,0,2))/M
print("masa =", M, "  x̄ =", xbar)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∫₀² ∫₀ˣ x y² dy dx = 32/15
# masa = 4   x̄ = 7/6
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué enuncia Fubini?
# 2. ¿Cómo se halla el centro de masa?
# 3. ¿Qué es el valor promedio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Se puede integrar como integral iterada
# 2. Con momentos dividido por la masa
# 3. La integral dividida por el área
# 
# </details>
# 
# ### Problema de autoevaluación
# Con $f = 1$, ∬f dA es…
# - A) El perímetro
# - B) El área de la región
# - C) Cero
# - D) El volumen de una esfera
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se suma área unitaria.
# 
# </details>

# ## CM2.4 · Coordenadas polares, cilíndricas y esféricas; integrales triples
# 
# ### Idea intuitiva
# Para integrar sobre un círculo o una esfera, usar x e y es incómodo. Cambiar a radio y ángulo hace el cálculo mucho más simple.
# 
# ### Desarrollo
# **Cambio de variables.** Se multiplica por el **jacobiano**, $dA=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv$:
# 
# $$\text{polares: }dA=r\,dr\,d\theta;\qquad \text{cilíndricas: }dV=r\,dz\,dr\,d\theta;\qquad \text{esféricas: }dV=\rho^2\operatorname{sen}\varphi\,d\rho\,d\varphi\,d\theta,$$
# 
# con $x=\rho\operatorname{sen}\varphi\cos\theta$, $y=\rho\operatorname{sen}\varphi\operatorname{sen}\theta$, $z=\rho\cos\varphi$.
# 
# **Ejemplos resueltos.** Área del círculo de radio $3$: $\int_0^{2\pi}\!\!\int_0^3r\,dr\,d\theta=9\pi$. Volumen de la esfera:
# 
# $$\int_0^{2\pi}\!\!\int_0^{\pi}\!\!\int_0^R\rho^2\operatorname{sen}\varphi\,d\rho\,d\varphi\,d\theta=\frac{4}{3}\pi R^3 .$$
# 
# Integral de Gauss: $\iint e^{-x^2-y^2}dA=2\pi\int_0^\infty re^{-r^2}dr=\pi$.
# 
# #### 💬 Conversación de estudio: «Optimizar en varias variables»
# 
# **Tutor Iván:** Para hallar máximos y mínimos de f(x, y), ¿qué buscas primero?
# 
# **Alumna Renata:** Puntos críticos: donde el gradiente es cero.
# 
# **Iván:** ¿Y cómo los clasificas?
# 
# **Renata:** Con la matriz Hessiana: si es definida positiva es mínimo, definida negativa máximo, y si cambia de signo es punto de silla.
# 
# **Iván:** ¿Y si hay una restricción?
# 
# **Renata:** Multiplicadores de Lagrange: ∇f = λ∇g. Y para áreas o volúmenes, integrales dobles y triples, a veces en coordenadas polares o esféricas.
# 
# ### Conceptos clave
# 
# - polares: $dA = r dr d\theta$
# - cilíndricas: $dV = r dz dr d\theta$
# - esféricas: $dV = \rho ^{2}$ sen $\varphi d\rho d\varphi d\theta$
# - Jacobiano
# 


import sympy as sp
r,th,ph,rho,R = sp.symbols("r theta phi rho R", positive=True)
A = sp.integrate(sp.integrate(r, (r,0,3)), (th,0,2*sp.pi)); print("área del círculo r=3:", A)
V = sp.integrate(rho**2*sp.sin(ph), (rho,0,R), (ph,0,sp.pi), (th,0,2*sp.pi)); print("volumen de la esfera:", V)
Gauss = sp.integrate(sp.exp(-r**2)*r, (r,0,sp.oo))*2*sp.pi; print("∬e^(−x²−y²) dA =", Gauss)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# área del círculo r=3: 9*pi
# volumen de la esfera: 4*pi*R**3/3
# ∬e^(−x²−y²) dA = pi
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuál es dV en esféricas?
# 2. ¿Qué es el Jacobiano?
# 3. ¿Qué coordenadas conviene usar en una esfera?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\rho ^{2}$ sen $\varphi d\rho d\varphi d\theta$
# 2. El factor de escala al cambiar de variables
# 3. Esféricas
# 
# </details>
# 
# ### Problema de autoevaluación
# En coordenadas polares, dA es…
# - A) $r^{2} dr d\theta$
# - B) $r dr d\theta$
# - C) dx dy
# - D) $dr d\theta$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Incluye el Jacobiano r.
# 
# </details>

# # Bloque CM3

# ## CM3.1 · Campos vectoriales, divergencia y rotacional
# 
# ### Idea intuitiva
# Un campo vectorial asigna una flecha a cada punto: el viento en un mapa. La divergencia dice si el aire sale (fuente) o entra (sumidero) de un punto; el rotacional, si gira como un remolino.
# 
# ### Desarrollo
# **Definiciones.** Un **campo vectorial** $\mathbf F=(P,Q,R)$ asigna un vector a cada punto.
# 
# $$\nabla\cdot\mathbf F=P_x+Q_y+R_z\ \text{(divergencia: expansión neta)},\qquad \nabla\times\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)\ \text{(rotacional: giro)}.$$
# 
# $\mathbf F$ es **conservativo** si $\mathbf F=\nabla\varphi$; en regiones simplemente conexas equivale a $\nabla\times\mathbf F=\mathbf 0$. Laplaciano: $\nabla^2\varphi=\nabla\cdot\nabla\varphi$. Un fluido es incompresible si $\nabla\cdot\mathbf v=0$.
# 
# **Ejemplo resuelto.** $\mathbf F=(yz,xz,xy)$: $\nabla\cdot\mathbf F=0+0+0=0$; $\nabla\times\mathbf F=(x-x,\ y-y,\ z-z)=\mathbf 0$; es conservativo con potencial $\varphi=xyz$ (pues $\nabla(xyz)=\mathbf F$).
# 
# ### Conceptos clave
# 
# - ∇·F = P_x + Q_y + R_z
# - $\nabla \times F$
# - F conservativo ⇔ $\nabla \times F = 0$
# - $F = \nabla \varphi$
# 


import sympy as sp
x,y,z = sp.symbols("x y z")
F = sp.Matrix([y*z, x*z, x*y])
div = sum(sp.diff(F[i], v) for i,v in enumerate((x,y,z)))
rot = sp.Matrix([sp.diff(F[2],y)-sp.diff(F[1],z), sp.diff(F[0],z)-sp.diff(F[2],x), sp.diff(F[1],x)-sp.diff(F[0],y)])
print("div F =", div, " rot F =", list(rot), "→ conservativo; ∇(xyz) = F:", [sp.diff(x*y*z,v) for v in (x,y,z)] == list(F))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# div F = 0  rot F = [0, 0, 0] → conservativo; ∇(xyz) = F: True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide la divergencia?
# 2. ¿Qué mide el rotacional?
# 3. ¿Qué es un campo incompresible?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La expansión o compresión neta del campo
# 2. La tendencia a girar
# 3. Uno con divergencia cero
# 
# </details>
# 
# ### Problema de autoevaluación
# Si ∇×F = 0 (región simplemente conexa), F es…
# - A) Solenoidal
# - B) Incompresible
# - C) Conservativo
# - D) Constante
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Existe un potencial.
# 
# </details>

# ## CM3.2 · Integrales de línea y trabajo
# 
# ### Idea intuitiva
# El trabajo que hace una fuerza al mover una partícula por un camino es la suma de la fuerza en cada tramo del camino. Si la fuerza es conservativa, solo importan el inicio y el final.
# 
# ### Desarrollo
# **Definiciones.** Integral de línea escalar: $\int_Cf\,ds$ (longitud, masa de un alambre). De un campo vectorial (trabajo, circulación):
# 
# $$\int_C\mathbf F\cdot d\mathbf r=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt .$$
# 
# **Teorema fundamental.** Si $\mathbf F=\nabla\varphi$, entonces $\int_C\mathbf F\cdot d\mathbf r=\varphi(B)-\varphi(A)$ (no depende del camino) y la integral sobre una curva cerrada es $0$.
# 
# **Ejemplo resuelto.** $\mathbf F=(y,x)$ ($\varphi=xy$), camino $\mathbf r(t)=(t,t^2)$, $t\in[0,1]$: $\int_0^1(t^2\cdot1+t\cdot2t)dt=\int_0^13t^2dt=1=\varphi(1,1)-\varphi(0,0)$. En cambio $\mathbf F=(-y,x)$ sobre el círculo unitario da $\int_0^{2\pi}1\,dt=2\pi\neq0$: no es conservativo.
# 
# ### Conceptos clave
# 
# - $\int _{C} F \cdot dr = \int F(r(t)) \cdot r'(t)dt$
# - si $F = \nabla \varphi : = \varphi (B) - \varphi (A)$
# - circulación en curva cerrada $= 0$ (conservativo)
# 


import sympy as sp
t = sp.symbols("t")
x,y = sp.symbols("x y")
F = sp.Matrix([y, x])                  # conservativo: φ = x y
r = sp.Matrix([t, t**2])                # camino de (0,0) a (1,1)
trabajo = sp.integrate((F.subs({x:r[0], y:r[1]}).T*r.diff(t))[0], (t,0,1))
print("trabajo por el camino parabólico:", trabajo, "  φ(1,1) − φ(0,0) =", 1)
F2 = sp.Matrix([-y, x]); circ = sp.integrate((F2.subs({x:sp.cos(t),y:sp.sin(t)}).T*sp.Matrix([-sp.sin(t), sp.cos(t)]))[0], (t,0,2*sp.pi))
print("circulación de (−y, x) en el círculo unitario:", circ, "(no conservativo)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# trabajo por el camino parabólico: 1   φ(1,1) − φ(0,0) = 1
# circulación de (−y, x) en el círculo unitario: 2*pi (no conservativo)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la circulación?
# 2. ¿Cuánto es la integral de línea de un campo conservativo en curva cerrada?
# 3. ¿Cuál es el paso clave?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La integral de línea sobre una curva cerrada
# 2. Cero
# 3. Parametrizar la curva
# 
# </details>
# 
# ### Problema de autoevaluación
# Si F es conservativo, el trabajo entre A y B…
# - A) No depende del camino
# - B) Depende del camino
# - C) Siempre es cero
# - D) No existe
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es φ(B) − φ(A).
# 
# </details>

# ## CM3.3 · Teorema de Green y de Stokes
# 
# ### Idea intuitiva
# Medir el giro total a lo largo del borde de una región es lo mismo que sumar todos los pequeños giros dentro de ella. Green y Stokes conectan la frontera con el interior.
# 
# ### Desarrollo
# **Teorema de Green.** Para una curva cerrada $C$ simple, orientada positivamente (antihoraria), que encierra $R$:
# 
# $$\oint_CP\,dx+Q\,dy=\iint_R(Q_x-P_y)\,dA,\qquad \text{área}=\tfrac12\oint_C(x\,dy-y\,dx).$$
# 
# **Teorema de Stokes.** Para una superficie $S$ con borde $C$: $\displaystyle\oint_C\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot\mathbf n\,dS$. Green es el caso plano de Stokes.
# 
# **Ejemplo resuelto.** $P=-y$, $Q=x$ sobre el círculo unitario: $Q_x-P_y=1+1=2$, así $\iint_R2\,dA=2\pi$; por línea, $\int_0^{2\pi}(\operatorname{sen}^2t+\cos^2t)dt=2\pi$ ✓.
# 
# ### Conceptos clave
# 
# - Green: ∮P dx + Q dy = ∬(Q_x − P_y)dA
# - Stokes: $\oint F \cdot dr = \iint (\nabla \times F) \cdot n dS$
# - área = ½∮(x dy − y dx)
# 


import sympy as sp
x,y,t = sp.symbols("x y t")
P, Q = -y, x
lado_der = sp.integrate(sp.integrate(sp.diff(Q,x)-sp.diff(P,y), (y,-sp.sqrt(1-x**2), sp.sqrt(1-x**2))), (x,-1,1))
print("∬(Q_x − P_y) dA sobre el disco unitario =", lado_der)
lado_izq = sp.integrate(-sp.sin(t)*(-sp.sin(t)) + sp.cos(t)*sp.cos(t), (t,0,2*sp.pi))
print("∮P dx + Q dy sobre el círculo =", lado_izq, "→ coinciden")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∬(Q_x − P_y) dA sobre el disco unitario = 2*pi
# ∮P dx + Q dy sobre el círculo = 2*pi → coinciden
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué orientación exige Green?
# 2. ¿Qué relación tienen Green y Stokes?
# 3. ¿Cómo se calcula un área con Green?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Antihoraria (positiva)
# 2. Green es el caso plano de Stokes
# 3. A = ½∮(x dy − y dx)
# 
# </details>
# 
# ### Problema de autoevaluación
# El teorema de Green relaciona…
# - A) Una derivada con una integral triple
# - B) Dos integrales dobles
# - C) Límites
# - D) Una integral de línea con una doble sobre la región
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Frontera ↔ interior.
# 
# </details>

# ## CM3.4 · Teorema de la divergencia (Gauss) y aplicaciones
# 
# ### Idea intuitiva
# Lo que sale por la superficie de una región es lo que se genera dentro: el flujo total hacia afuera es la suma de las fuentes internas.
# 
# ### Desarrollo
# **Teorema de Gauss (divergencia).** Para una superficie cerrada $S$ que encierra $V$, con normal exterior:
# 
# $$\oiint_S\mathbf F\cdot\mathbf n\,dS=\iiint_V(\nabla\cdot\mathbf F)\,dV .$$
# 
# **Aplicaciones.** Ley de Gauss ($\Phi_E=Q_{\text{enc}}/\varepsilon_0$), conservación de la masa en fluidos ($\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf v)=0$), ecuación del calor y balances en ingeniería. Green, Stokes y Gauss son casos del teorema fundamental generalizado.
# 
# **Ejemplo resuelto.** $\mathbf F=(x,y,z)$ en la esfera de radio $2$: $\nabla\cdot\mathbf F=3$ y $V=\frac43\pi\cdot8$, así $\iiint3\,dV=32\pi$. Directo: $\mathbf F\cdot\mathbf n=2$ sobre la esfera y su área es $4\pi\cdot4=16\pi$, luego el flujo es $2\cdot16\pi=32\pi$ ✓.
# 
# #### 💬 Conversación de estudio: «Campos y teoremas»
# 
# **Profesora Lorena:** Un campo vectorial asigna un vector a cada punto, como el viento. ¿Qué mide la divergencia?
# 
# **Alumno Sebastián:** Cuánto «sale» del punto: fuentes y sumideros.
# 
# **Lorena:** ¿Y el rotacional?
# 
# **Sebastián:** La tendencia a girar.
# 
# **Lorena:** Y los teoremas conectan integrales: Green relaciona una integral de línea con una doble; Stokes con una de superficie; Gauss, el flujo con una integral de volumen.
# 
# **Sebastián:** O sea que lo que pasa en el borde se explica con lo que ocurre dentro.
# 
# ### Conceptos clave
# 
# - ∯F·n dS = ∭(∇·F)dV
# - ley de Gauss
# - ecuación de continuidad
# 


import sympy as sp
rho,ph,th = sp.symbols("rho phi theta", positive=True)
# F = (x, y, z) sobre la esfera de radio 2: div F = 3
vol = sp.Rational(4,3)*sp.pi*2**3
print("∭ div F dV =", 3*vol)
# flujo directo: F·n = 2 sobre la esfera, área 4πr² = 16π
print("flujo ∬F·n dS =", 2*4*sp.pi*2**2, "→ coinciden")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∭ div F dV = 32*pi
# flujo ∬F·n dS = 32*pi → coinciden
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué normal usa?
# 2. ¿Dónde se aplica en electricidad?
# 3. ¿Qué es el flujo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La exterior
# 2. En la ley de Gauss
# 3. La cantidad de campo que atraviesa una superficie
# 
# </details>
# 
# ### Problema de autoevaluación
# El teorema de Gauss relaciona el flujo a través de una superficie cerrada con…
# - A) La integral de la divergencia en el volumen
# - B) El rotacional
# - C) El gradiente
# - D) La longitud
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Las fuentes internas.
# 
# </details>
