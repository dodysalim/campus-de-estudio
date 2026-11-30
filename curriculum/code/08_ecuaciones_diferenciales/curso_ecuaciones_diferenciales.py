#!/usr/bin/env python
# coding: utf-8

# # Ecuaciones Diferenciales
# 
# EDO de primer orden, lineales de orden superior, vibraciones, Laplace, sistemas y estabilidad, series, métodos numéricos, ecuaciones en derivadas parciales y modelado.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **ED1**: 1. Qué es una ecuación diferencial y cómo se clasifica; 2. Ecuaciones separables; 3. Ecuaciones lineales de primer orden y factor integrante; 4. Ecuaciones exactas y campos de pendientes
# - **ED2**: 1. EDO lineales homogéneas de segundo orden; 2. No homogéneas: coeficientes indeterminados y variación de parámetros; 3. Aplicaciones: vibraciones y circuitos RLC; 4. Transformada de Laplace; 5. Sistemas de EDO y diagramas de fase
# - **ED3**: 1. Métodos numéricos: Euler y Runge–Kutta; 2. Soluciones en series de potencias; 3. Ecuaciones en derivadas parciales: calor y onda; 4. Modelado con EDO: del problema real a la solución (visión senior)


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


# # Bloque ED1

# ## ED1.1 · Qué es una ecuación diferencial y cómo se clasifica
# 
# ### Idea intuitiva
# Una ecuación diferencial no te da el valor de algo, te da cómo cambia: 'la población crece 3 % cada año'. Resolverla es descubrir la función que cumple esa regla.
# 
# ### Desarrollo
# **Definición.** Una **ecuación diferencial** relaciona una función con sus derivadas. Si la función depende de una sola variable es una **EDO**; si depende de varias, una **EDP**. El **orden** es el de la derivada más alta: $y''+y=0$ es de orden $2$. Es **lineal** si $y$ y sus derivadas aparecen a la primera potencia y sin multiplicarse entre sí.
# 
# **Solución.** La *solución general* contiene tantas constantes arbitrarias como el orden. Un **problema de valor inicial** (PVI) añade condiciones iniciales y fija una *solución particular*. Para **verificar** una solución se deriva y se sustituye en la ecuación.
# 
# **Ejemplo resuelto.** ¿Es $y=Ce^{3x}$ solución de $y'=3y$? Como $y'=3Ce^{3x}=3y$, sí: $y'-3y=0$. Con $y(0)=2$ resulta $C=2$ y la solución particular $y=2e^{3x}$.
# 
# ### Conceptos clave
# 
# - orden
# - lineal / no lineal
# - solución general
# - PVI
# - verificar: derivar y sustituir
# 


import sympy as sp
x = sp.symbols("x"); C = sp.symbols("C")
y = C*sp.exp(3*x)
print("y' - 3y =", sp.simplify(sp.diff(y,x) - 3*y), "→ y = Ce^(3x) es solución de y' = 3y")
yp = y.subs(C, 2)
print("con y(0)=2:", yp, " y(0) =", yp.subs(x,0))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# y' - 3y = 0 → y = Ce^(3x) es solución de y' = 3y
# con y(0)=2: 2*exp(3*x)  y(0) = 2
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuántas constantes tiene la solución general de una EDO de orden n?
# 2. ¿Qué es un PVI?
# 3. ¿Cómo se verifica una solución?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. n
# 2. Ecuación más condiciones iniciales
# 3. Sustituyéndola en la ecuación
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el orden de y″ + 3y′ − 2y = 0?
# - A) 1
# - B) 3
# - C) 0
# - D) 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La derivada más alta es la segunda.
# 
# </details>

# ## ED1.2 · Ecuaciones separables
# 
# ### Idea intuitiva
# Si puedes pasar todas las 'y' a un lado y todas las 'x' al otro, basta integrar ambos lados, como separar ingredientes de una mezcla.
# 
# ### Desarrollo
# **Idea.** Si $\dfrac{dy}{dx}=g(x)\,h(y)$ se pueden separar las variables:
# 
# $$\frac{dy}{h(y)}=g(x)\,dx\ \Longrightarrow\ \int\frac{dy}{h(y)}=\int g(x)\,dx+C.$$
# 
# **Modelos clásicos.** Crecimiento o decaimiento $y'=ky\Rightarrow y=y_0e^{kt}$. Enfriamiento de Newton $T'=-k(T-T_a)\Rightarrow T=T_a+(T_0-T_a)e^{-kt}$. *Cuidado:* al dividir por $h(y)$ se pueden perder soluciones constantes (donde $h(y)=0$).
# 
# **Ejemplo resuelto.** Una sustancia decae con $y'=-0{,}3y$, $y(0)=100$: $y=100e^{-0{,}3t}$ y la vida media es $\dfrac{\ln2}{0{,}3}\approx2{,}31$. Un cuerpo a $90\,^\circ$C en un cuarto a $20\,^\circ$C con $k=0{,}1$: $T=20+70e^{-0{,}1t}$, de modo que $T(10)\approx45{,}8\,^\circ$C.
# 
# ### Conceptos clave
# 
# - dy/dx = g(x)h(y)
# - $\frac{\int dy}{h(y)} = \int g(x)dx$
# - y $= y_{0}e^{kt}$
# - T = T_a $+ (T_{0} - T_{a})e^{- kt}$
# 


