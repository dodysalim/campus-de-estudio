#!/usr/bin/env python
# coding: utf-8

# # Economía
# 
# Escasez y costo de oportunidad, oferta y demanda, elasticidad, consumidor, costos, mercados, teoría de juegos, PIB, inflación, Keynes, comercio y econometría básica.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **EC1**: 1. Escasez, costo de oportunidad y frontera de posibilidades; 2. Oferta, demanda y equilibrio; 3. Elasticidades; 4. Teoría del consumidor: utilidad y restricción presupuestaria
# - **EC2**: 1. Producción y costos de la empresa; 2. Competencia perfecta y monopolio; 3. Teoría de juegos y comportamiento estratégico
# - **EC3**: 1. PIB, inflación y desempleo; 2. Modelos macro: Keynes, IS–LM y política fiscal/monetaria; 3. Comercio internacional y desarrollo; 4. Econometría básica y economía aplicada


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


# # Bloque EC1

# ## EC1.1 · Escasez, costo de oportunidad y frontera de posibilidades
# 
# ### Idea intuitiva
# Tienes una hora libre: si estudias no juegas. Lo que dejas de hacer es tu costo de oportunidad. Eso es economía: elegir con recursos limitados.
# 
# ### Desarrollo
# **Definición.** La economía es la ciencia de la elección bajo **escasez**. *Microeconomía:* agentes y mercados. *Macroeconomía:* agregados (PIB, inflación, empleo). El **costo de oportunidad** es el valor de la mejor alternativa sacrificada.
# 
# **Frontera de posibilidades de producción (FPP).** Combinaciones máximas de dos bienes: puntos dentro son ineficientes, fuera inalcanzables; su forma cóncava refleja costos de oportunidad crecientes. **Ventaja comparativa:** especializarse en el bien de menor costo de oportunidad y comerciar. Análisis *positivo* (qué es) vs *normativo* (qué debería ser).
# 
# **Ejemplo resuelto.** País A produce $10$ banano o $5$ cacao por trabajador; B, $6$ o $6$. Costo de oportunidad de $1$ banano: A $=0{,}5$ cacao; B $=1$ cacao. A se especializa en banano y B en cacao.
# 
# ### Conceptos clave
# 
# - costo de oportunidad
# - FPP
# - ventaja comparativa
# - positivo vs normativo
# 


import numpy as np
# Ecuador y país B: producción máxima por trabajador (banano, cacao)
A = {"banano":10, "cacao":5}; B = {"banano":6, "cacao":6}
print("costo de oportunidad de 1 banano  A:", A["cacao"]/A["banano"], "cacao   B:", B["cacao"]/B["banano"], "cacao")
print("A se especializa en banano (menor costo de oportunidad); B en cacao")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# costo de oportunidad de 1 banano  A: 0.5 cacao   B: 1.0 cacao
# A se especializa en banano (menor costo de oportunidad); B en cacao
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué estudia la microeconomía?
# 2. ¿Qué muestra la FPP?
# 3. ¿Qué es la ventaja comparativa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Decisiones individuales y mercados
# 2. Combinaciones máximas de producción
# 3. Producir con menor costo de oportunidad
# 
# </details>
# 
# ### Problema de autoevaluación
# El costo de oportunidad es…
# - A) El precio de mercado
# - B) Un impuesto
# - C) El costo contable
# - D) La mejor alternativa sacrificada
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Lo que dejas de ganar por elegir.
# 
# </details>

# ## EC1.2 · Oferta, demanda y equilibrio
# 
# ### Idea intuitiva
# Si algo escasea, sube de precio y menos gente lo compra; si sobra, baja y más gente lo compra. El equilibrio es donde todos se ponen de acuerdo.
# 
# ### Desarrollo
# **Mercado.** *Demanda:* $Q_d=a-bP$ (pendiente negativa). *Oferta:* $Q_s=c+dP$ (pendiente positiva). **Equilibrio:** $Q_d=Q_s$. Se desplazan por ingreso, gustos, precios relacionados, expectativas, tecnología y costos. **Excedentes** del consumidor y del productor. *Precio máximo* bajo el equilibrio $\Rightarrow$ escasez; *mínimo* sobre el equilibrio $\Rightarrow$ excedente. Los impuestos reparten su carga según las elasticidades y generan pérdida de eficiencia.
# 
# **Ejemplo resuelto.** $Q_d=100-2P$, $Q_s=10+4P$: $90=6P\Rightarrow P^*=15$, $Q^*=70$. Excedente del consumidor $\tfrac12(50-15)\cdot70=1225$; del productor $\tfrac12(15+2{,}5)\cdot70=612{,}5$ (la oferta corta el eje de precios en $-2{,}5$). Con precio máximo de $10$: demanda $80$, oferta $50$, escasez de $30$.
# 
# ### Conceptos clave
# 
# - Qd = a − bP
# - $Qs = c + dP$
# - equilibrio $Qd = Qs$
# 


import numpy as np
from sympy import symbols, solve
P = symbols("P")
qd = 100 - 2*P; qs = 10 + 4*P
Pe = solve(qd-qs, P)[0]; Qe = qd.subs(P, Pe)
print("precio de equilibrio:", Pe, " cantidad:", Qe)
print("excedente del consumidor:", float(0.5*(50-Pe)*Qe), " del productor:", float(0.5*(Pe+2.5)*Qe))
print("con precio máximo de 10 → demanda", qd.subs(P,10), "oferta", qs.subs(P,10), "→ escasez de", qd.subs(P,10)-qs.subs(P,10))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# precio de equilibrio: 15  cantidad: 70
# excedente del consumidor: 1225.0  del productor: 612.5
# con precio máximo de 10 → demanda 80 oferta 50 → escasez de 30
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué desplaza la demanda?
# 2. ¿Qué es un precio máximo?
# 3. ¿Qué es el excedente del consumidor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ingreso, gustos, precios relacionados, expectativas
# 2. Un tope legal al precio
# 3. La diferencia entre lo que estaría dispuesto a pagar y lo que paga
# 
# </details>
# 
# ### Problema de autoevaluación
# Si el precio está por debajo del equilibrio…
# - A) Hay excedente
# - B) Se equilibra solo siempre
# - C) No pasa nada
# - D) Hay escasez
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. $Qd > Qs$.
# 
# </details>

# ## EC1.3 · Elasticidades
# 
# ### Idea intuitiva
# Si sube el precio del pan casi no cambias tu consumo (inelástico); si sube el de un restaurante caro, dejas de ir (elástico).
# 
# ### Desarrollo
# **Elasticidad precio de la demanda.**
# 
# $$\begin{gathered}E_d=\frac{\%\Delta Q}{\%\Delta P},\qquad |E_d|>1\ \text{elástica} \\ |E_d|<1\ \text{inelástica},\qquad |E_d|=1\ \text{unitaria}.\end{gathered}$$
# 
# Ingreso total $=PQ$: con demanda elástica, bajar el precio sube el ingreso; con inelástica, subirlo lo sube. Elasticidad ingreso (bien normal, inferior o de lujo) y cruzada (sustitutos $+$, complementos $-$). Determinantes: sustitutos disponibles, necesidad o lujo, proporción del ingreso, horizonte de tiempo.
# 
# **Ejemplo resuelto (punto medio).** $P:10\to12$, $Q:100\to85$: $E_d=\dfrac{-15/92{,}5}{2/11}=-0{,}89$, inelástica. Ingreso: $1000\to1020$.
# 
# ### Conceptos clave
# 
# - $Ed = \frac{\%\Delta Q}{\%\Delta P}$
# - ingreso $= P \cdot Q$
# - elasticidad ingreso
# - cruzada
# 


def elas(p0,q0,p1,q1):
    pm,qm = (p0+p1)/2,(q0+q1)/2
    return ((q1-q0)/qm)/((p1-p0)/pm)
E = elas(10,100,12,85)
print("elasticidad (punto medio):", round(E,2), "→", "elástica" if abs(E)>1 else "inelástica")
print("ingreso antes:", 10*100, " después:", 12*85)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# elasticidad (punto medio): -0.89 → inelástica
# ingreso antes: 1000  después: 1020
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué significa $|Ed| > 1$?
# 2. ¿Qué signo tiene la elasticidad cruzada de sustitutos?
# 3. ¿Qué es un bien inferior?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Demanda elástica
# 2. Positivo
# 3. Uno cuya demanda cae al subir el ingreso
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la demanda es inelástica y subes el precio, el ingreso total…
# - A) Baja
# - B) No cambia
# - C) Es cero
# - D) Sube
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La cantidad cae proporcionalmente menos.
# 
# </details>