import sympy as sp
t = sp.symbols("t"); y = sp.Function("y")
sol = sp.dsolve(sp.Eq(y(t).diff(t), -0.3*y(t)), y(t), ics={y(0):100})
print(sol)
print("vida media:", round(sp.log(2).evalf()/0.3,3))
T = sp.Function("T")
sol2 = sp.dsolve(sp.Eq(T(t).diff(t), -0.1*(T(t)-20)), T(t), ics={T(0):90})
print(sol2, "→ T(10) =", round(float(sol2.rhs.subs(t,10)),1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Eq(y(t), 100*exp(-0.3*t))
# vida media: 2.310
# Eq(T(t), 20.0 + 70.0*exp(-0.1*t)) → T(10) = 45.8
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué modela dT/dt = −k(T − T_a)?
# 2. ¿Cómo se resuelve una separable?
# 3. ¿Qué es la vida media?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El enfriamiento de Newton
# 2. Integrando ambos lados
# 3. El tiempo en que la cantidad se reduce a la mitad
# 
# </details>
# 
# ### Problema de autoevaluación
# La solución de dy/dt $= ky$ con $y(0) = y_{0}$ es…
# - A) $\frac{y_{0}}{kt}$
# - B) $y_{0}e^{kt}$
# - C) $y_{0} \cdot kt$
# - D) $y_{0} + kt$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Crecimiento o decaimiento exponencial.
# 
# </details>

# ## ED1.3 · Ecuaciones lineales de primer orden y factor integrante
# 
# ### Idea intuitiva
# Una EDO como $y' + 2y = x$ se resuelve multiplicando todo por un 'factor mágico' que la convierte en la derivada de un producto.
# 
# ### Desarrollo
# **Forma estándar.** $y'+P(x)\,y=Q(x)$. Se multiplica por el **factor integrante**
# 
# $$\mu(x)=e^{\int P\,dx}\ \Rightarrow\ (\mu y)'=\mu Q\ \Rightarrow\ y=\frac1\mu\left(\int\mu Q\,dx+C\right).$$
# 
# **Aplicaciones.** Mezclas en tanques, circuitos RL y RC, caída con resistencia del aire e interés compuesto continuo con depósitos.
# 
# **Ejemplo resuelto.** $y'+2y=x$: $\mu=e^{2x}$, $\int xe^{2x}dx=\frac{xe^{2x}}2-\frac{e^{2x}}4$, luego $y=Ce^{-2x}+\frac x2-\frac14$. Tanque: $\dfrac{dQ}{dt}=3-\dfrac Q{50}$ con $Q(0)=0$ da $Q=150\left(1-e^{-t/50}\right)$ y tiende a $150$ kg.
# 
# ### Conceptos clave
# 
# - $y' + P$ y $= Q$
# - $\mu = e^{\int P dx}$
# - y $= (\frac{1}{\mu })(\int \mu Q dx + C)$
# 


import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
sol = sp.dsolve(sp.Eq(y(x).diff(x) + 2*y(x), x), y(x))
print(sol)
# tanque: dQ/dt = 3 - Q/50 (3 kg/min entran; Q kg de sal en 100 L, salen 2 L/min)
t = sp.symbols("t"); Q = sp.Function("Q")
s = sp.dsolve(sp.Eq(Q(t).diff(t), 3 - Q(t)/50), Q(t), ics={Q(0):0})
print(s)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Eq(y(x), C1*exp(-2*x) + x/2 - 1/4)
# Eq(Q(t), 150 - 150*exp(-t/50))
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuál es la forma estándar?
# 2. ¿Qué problema físico modelan los tanques?
# 3. ¿Qué aplicaciones tienen en circuitos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. y′ + P(x)y $= Q(x)$
# 2. Mezclas con entrada y salida
# 3. RL y RC
# 
# </details>
# 
# ### Problema de autoevaluación
# El factor integrante de y′ + P(x)y $= Q(x)$ es…
# - A) P/Q
# - B) $e^{\int P dx}$
# - C) $e^{Q}$
# - D) $\int Q dx$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\mu = e^{\int P dx}$.
# 
# </details>

# ## ED1.4 · Ecuaciones exactas y campos de pendientes
# 
# ### Idea intuitiva
# Para ver cómo se comporta una EDO sin resolverla, dibujas pequeñas flechas que indican la pendiente en cada punto: son el 'mapa del terreno' de las soluciones.
# 
# ### Desarrollo
# **Ecuaciones exactas.** $M\,dx+N\,dy=0$ es exacta si $\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}$. Entonces existe $F$ con $F_x=M$, $F_y=N$ y la solución implícita es $F(x,y)=C$. Si no es exacta, a veces un factor integrante la vuelve exacta.
# 
# **Campo de pendientes.** En cada punto $(x,y)$ se dibuja un segmento de pendiente $f(x,y)$; las soluciones son curvas tangentes a ese campo. **Existencia y unicidad:** si $f$ y $\partial f/\partial y$ son continuas cerca de $(x_0,y_0)$, el PVI tiene solución única local. Cuando no hay fórmula se usan métodos numéricos (Euler, Runge–Kutta).
# 
# **Ejemplo resuelto.** $(2xy+3)\,dx+(x^2+4y)\,dy=0$: $M_y=2x=N_x$, exacta. $F=\int M\,dx=x^2y+3x+g(y)$ y $F_y=x^2+g'(y)=x^2+4y\Rightarrow g=2y^2$. Solución: $x^2y+3x+2y^2=C$.
# 
# #### 💬 Conversación de estudio: «Qué es una ecuación diferencial»
# 
# **Profesor Óscar:** y' = 2y relaciona una función con su derivada. ¿Cómo la resuelves?
# 
# **Alumna Mariela:** Es separable: dy/y = 2 dx, integro y obtengo y = Ce^{2x}.
# 
# **Óscar:** ¿Y si es lineal, y' + 3y = 6?
# 
# **Mariela:** Con factor integrante e^{3x}. Y si es exacta, busco una función potencial.
# 
# **Óscar:** Y con el campo de pendientes, ¿qué ves?
# 
# **Mariela:** La forma de las soluciones sin resolver la ecuación.
# 
# ### Conceptos clave
# 
# - $M dx + N dy = 0$ exacta ⇔ M_y = N_x
# - $F(x,y) = C$
# - existencia y unicidad
# 


import sympy as sp
x,y = sp.symbols("x y")
M, N = 2*x*y + 3, x**2 + 4*y
print("exacta:", sp.diff(M,y) == sp.diff(N,x))
F = sp.integrate(M, x)
F = F + sp.integrate(sp.simplify(N - sp.diff(F,y)), y)
print("F(x,y) =", F, "= C")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# exacta: True
# F(x,y) = x**2*y + 3*x + 2*y**2 = C
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué muestra un campo de pendientes?
# 2. ¿Qué garantiza el teorema de unicidad?
# 3. ¿Qué método numérico simple existe?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La dirección de las soluciones en cada punto
# 2. Una única solución local del PVI
# 3. Euler
# 
# </details>
# 
# ### Problema de autoevaluación
# Una ecuación $M dx + N dy = 0$ es exacta si…
# - A) $\frac{\partial M}{\partial x} = \frac{\partial N}{\partial y}$
# - B) $M = N$
# - C) $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$
# - D) $M \cdot N = 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Condición de igualdad de derivadas cruzadas.
# 
# </details>

# # Bloque ED2

# ## ED2.1 · EDO lineales homogéneas de segundo orden
# 
# ### Idea intuitiva
# Un resorte con masa oscila: su posición cumple y″ + ... Su solución es combinación de exponenciales (o senos y cosenos) según la 'ecuación característica'.
# 
# ### Desarrollo
# **Ecuación característica.** Para $a\,y''+b\,y'+c\,y=0$ con coeficientes constantes se prueba $y=e^{rx}$ y resulta $a r^2+b r+c=0$.
# 
# | Raíces | Solución general |
# |---|---|
# | reales distintas $r_1\ne r_2$ | $y=C_1e^{r_1x}+C_2e^{r_2x}$ |
# | doble $r$ | $y=(C_1+C_2x)\,e^{rx}$ |
# | complejas $\alpha\pm\beta i$ | $y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)$ |
# 
# **Superposición.** Toda combinación lineal de soluciones es solución; el **wronskiano** distinto de cero confirma independencia lineal.
# 
# **Ejemplos resueltos.** $y''-3y'+2y=0$: $r=1,2\Rightarrow y=C_1e^{x}+C_2e^{2x}$. $y''-4y'+4y=0$: $r=2$ doble $\Rightarrow y=(C_1+C_2x)e^{2x}$. $y''+2y'+5y=0$: $r=-1\pm2i\Rightarrow y=e^{-x}(C_1\cos2x+C_2\sin2x)$.
# 
# ### Conceptos clave
# 
# - a $r^{2} + b r + c = 0$
# - reales distintas / doble / complejas $\alpha \pm \beta i$
# - y = e^(αx)(C₁cos βx + C₂ sen $\beta x$)
# 


import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
for a,b,c in [(1,-3,2),(1,-4,4),(1,2,5)]:
    sol = sp.dsolve(a*y(x).diff(x,2) + b*y(x).diff(x) + c*y(x), y(x))
    print(f"y'' + ({b})y' + ({c})y = 0  →", sol.rhs)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# y'' + (-3)y' + (2)y = 0  → (C1 + C2*exp(x))*exp(x)
# y'' + (-4)y' + (4)y = 0  → (C1 + C2*x)*exp(2*x)
# y'' + (2)y' + (5)y = 0  → (C1*sin(2*x) + C2*cos(2*x))*exp(-x)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la ecuación característica?
# 2. ¿Qué pasa con una raíz doble?
# 3. ¿Para qué sirve el Wronskiano?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. a $r^{2} + b r + c = 0$
# 2. Aparece el factor x
# 3. Para comprobar independencia lineal
# 
# </details>
# 
# ### Problema de autoevaluación
# Raíces complejas $\alpha \pm \beta i$ producen…
# - A) Solo exponenciales
# - B) Polinomios
# - C) Constantes
# - D) Soluciones oscilatorias amortiguadas o crecientes
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. e^(αx)·(cos βx, sen $\beta x$).
# 
# </details>

# ## ED2.2 · No homogéneas: coeficientes indeterminados y variación de parámetros
# 
# ### Idea intuitiva
# Si además empujas el resorte con una fuerza externa, la solución es la oscilación libre más una respuesta particular a esa fuerza.
# 
# ### Desarrollo
# **Estructura.** Para $a\,y''+b\,y'+c\,y=g(x)$ la solución es $y=y_h+y_p$ (homogénea más particular).
# 
# **Coeficientes indeterminados.** Se propone $y_p$ con la forma de $g$ (polinomio, exponencial, seno o coseno) y se ajustan los coeficientes; si coincide con parte de $y_h$ se multiplica por $x$. **Variación de parámetros** (método general):
# 
# $$y_p=-y_1\int\frac{y_2\,g}{W}\,dx+y_2\int\frac{y_1\,g}{W}\,dx,\qquad W=y_1y_2'-y_2y_1'.$$
# 
# **Resonancia.** Si la frecuencia de la fuerza coincide con la natural, la amplitud crece con el tiempo.
# 
# **Ejemplo resuelto.** $y''+3y'+2y=4e^{x}$: $y_h=C_1e^{-x}+C_2e^{-2x}$; con $y_p=Ae^x$ queda $6A=4$, $A=\frac23$. Para $y''+y=\cos x$ hay resonancia: $y=C_1\cos x+C_2\sin x+\frac x2\sin x$.
# 
# ### Conceptos clave
# 
# - y = y_h + y_p
# - coeficientes indeterminados
# - variación de parámetros
# - resonancia
# 


import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
eq = sp.Eq(y(x).diff(x,2) + 3*y(x).diff(x) + 2*y(x), 4*sp.exp(x))
print(sp.dsolve(eq, y(x)).rhs)
eq2 = sp.Eq(y(x).diff(x,2) + y(x), sp.cos(x))
print("resonancia:", sp.dsolve(eq2, y(x)).rhs)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# C1*exp(-2*x) + C2*exp(-x) + 2*exp(x)/3
# resonancia: C2*cos(x) + (C1 + x/2)*sin(x)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es resonancia?
# 2. ¿Qué se hace si y_p coincide con y_h?
# 3. ¿Qué es la variación de parámetros?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando la fuerza externa coincide con la frecuencia natural
# 2. Multiplicar por x
# 3. Un método general para hallar y_p
# 
# </details>
# 
# ### Problema de autoevaluación
# La solución general de una EDO no homogénea es…
# - A) Solo y_p
# - B) y_h · y_p
# - C) y_h + y_p
# - D) y_p − y_h
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Homogénea más particular.
# 
# </details>

# ## ED2.3 · Aplicaciones: vibraciones y circuitos RLC
# 
# ### Idea intuitiva
# Un amortiguador de auto, un edificio en un sismo y un circuito de radio obedecen la misma ecuación: masa-resorte-amortiguador ≈ inductor-capacitor-resistor.
# 
# ### Desarrollo
# **Modelo masa–resorte–amortiguador.** $m\,x''+c\,x'+k\,x=F(t)$. Parámetros clave:
# 
# $$\omega_0=\sqrt{\frac km},\qquad \zeta=\frac{c}{2\sqrt{km}},\qquad \omega_d=\omega_0\sqrt{1-\zeta^2}.$$
# 
# $\zeta<1$: subamortiguado (oscila decayendo); $\zeta=1$: crítico (regresa más rápido sin oscilar); $\zeta>1$: sobreamortiguado (regresa lento). El **circuito RLC serie** es análogo: $L\,q''+R\,q'+\dfrac qC=V(t)$ con $\omega_0=\dfrac1{\sqrt{LC}}$. Aplicaciones: suspensiones, sismología, filtros, sensores y control.
# 
# **Ejemplo resuelto.** $m=2$, $k=200$: $\omega_0=10$ rad/s ($1{,}59$ Hz). Con $c=10$: $\zeta=0{,}25$, subamortiguado, $\omega_d=9{,}68$ rad/s. Con $c=40$: $\zeta=1$ (crítico). Con $c=100$: $\zeta=2{,}5$ (sobreamortiguado).
# 
# ### Conceptos clave
# 
# - $m x'' + c x' + k x = F$
# - $\omega _{0} = \sqrt{\frac{k}{m}}$
# - ζ $= \frac{c}{2\sqrt{km}}$
# - L q″ + R q′ + q/C $= V$
# 


import math
m, k = 2.0, 200.0
w0 = math.sqrt(k/m)
for c in (10, 40, 100):
    z = c/(2*math.sqrt(k*m))
    tipo = "subamortiguado" if z<1 else "crítico" if abs(z-1)<1e-9 else "sobreamortiguado"
    print(f"c={c:3d}  ζ={z:.2f}  {tipo}", f"  ω_d={w0*math.sqrt(1-z**2):.2f} rad/s" if z<1 else "")
print("ω₀ =", w0, "rad/s  frecuencia =", round(w0/(2*math.pi),2), "Hz")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# c= 10  ζ=0.25  subamortiguado   ω_d=9.68 rad/s
# c= 40  ζ=1.00  crítico 
# c=100  ζ=2.50  sobreamortiguado 
# ω₀ = 10.0 rad/s  frecuencia = 1.59 Hz
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es $\omega _{0}$?
# 2. ¿Qué equivale a la masa en un circuito RLC?
# 3. ¿Qué es amortiguamiento crítico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La frecuencia natural $\sqrt{\frac{k}{m}}$
# 2. La inductancia L
# 3. El retorno más rápido sin oscilar
# 
# </details>
# 
# ### Problema de autoevaluación
# Si ζ $> 1$ el sistema es…
# - A) Inestable
# - B) Subamortiguado
# - C) Sobreamortiguado
# - D) Críticamente amortiguado
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. No oscila y vuelve lentamente.
# 
# </details>

# ## ED2.4 · Transformada de Laplace
# 
# ### Idea intuitiva
# La transformada de Laplace convierte una EDO (cálculo) en una ecuación algebraica (álgebra), que es mucho más fácil de resolver. Luego se regresa.
# 
# ### Desarrollo
# **Definición.** $\mathcal L\{f(t)\}=F(s)=\displaystyle\int_0^\infty e^{-st}f(t)\,dt$.
# 
# **Propiedades y pares.** Linealidad; $\mathcal L\{f'\}=sF-f(0)$; $\mathcal L\{f''\}=s^2F-sf(0)-f'(0)$; desplazamiento; convolución.
# 
# $$\begin{gathered}\mathcal L\{1\}=\frac1s,\qquad \mathcal L\{t^n\}=\frac{n!}{s^{n+1}} \\ \mathcal L\{e^{at}\}=\frac1{s-a} \\ \mathcal L\{\sin\omega t\}=\frac{\omega}{s^2+\omega^2} \\ \mathcal L\{\cos\omega t\}=\frac{s}{s^2+\omega^2}.\end{gathered}$$
# 
# **Método.** Transformar la EDO, despejar $Y(s)$, descomponer en fracciones parciales y antitransformar. Es ideal con entradas discontinuas (escalón de Heaviside) e impulsos (delta de Dirac). La **función de transferencia** es $H(s)=Y(s)/X(s)$.
# 
# **Ejemplo resuelto.** $y''+3y'+2y=0$, $y(0)=1$, $y'(0)=0$: $(s^2+3s+2)Y=s+3\Rightarrow Y=\dfrac{2}{s+1}-\dfrac1{s+2}$, así que $y=2e^{-t}-e^{-2t}$. Además $\mathcal L\{e^{-2t}\sin3t\}=\dfrac3{(s+2)^2+9}$.
# 
# ### Conceptos clave
# 
# - $F(s) = \int _{0}^{\infty } e^{- st}f(t)dt$
# - $ℒ\{f'\} = sF - f(0)$
# - ℒ{e^(at)} = 1/(s−a)
# - H(s) = Y/X
# 


import sympy as sp
t, s = sp.symbols("t s", positive=True)
print(sp.laplace_transform(sp.exp(-2*t)*sp.sin(3*t), t, s, noconds=True))
# resolver y'' + 3y' + 2y = 0, y(0)=1, y'(0)=0 con Laplace
Y = sp.symbols("Y")
eq = (s**2*Y - s*1 - 0) + 3*(s*Y - 1) + 2*Y
Ys = sp.solve(eq, Y)[0]
print("Y(s) =", sp.apart(Ys, s))
print("y(t) =", sp.inverse_laplace_transform(Ys, s, t))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 3/((s + 2)**2 + 9)
# Y(s) = -1/(s + 2) + 2/(s + 1)
# y(t) = 2*exp(-t) - exp(-2*t)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuánto es $ℒ\{e^{at}\}$?
# 2. ¿Para qué sirven las fracciones parciales?
# 3. ¿Qué es $H(s)$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1/(s−a)
# 2. Para antitransformar $Y(s)$
# 3. La función de transferencia
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué convierte la transformada de Laplace en una EDO?
# - A) Una matriz
# - B) Una ecuación algebraica
# - C) Un gráfico
# - D) Una integral doble
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Derivadas → multiplicar por s.
# 
# </details>

# ## ED2.5 · Sistemas de EDO y diagramas de fase
# 
# ### Idea intuitiva
# Dos poblaciones que se afectan entre sí (depredadores y presas) se describen con un sistema de ecuaciones. El diagrama de fase muestra el destino de todas las posibles condiciones iniciales.
# 
# ### Desarrollo
# **Sistemas lineales.** $\mathbf x'=A\mathbf x$ tiene solución $\mathbf x(t)=\sum c_i\mathbf v_i e^{\lambda_it}$ con autovalores $\lambda_i$ y autovectores $\mathbf v_i$ de $A$.
# 
# **Estabilidad.** Todos $\operatorname{Re}\lambda<0$: estable (atractor). Algún $\operatorname{Re}\lambda>0$: inestable. $\lambda$ complejos: espirales. Reales de signo opuesto: punto silla. En sistemas **no lineales** se linealiza con la matriz jacobiana en cada equilibrio. Ejemplos: Lotka–Volterra, SIR, osciladores acoplados; se integran con Runge–Kutta (`solve_ivp`).
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}$ tiene $\lambda=-1,-2$: nodo estable. Modelo SIR con $\beta=0{,}4$, $\gamma=0{,}1$, $I(0)=1\%$: a $t=20$ hay $41\%$ de infectados y al final $98\%$ ha pasado por la enfermedad.
# 
# #### 💬 Conversación de estudio: «Vibraciones y Laplace»
# 
# **Ingeniera Rosa:** Un resorte con masa: m y'' + c y' + k y = 0. ¿Qué ecuación característica sale?
# 
# **Aprendiz Esteban:** m r² + c r + k = 0. Según las raíces, el movimiento es subamortiguado, críticamente amortiguado o sobreamortiguado.
# 
# **Rosa:** ¿Y si hay una fuerza externa?
# 
# **Esteban:** Coeficientes indeterminados o variación de parámetros. Y la transformada de Laplace convierte la ecuación en una algebraica.
# 
# ### Conceptos clave
# 
# - $x' = Ax$
# - $x = \sum c_{i}v_{i}e^{\lambda _{i}t}$
# - $\operatorname{Re}\left(\lambda\right) < 0$ estable
# - jacobiana
# - solve_ivp
# 


import numpy as np
from scipy.integrate import solve_ivp
A = np.array([[0,1],[-2,-3]])
print("autovalores:", np.linalg.eigvals(A), "→ estable (ambos negativos)")
# modelo SIR
def sir(t, y, b=0.4, g=0.1):
    S,I,R = y; return [-b*S*I, b*S*I - g*I, g*I]
r = solve_ivp(sir, [0,100], [0.99,0.01,0.0], t_eval=[0,20,40,60,100])
for t,(S,I,R) in zip(r.t, r.y.T): print(f"t={t:5.0f}  S={S:.2f}  I={I:.2f}  R={R:.2f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# autovalores: [-1.+0.j -2.+0.j] → estable (ambos negativos)
# t=    0  S=0.99  I=0.01  R=0.00
# t=   20  S=0.22  I=0.41  R=0.37
# t=   40  S=0.03  I=0.10  R=0.87
# t=   60  S=0.02  I=0.02  R=0.96
# t=  100  S=0.02  I=0.00  R=0.98
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una espiral?
# 2. ¿Cómo se estudian los no lineales?
# 3. ¿Qué modela SIR?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Autovalores complejos
# 2. Linealizando con la jacobiana
# 3. La propagación de una epidemia
# 
# </details>
# 
# ### Problema de autoevaluación
# Si todos los autovalores tienen parte real negativa, el equilibrio es…
# - A) Indefinido
# - B) Inestable
# - C) Estable
# - D) Una silla
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las soluciones decaen a cero.
# 
# </details>

# # Bloque ED3

# ## ED3.1 · Métodos numéricos: Euler y Runge–Kutta
# 
# ### Idea intuitiva
# Cuando no hay una fórmula, caminas paso a paso: en cada punto miras la pendiente, avanzas un poquito y repites. Euler es el paso más simple; Runge–Kutta mira varias pendientes y es más preciso.
# 
# ### Desarrollo
# **Euler.** $y_{n+1}=y_n+h\,f(x_n,y_n)$, con error global $O(h)$.
# 
# **Runge–Kutta de orden 4.**
# 
# $$y_{n+1}=y_n+\frac h6\,(k_1+2k_2+2k_3+k_4),\qquad \text{error global }O(h^4).$$
# 
# Los problemas **rígidos** (*stiff*) exigen métodos implícitos (BDF, Radau); RK45 ajusta el paso para controlar el error. Se estudia la convergencia reduciendo $h$.
# 
# **Ejemplo resuelto.** $y'=y-x^2+1$, $y(0)=0{,}5$, exacta $y=(x+1)^2-0{,}5e^x$, $y(2)=5{,}305472$. Con $h=0{,}2$: error de Euler $0{,}440$, de RK4 $1{,}1\times10^{-4}$. Con $h=0{,}1$: Euler $0{,}242$ (mitad del error), RK4 $7\times10^{-6}$ (dieciseisava parte).
# 
# ### Conceptos clave
# 
# - Euler: $y_{n+1} = y_{n} + h f$
# - $RK4: (\frac{h}{6})(k_{1} + 2k_{2} + 2k_{3} + k_{4})$
# - error O(h) vs O(h⁴)
# - stiff → implícitos
# 


import math
f = lambda x,y: y - x**2 + 1    # y(0)=0.5, solución: (x+1)^2 - 0.5 e^x
exacta = lambda x: (x+1)**2 - 0.5*math.exp(x)
def euler(h):
    x,y = 0.0,0.5
    while x < 2-1e-12: y += h*f(x,y); x += h
    return y
def rk4(h):
    x,y = 0.0,0.5
    while x < 2-1e-12:
        k1=f(x,y); k2=f(x+h/2,y+h*k1/2); k3=f(x+h/2,y+h*k2/2); k4=f(x+h,y+h*k3)
        y += h*(k1+2*k2+2*k3+k4)/6; x += h
    return y
print("exacto y(2) =", round(exacta(2),6))
for h in (0.2, 0.1): print(f"h={h}: Euler error {abs(euler(h)-exacta(2)):.5f}  RK4 error {abs(rk4(h)-exacta(2)):.8f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# exacto y(2) = 5.305472
# h=0.2: Euler error 0.43969  RK4 error 0.00010895
# h=0.1: Euler error 0.24197  RK4 error 0.00000699
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un problema rígido (stiff)?
# 2. ¿Qué hace un método de paso adaptativo?
# 3. ¿Cómo se verifica convergencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno que exige métodos implícitos por escalas de tiempo muy distintas
# 2. Ajusta h según el error
# 3. Reduciendo h y viendo cómo baja el error
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué orden de error global tiene RK4?
# - A) $O(h)$
# - B) $O(h^{2})$
# - C) $O(1)$
# - D) $O(h^{4})$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Mucho más preciso que Euler.
# 
# </details>

# ## ED3.2 · Soluciones en series de potencias
# 
# ### Idea intuitiva
# Cuando una EDO no tiene solución con funciones conocidas, se escribe la solución como un polinomio infinito y se hallan sus coeficientes uno a uno.
# 
# ### Desarrollo
# **Método.** Se propone $y=\sum a_n(x-x_0)^n$, se deriva término a término, se sustituye y se iguala a cero el coeficiente de cada potencia: sale una **relación de recurrencia**. En puntos singulares regulares se usa **Frobenius**: $y=x^r\sum a_nx^n$. La solución converge dentro de su **radio de convergencia**.
# 
# **Ecuaciones famosas.** Airy ($y''-xy=0$), Legendre y Bessel (simetría cilíndrica).
# 
# **Ejemplo resuelto.** $y''+y=0$ con $y=\sum a_nx^n$ da $a_{n+2}=-\dfrac{a_n}{(n+1)(n+2)}$. Con $a_0,a_1$ libres se reconstruyen $y=a_0\left(1-\frac{x^2}2+\frac{x^4}{24}-\cdots\right)+a_1\left(x-\frac{x^3}6+\cdots\right)$, es decir $\cos x$ y $\sin x$.
# 
# ### Conceptos clave
# 
# - y $= \sum a_{n}x^{n}$
# - recurrencia de coeficientes
# - Frobenius
# - Bessel / Legendre / Airy
# 


import sympy as sp
x = sp.symbols("x"); y = sp.Function("y")
# y'' + y = 0 por series: debe reconstruir seno y coseno
sol = sp.dsolve(y(x).diff(x,2) + y(x), y(x), hint="2nd_power_series_ordinary", n=8)
print(sol)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Eq(y(x), C2*(-x**6/720 + x**4/24 - x**2/2 + 1) + C1*x*(x**4/120 - x**2/6 + 1) + O(x**8))
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el método de Frobenius?
# 2. ¿Qué ecuaciones aparecen con simetría cilíndrica?
# 3. ¿Qué es el radio de convergencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Series para puntos singulares regulares
# 2. Bessel
# 3. El intervalo donde converge la serie
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué se obtiene al sustituir la serie en la EDO?
# - A) Una relación de recurrencia para los coeficientes
# - B) Una integral
# - C) Un sistema de EDO
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Igualando potencias de x.
# 
# </details>

# ## ED3.3 · Ecuaciones en derivadas parciales: calor y onda
# 
# ### Idea intuitiva
# La temperatura en una barra depende de la posición y del tiempo; una cuerda de guitarra vibra en espacio y tiempo. Dos variables: ecuaciones en derivadas parciales.
# 
# ### Desarrollo
# **Tres EDP fundamentales.** Calor $u_t=\alpha\,u_{xx}$ (difusión); onda $u_{tt}=c^2u_{xx}$; Laplace $u_{xx}+u_{yy}=0$ (estado estacionario).
# 
# **Separación de variables.** $u=X(x)T(t)$ convierte la EDP en dos EDO. Con condiciones de frontera (Dirichlet: valor fijo; Neumann: flujo fijo) e iniciales, la barra con extremos a $0$ de longitud $L$ queda
# 
# $$u(x,t)=\sum b_n\sin\frac{n\pi x}L\,e^{-\alpha(n\pi/L)^2t}.$$
# 
# **Numérico.** Diferencias finitas explícitas son estables si $\dfrac{\alpha\,\Delta t}{\Delta x^2}\le\dfrac12$; también hay elementos finitos.
# 
# **Ejemplo resuelto.** Barra de $1$ m con $\alpha=0{,}01$ y un pulso de $100\,^\circ$C en el centro: a los $5$ s la temperatura máxima baja a $\approx22\,^\circ$C porque el calor se reparte.
# 
# ### Conceptos clave
# 
# - u_t $= \alpha u_{\mathrm{xx}}$
# - u_tt $= c^{2}u_{\mathrm{xx}}$
# - u_xx + u_yy $= 0$
# - separación de variables
# - Fourier
# - α Δt/Δx² ≤ 1/2
# 


import numpy as np
L, alpha, nx = 1.0, 0.01, 51
x = np.linspace(0,L,nx); dx = x[1]-x[0]
dt = 0.4*dx**2/alpha
u = np.where((x>0.4)&(x<0.6), 100.0, 0.0)      # pulso de calor inicial
for paso in range(int(5.0/dt)):
    u[1:-1] += alpha*dt/dx**2*(u[2:]-2*u[1:-1]+u[:-2]); u[0]=u[-1]=0
print("temperatura máxima tras 5 s:", round(u.max(),2), "°C  (el pulso de 100 °C se fue repartiendo a lo largo de la barra)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# temperatura máxima tras 5 s: 22.07 °C  (el pulso de 100 °C se fue repartiendo a lo largo de la barra)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué técnica usa X(x)T(t)?
# 2. ¿Cuál es la condición de estabilidad explícita?
# 3. ¿Qué ecuación modela una cuerda vibrante?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Separación de variables
# 2. αΔt/Δx² ≤ 1/2
# 3. La de onda
# 
# </details>
# 
# ### Problema de autoevaluación
# La ecuación del calor describe…
# - A) Difusión de temperatura
# - B) Vibraciones
# - C) Equilibrio sin tiempo
# - D) Ondas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. u_t $= \alpha u_{\mathrm{xx}}$.
# 
# </details>

# ## ED3.4 · Modelado con EDO: del problema real a la solución (visión senior)
# 
# ### Idea intuitiva
# El trabajo real no empieza con la ecuación, sino con una pregunta: ¿qué cambia, con qué rapidez y por qué? Modelar es traducir un fenómeno a matemáticas, resolver y volver a la realidad para validar.
# 
# ### Desarrollo
# **Proceso de modelado (visión profesional).**
# 
# 1. Definir variables, unidades y supuestos.
# 2. Plantear balances (masa, energía, momentum, población).
# 3. Obtener la EDO y sus condiciones iniciales.
# 4. Adimensionalizar para ver qué parámetros importan.
# 5. Resolver (analítica o numéricamente).
# 6. Analizar estabilidad y sensibilidad.
# 7. Validar con datos y estimar parámetros (mínimos cuadrados).
# 8. Comunicar los límites del modelo.
# 
# **Industria.** Reactores y tanques, estructuras, farmacocinética, epidemiología, circuitos, vehículos. Herramientas: SymPy, SciPy, MATLAB/Simulink, Modelica.
# 
# **Ejemplo resuelto (tanque con calefactor).** Balance de energía $mc\dfrac{dT}{dt}=q-UA\,(T-T_{amb})$, lineal de primer orden con constante de tiempo $\tau=\dfrac{mc}{UA}$ y temperatura final $T_\infty=T_{amb}+\dfrac q{UA}$. Se mide $T(t)$ y se ajustan $\tau$ y $T_\infty$.
# 
# #### 💬 Conversación de estudio: «Cuando no hay fórmula»
# 
# **Doctor Pablo:** Si la EDO no se resuelve de forma exacta, ¿qué haces?
# 
# **Alumna Andrea:** Métodos numéricos: Euler da pasos pequeños y Runge–Kutta es más preciso.
# 
# **Pablo:** Y para el calor y la onda, ecuaciones en derivadas parciales: la del calor describe difusión; la de onda, vibraciones.
# 
# **Andrea:** Y modelar es traducir un problema real a una ecuación, resolverla, interpretar y validar.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{variables } \text{y } \text{supuestos } \to \text{balances } \to \mathrm{EDO} + \text{condiciones } \to \text{adimensionalizar } \to \text{resolver } \to \text{estabilidad } \to \text{validar con datos}$$
# 

# ### Otro ejemplo
# 
# Ejemplo: tanque con calefactor
# Balance de energía: m·c·dT/dt = q_calefactor − U·A·(T − T_amb)
# → dT/dt = (q − UA(T − T_amb))/(m c)   (lineal de 1.er orden)
# Constante de tiempo τ = m c/(U A);
# 
# T_final = T_amb + q/(U A)
# Validar: medir T(t) y ajustar $\tau$ y T_final.

# ### Ejercicios propuestos
# 1. ¿Qué es adimensionalizar?
# 2. ¿Qué herramienta ajusta parámetros a datos?
# 3. ¿Qué es la constante de tiempo del tanque?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reescribir con variables sin unidades para ver los parámetros clave
# 2. Mínimos cuadrados
# 3. m c /(U A)
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué se hace tras resolver el modelo?
# - A) Cambiar las unidades
# - B) Validarlo con datos y revisar sus límites
# - C) Borrar los supuestos
# - D) Olvidarlo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Un modelo útil es uno contrastado.
# 
# </details>