# ## EC1.4 · Teoría del consumidor: utilidad y restricción presupuestaria
# 
# ### Idea intuitiva
# Con tu sueldo compras lo que más te satisface. Cada dólar extra de comida te da menos gusto que el anterior: utilidad marginal decreciente.
# 
# ### Desarrollo
# **Consumidor.** La utilidad marginal es decreciente. **Restricción presupuestaria:** $P_xx+P_yy=I$. Las curvas de indiferencia son convexas. El óptimo ocurre en la tangencia:
# 
# $$\frac{UMg_x}{P_x}=\frac{UMg_y}{P_y}.$$
# 
# Un cambio de precio produce efecto sustitución y efecto ingreso. La economía conductual estudia sesgos, aversión a las pérdidas y heurísticos.
# 
# **Ejemplo resuelto (Cobb–Douglas $U=x^{a}y^{1-a}$).** Con $a=0{,}6$ el consumidor gasta la fracción $a$ en $x$ y $1-a$ en $y$: $x=\dfrac{aI}{P_x}$, $y=\dfrac{(1-a)I}{P_y}$. Con $P_x=2$, $P_y=4$, $I=120$: $x=36$, $y=12$, gasto $=2\cdot36+4\cdot12=120$ y utilidad $36^{0,6}12^{0,4}=23{,}2$.
# 
# #### 💬 Conversación de estudio: «Escasez y elecciones»
# 
# **Profesora Gloria:** Si usas una hora en estudiar en lugar de trabajar y ganar 5 USD, ¿cuál es el costo de oportunidad?
# 
# **Alumno Santiago:** Los 5 USD a los que renuncio.
# 
# **Gloria:** Y si sube el precio de un bien, ¿qué pasa con la cantidad demandada?
# 
# **Santiago:** Baja: ley de la demanda. Y la oferta suele subir. El equilibrio está donde se cruzan.
# 
# **Gloria:** ¿Y si es un bien necesario?
# 
# **Santiago:** Su demanda es inelástica: casi no cambia al subir el precio.
# 
# ### Conceptos clave
# 
# - UMgx/Px = UMgy/Py
# - $Px \cdot x + Py \cdot y = I$
# - Cobb–Douglas $U = x^{a} y^{1 - a}$
# 


Px, Py, I, a = 2.0, 4.0, 120.0, 0.6
x = a*I/Px; y = (1-a)*I/Py
print("óptimo Cobb–Douglas: x =", x, " y =", y, " gasto =", Px*x+Py*y)
print("utilidad:", round(x**a*y**(1-a),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# óptimo Cobb–Douglas: x = 36.0  y = 12.0  gasto = 120.0
# utilidad: 23.2
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es utilidad marginal decreciente?
# 2. ¿Qué es la restricción presupuestaria?
# 3. ¿Qué estudia la economía conductual?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cada unidad adicional aporta menos satisfacción
# 2. Los límites de gasto según ingreso y precios
# 3. Los sesgos en las decisiones reales
# 
# </details>
# 
# ### Problema de autoevaluación
# En el óptimo del consumidor…
# - A) Los precios son iguales
# - B) Se gasta todo en un bien
# - C) UMg/P es igual en todos los bienes
# - D) La utilidad es cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Igualdad de utilidad marginal por dólar.
# 
# </details>

# # Bloque EC2

# ## EC2.1 · Producción y costos de la empresa
# 
# ### Idea intuitiva
# Más trabajadores producen más, pero al final se estorban entre sí: rendimientos decrecientes.
# 
# ### Desarrollo
# **Producción y costos.** $Q=f(K,L)$ con producto marginal decreciente.
# 
# $$CT=CF+CV,\qquad CMe=\frac{CT}{Q},\qquad CMg=\frac{\Delta CT}{\Delta Q}.$$
# 
# El $CMg$ corta al $CMe$ y al $CVMe$ en sus mínimos. A largo plazo hay economías y deseconomías de escala. La utilidad *económica* descuenta el costo de oportunidad (a diferencia de la contable). **Máximo beneficio:** $IMg=CMg$.
# 
# **Ejemplo resuelto** ($CF=50$, $CV=10Q+2Q^2$). $Q=1$: $CMe=62$, $CMg=12$. $Q=3$: $32{,}67$ y $20$. $Q=5$: $CMe=30{,}00$, $CMg=28$. $Q=6$: $30{,}33$ y $32$. El $CMg$ cruza al $CMe$ cerca de $Q=5{,}2$, donde $CMe$ es mínimo.
# 
# ### Conceptos clave
# 
# - $CT = CF + CV$
# - CMg $= \frac{\Delta CT}{\Delta Q}$
# - CMe = CT/Q
# - beneficio máximo: IMg = CMg
# 


import numpy as np
Q = np.arange(1,8)
CF = 50; CV = 10*Q + 2*Q**2
CT = CF + CV
CMe = CT/Q; CMg = np.diff(np.r_[CF, CT])
for q,a,m in zip(Q,CMe,CMg): print(f"Q={q}: CMe={a:6.2f}  CMg={m:6.2f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Q=1: CMe= 62.00  CMg= 12.00
# Q=2: CMe= 39.00  CMg= 16.00
# Q=3: CMe= 32.67  CMg= 20.00
# Q=4: CMe= 30.50  CMg= 24.00
# Q=5: CMe= 30.00  CMg= 28.00
# Q=6: CMe= 30.33  CMg= 32.00
# Q=7: CMe= 31.14  CMg= 36.00
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el costo marginal?
# 2. ¿Qué son economías de escala?
# 3. ¿Diferencia entre utilidad económica y contable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El costo de producir una unidad adicional
# 2. Costos medios decrecientes al crecer la producción
# 3. La económica descuenta costos de oportunidad
# 
# </details>
# 
# ### Problema de autoevaluación
# El beneficio se maximiza cuando…
# - A) $P = CF$
# - B) CMe $= 0$
# - C) IMg = CMg
# - D) CT es mínimo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El último unidad cuesta lo que ingresa.
# 
# </details>

# ## EC2.2 · Competencia perfecta y monopolio
# 
# ### Idea intuitiva
# Si hay mil vendedores iguales, nadie manda en el precio. Si hay uno solo, él lo fija.
# 
# ### Desarrollo
# **Estructuras de mercado.** *Competencia perfecta:* muchos oferentes, producto homogéneo, libre entrada; el precio es dado, $P=IMg=CMg$ y a largo plazo la utilidad económica es cero. *Monopolio:* un solo oferente con barreras; enfrenta la demanda del mercado, $IMg<P$, maximiza donde $IMg=CMg$ y cobra $P$ de la demanda: produce menos y cobra más (pérdida de eficiencia). Regulación: precio tope, costo medio, antimonopolio (Superintendencia de Control del Poder de Mercado). También oligopolio y competencia monopolística.
# 
# **Ejemplo resuelto.** $P=100-Q$, $CT=20+10Q$. Monopolio: $IMg=100-2Q=10\Rightarrow Q=45$, $P=55$, beneficio $=(55-10)\cdot45-20=2005$. Competencia: $P=CMg\Rightarrow Q=90$, $P=10$.
# 
# ### Conceptos clave
# 
# - competencia: P = CMg
# - monopolio: IMg = CMg, P > CMg
# - pérdida de eficiencia
# 


from sympy import symbols, diff, solve
Q = symbols("Q")
P = 100 - Q; CT = 20 + 10*Q
IT = P*Q; IMg = diff(IT,Q); CMg = diff(CT,Q)
Qm = solve(IMg-CMg, Q)[0]; Pm = P.subs(Q,Qm)
print("monopolio: Q =", Qm, " P =", Pm, " beneficio =", (Pm-10)*Qm-20)
Qc = solve(P-CMg, Q)[0]
print("competencia: Q =", Qc, " P =", P.subs(Q,Qc))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# monopolio: Q = 45  P = 55  beneficio = 2005
# competencia: Q = 90  P = 10
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una barrera de entrada?
# 2. ¿Por qué IMg $< P$ en un monopolio?
# 3. ¿Qué es la pérdida irrecuperable de eficiencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un obstáculo para que nuevas empresas entren al mercado
# 2. Porque para vender más debe bajar el precio a todas las unidades
# 3. El valor de las transacciones beneficiosas que no ocurren
# 
# </details>
# 
# ### Problema de autoevaluación
# Un monopolista, frente a la competencia, produce…
# - A) Menos y cobra más
# - B) Más y cobra menos
# - C) Igual
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Restringe la cantidad para subir el precio.
# 
# </details>

# ## EC2.3 · Teoría de juegos y comportamiento estratégico
# 
# ### Idea intuitiva
# Cuando mis decisiones dependen de lo que hagas tú y las tuyas de lo que haga yo, estamos en un juego.
# 
# ### Desarrollo
# **Teoría de juegos.** Un juego tiene jugadores, estrategias y pagos. **Equilibrio de Nash:** nadie gana cambiando solo su estrategia. **Dilema del prisionero:** ambos traicionan aunque cooperar sería mejor. Los juegos repetidos y la reputación facilitan la colusión. Duopolio de *Cournot* (compite en cantidades) y de *Bertrand* (en precios). También subastas, negociación y diseño de mecanismos. Las externalidades y los bienes públicos son **fallas de mercado**.
# 
# **Ejemplo resuelto** (pagos: cooperar-cooperar $(-1,-1)$; traicionar-cooperar $(0,-10)$; traicionar-traicionar $(-5,-5)$). Traicionar es la mejor respuesta sin importar lo que haga el otro, así que el único equilibrio de Nash es (traicionar, traicionar), aunque (cooperar, cooperar) da $-1$ a cada uno.
# 
# #### 💬 Conversación de estudio: «Mercados y estrategia»
# 
# **Profesor Armando:** Una empresa en competencia perfecta toma el precio del mercado; un monopolio lo fija.
# 
# **Alumna Nicole:** Y produce hasta donde el ingreso marginal iguala al costo marginal.
# 
# **Armando:** ¿Y cuando dos empresas deciden precios mirándose?
# 
# **Nicole:** Teoría de juegos: el equilibrio de Nash es donde nadie gana cambiando solo su decisión. El dilema del prisionero muestra que lo racional individual puede ser peor para ambos.
# 
# ### Conceptos clave
# 
# - equilibrio de Nash
# - dilema del prisionero
# - Cournot
# - fallas de mercado
# 


import numpy as np
A = np.array([[-1,-10],[0,-5]])   # pagos fila (cooperar, traicionar)
B = np.array([[-1,0],[-10,-5]])   # pagos columna
for i in range(2):
    for j in range(2):
        if A[i,j]==A[:,j].max() and B[i,j]==B[i,:].max(): print("equilibrio de Nash en (", ["cooperar","traicionar"][i], ",", ["cooperar","traicionar"][j], ")")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# equilibrio de Nash en ( traicionar , traicionar )
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un equilibrio de Nash?
# 2. ¿Qué es una externalidad?
# 3. ¿Qué es un bien público?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una situación donde nadie gana cambiando solo su estrategia
# 2. Un efecto sobre terceros no reflejado en precios
# 3. No excluible y no rival
# 
# </details>
# 
# ### Problema de autoevaluación
# En el dilema del prisionero, el equilibrio de Nash es…
# - A) Ambos cooperan
# - B) Nadie juega
# - C) Uno coopera
# - D) Ambos traicionan
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La traición domina.
# 
# </details>

# # Bloque EC3

# ## EC3.1 · PIB, inflación y desempleo
# 
# ### Idea intuitiva
# El PIB es el valor de todo lo producido en un país en un año; la inflación es qué tan rápido suben los precios; el desempleo, cuánta gente quiere trabajar y no puede.
# 
# ### Desarrollo
# **Macroeconomía básica.**
# 
# $$PIB=C+I+G+(X-M),\qquad \text{inflación}=\frac{IPC_t}{IPC_{t-1}}-1,\qquad PIB_{real}=\frac{PIB_{nominal}}{\text{deflactor}} .$$
# 
# Crecimiento $=$ variación del PIB real. Desempleo: PEA, tasa de desempleo, subempleo. Ciclo: expansión, pico, recesión, recuperación. Ecuador usa el dólar desde 2000: no tiene política monetaria ni tipo de cambio propios. Fuentes: Banco Central del Ecuador e INEC.
# 
# **Ejemplo resuelto.** $C=700$, $I=200$, $G=150$, $X=120$, $M=140$: $PIB=1030$. IPC $100,103,107,111$: inflación $3{,}00\%$, $3{,}88\%$, $3{,}74\%$. PIB nominal $1200$ con deflactor $1{,}20$: real $=1000$.
# 
# ### Conceptos clave
# 
# - PIB $= C + I + G + X - M$
# - inflación $= \frac{\Delta \mathrm{IPC}}{\mathrm{IPC}}$
# - PIB real = nominal/deflactor
# 


C, I, G, X, M = 700, 200, 150, 120, 140
print("PIB =", C+I+G+X-M)
ipc = [100, 103, 107, 111]
print("inflación anual:", [round((b/a-1)*100,2) for a,b in zip(ipc,ipc[1:])])
nom, defl = 1200, 1.20
print("PIB real:", nom/defl)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# PIB = 1030
# inflación anual: [3.0, 3.88, 3.74]
# PIB real: 1000.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el PIB real?
# 2. ¿Qué mide el IPC?
# 3. ¿Qué implica la dolarización?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El PIB corregido por la inflación
# 2. La variación del precio de una canasta de bienes
# 3. Que el país no emite su propia moneda
# 
# </details>
# 
# ### Problema de autoevaluación
# La fórmula del PIB por gasto es…
# - A) I + G
# - B) C + I + G + X − M
# - C) X + M
# - D) C + S
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Consumo, inversión, gasto público y exportaciones netas.
# 
# </details>

# ## EC3.2 · Modelos macro: Keynes, IS–LM y política fiscal/monetaria
# 
# ### Idea intuitiva
# Si la gente gasta menos, las empresas venden menos, despiden y se gasta aún menos. El Estado puede intervenir para romper el círculo.
# 
# ### Desarrollo
# **Modelo keynesiano.** $Y=C+I+G$ con $C=c_0+cY$ da $Y=\dfrac{c_0+I+G}{1-c}$. **Multiplicador** $=\dfrac1{1-c}$. *Política fiscal:* gasto e impuestos (déficit y deuda). *Política monetaria:* dinero y tasas (en economías no dolarizadas). **IS–LM:** equilibrio simultáneo de bienes y dinero. También: curva de Phillips, oferta y demanda agregadas, *crowding out* y estabilizadores automáticos.
# 
# **Ejemplo resuelto.** $c_0=100$, $c=0{,}8$, $I=200$, $G=300$: $Y=\dfrac{600}{0{,}2}=3000$ y multiplicador $5$. Si $G$ sube $50$: $Y=3250$, un cambio de $250=5\cdot50$.
# 
# ### Conceptos clave
# 
# - multiplicador = 1/(1−c)
# - $Y = C + I + G$
# - IS–LM
# - Phillips
# 


c0, c, I, G = 100, 0.8, 200, 300
Y = (c0 + I + G)/(1-c)
print("ingreso de equilibrio:", round(Y,1), " multiplicador:", round(1/(1-c),2))
Y2 = (c0 + I + G + 50)/(1-c)
print("si G sube 50 → Y =", round(Y2,1), " (cambio", round(Y2-Y,1), ")")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ingreso de equilibrio: 3000.0  multiplicador: 5.0
# si G sube 50 → Y = 3250.0  (cambio 250.0 )
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la propensión marginal a consumir?
# 2. ¿Qué es el crowding out?
# 3. ¿Qué muestra la curva de Phillips?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La fracción de un ingreso adicional que se consume
# 2. El desplazamiento de inversión privada por gasto público
# 3. La relación entre inflación y desempleo
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la propensión marginal a consumir es 0,8, el multiplicador es…
# - A) 0,2
# - B) 1,25
# - C) 5
# - D) 0,8
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 1/(1−0,8).
# 
# </details>

# ## EC3.3 · Comercio internacional y desarrollo
# 
# ### Idea intuitiva
# Los países comercian porque cada uno produce mejor algunas cosas; ambos ganan, aunque no todos dentro del país ganan igual.
# 
# ### Desarrollo
# **Comercio.** Ventaja comparativa (Ricardo) y dotaciones factoriales (Heckscher–Ohlin). Aranceles, cuotas y subsidios protegen a los productores locales a costa de los consumidores. Balanza comercial $=X-M$ y balanza de pagos. Con dolarización el tipo de cambio nominal es fijo y el real varía con la inflación relativa.
# 
# **Desarrollo.** Crecimiento, desigualdad (**coeficiente de Gini**, de $0$ a $1$), pobreza, capital humano, instituciones y productividad. La dependencia de materias primas (petróleo, banano, camarón) exige diversificar.
# 
# **Ejemplo resuelto.** Gini de $\{10,10,10,10,10\}$ $=0$ (igualdad total); de $\{1,1,2,3,50\}$ $=0{,}702$ (muy desigual). Con $X=120$ y $M=140$ la balanza comercial es $-20$.
# 
# ### Conceptos clave
# 
# - ventaja comparativa
# - arancel
# - balanza comercial
# - Gini
# - diversificación
# 


import numpy as np
def gini(x):
    x = np.sort(np.array(x,float)); n=len(x)
    return (2*np.sum((np.arange(1,n+1))*x)/(n*x.sum())) - (n+1)/n
print("Gini sociedad igualitaria:", round(gini([10,10,10,10,10]),3))
print("Gini sociedad desigual:", round(gini([1,1,2,3,50]),3))
X, M = 120, 140
print("balanza comercial:", X-M)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Gini sociedad igualitaria: 0.0
# Gini sociedad desigual: 0.702
# balanza comercial: -20
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide el índice de Gini?
# 2. ¿Qué es la balanza comercial?
# 3. ¿Por qué conviene diversificar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La desigualdad de ingresos
# 2. Exportaciones menos importaciones
# 3. Para depender menos de pocos productos
# 
# </details>
# 
# ### Problema de autoevaluación
# Un arancel…
# - A) Abarata lo importado
# - B) Elimina el comercio siempre
# - C) Es un subsidio
# - D) Encarece lo importado
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Es un impuesto a las importaciones.
# 
# </details>

# ## EC3.4 · Econometría básica y economía aplicada
# 
# ### Idea intuitiva
# Los economistas usan datos para comprobar qué relaciones existen: por ejemplo, cuánto sube el consumo cuando sube el ingreso.
# 
# ### Desarrollo
# **Regresión por MCO.** $y=\beta_0+\beta_1x+\varepsilon$. Se interpreta $\beta$, $R^2$ y la significancia ($t$, valor $p$). Supuestos de Gauss–Markov; problemas típicos: heterocedasticidad, multicolinealidad, endogeneidad. **Series de tiempo:** tendencia, estacionalidad, estacionariedad, ARIMA. **Causalidad:** experimentos, diferencias en diferencias, variables instrumentales. Evaluación de políticas y análisis costo–beneficio. Herramientas: Python, R, Stata.
# 
# **Ejemplo resuelto.** Con $100$ hogares simulados donde el consumo real es $80+0{,}7\times$ ingreso más ruido, el ajuste recupera una propensión marginal a consumir $\hat\beta_1\approx0{,}695$, intercepto $\approx80{,}9$ y $R^2=0{,}974$.
# 
# #### 💬 Conversación de estudio: «La economía en grande»
# 
# **Analista Beatriz:** El PIB mide el valor de los bienes y servicios finales producidos; la inflación es el aumento sostenido de precios.
# 
# **Estudiante Felipe:** ¿Y cómo reacciona el gobierno en una recesión?
# 
# **Beatriz:** Política fiscal, con más gasto o menos impuestos, y política monetaria, con tasas más bajas (aunque en Ecuador, con dolarización, el banco central no emite moneda propia).
# 
# **Felipe:** ¿Y el comercio?
# 
# **Beatriz:** La ventaja comparativa explica por qué conviene especializarse e intercambiar.
# 
# ### Conceptos clave
# 
# - y $= \beta 0 + \beta 1x + \varepsilon$
# - $R^{2}$
# - MCO
# - diferencias en diferencias
# 


import numpy as np
rng = np.random.default_rng(0)
ingreso = rng.uniform(300, 2000, 100)
consumo = 80 + 0.7*ingreso + rng.normal(0, 60, 100)
b1, b0 = np.polyfit(ingreso, consumo, 1)
pred = b0 + b1*ingreso
r2 = 1 - ((consumo-pred)**2).sum()/((consumo-consumo.mean())**2).sum()
print("propensión marginal a consumir ≈", round(float(b1),3), " intercepto ≈", round(float(b0),1), " R² =", round(float(r2),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# propensión marginal a consumir ≈ 0.695  intercepto ≈ 80.9  R² = 0.974
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué estima MCO?
# 2. ¿Qué es endogeneidad?
# 3. ¿Para qué sirve diferencias en diferencias?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Los coeficientes que minimizan la suma de errores al cuadrado
# 2. Cuando la variable explicativa se correlaciona con el error
# 3. Para estimar efectos causales de una política
# 
# </details>
# 
# ### Problema de autoevaluación
# El R² mide…
# - A) El error
# - B) La proporción de variación explicada por el modelo
# - C) El p-valor
# - D) La pendiente
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Qué tanto explica el modelo.
# 
# </details>
