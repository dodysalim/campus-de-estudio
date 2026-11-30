#!/usr/bin/env python
# coding: utf-8

# # Fundamentos de Producción
# 
# Sistemas productivos, métodos y tiempos, capacidad, pronósticos, inventarios, MRP, programación, calidad, Lean y Six Sigma, mantenimiento y cadena de suministro.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **PR1**: 1. Qué es un sistema de producción; 2. Estudio de métodos y medición del trabajo; 3. Capacidad, cuellos de botella y balance de línea
# - **PR2**: 1. Pronóstico de la demanda; 2. Gestión de inventarios: EOQ y punto de reorden; 3. Planificación agregada y MRP; 4. Programación de operaciones y secuenciación
# - **PR3**: 1. Control de calidad y gráficos de control; 2. Lean manufacturing y Six Sigma; 3. Mantenimiento y confiabilidad; 4. Cadena de suministro y producción senior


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


# # Bloque PR1

# ## PR1.1 · Qué es un sistema de producción
# 
# ### Idea intuitiva
# Una fábrica de pan: entra harina, agua y trabajo; sale pan. Producir es transformar entradas en salidas que valen más.
# 
# ### Desarrollo
# **Sistema productivo.** Entradas (materiales, mano de obra, energía, información) → proceso de transformación → salidas (bienes o servicios), con retroalimentación y control.
# 
# **Tipos de sistema.** Por proyecto, por lotes (*job shop*), en línea (repetitivo) y continuo. Según la respuesta a la demanda: para inventario (**MTS**), bajo pedido (**MTO**) o ensamble bajo pedido (**ATO**).
# 
# $$\text{Productividad}=\frac{\text{salidas}}{\text{entradas}} .$$
# 
# *Eficiencia* es hacer bien las cosas; *eficacia*, hacer las cosas correctas. La **cadena de valor** ordena las actividades que agregan valor. Industria 4.0: sensores, datos y automatización.
# 
# **Ejemplo resuelto.** $1200$ unidades con $5$ personas en $160$ h: $\dfrac{1200}{800}=1{,}5$ u por hora-hombre. Con $1500$ unidades: $1{,}875$, una mejora de $25\%$.
# 
# ### Conceptos clave
# 
# - productividad = salidas/entradas
# - MTS/MTO
# - cadena de valor
# 


salidas, horas, personas = 1200, 160, 5
print("productividad:", salidas/(horas*personas), "unidades por hora-hombre")
print("si sube a 1500 unidades:", 1500/(horas*personas), "→ mejora de", round((1500/1200-1)*100,1), "%")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# productividad: 1.5 unidades por hora-hombre
# si sube a 1500 unidades: 1.875 → mejora de 25.0 %
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es producción bajo pedido?
# 2. ¿Diferencia entre eficiencia y eficacia?
# 3. ¿Qué es un proceso continuo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Se fabrica cuando el cliente ordena
# 2. Eficiencia: hacer bien las cosas con pocos recursos; eficacia: lograr el objetivo
# 3. Uno sin interrupciones, como la refinería
# 
# </details>
# 
# ### Problema de autoevaluación
# Productividad es…
# - A) Costos fijos
# - B) Entradas / salidas
# - C) Salidas / entradas
# - D) Ventas / costos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Qué se obtiene por cada recurso.
# 
# </details>

# ## PR1.2 · Estudio de métodos y medición del trabajo
# 
# ### Idea intuitiva
# Antes de hacer más rápido hay que medir cuánto tarda cada paso y quitar lo que sobra.
# 
# ### Desarrollo
# **Estudio de métodos.** Diagramas de proceso (operaciones, flujo, recorrido); se separan actividades que agregan valor de las que son desperdicio.
# 
# **Medición del trabajo.** Con cronómetro se obtiene el tiempo observado (TO), se aplica la valoración del ritmo y los suplementos:
# 
# $$TN=TO\times\text{ritmo},\qquad TE=TN\,(1+\text{suplementos}).$$
# 
# También hay muestreo del trabajo y tiempos predeterminados (MTM). El tiempo estándar sirve para planificar, costear y pagar incentivos; la ergonomía y la seguridad forman parte del estudio.
# 
# **Ejemplo resuelto.** Mediciones $1{,}2;\,1{,}1;\,1{,}3;\,1{,}2;\,1{,}15$ min: $TO=1{,}19$; con ritmo $1{,}05$, $TN=1{,}25$; con suplementos $14\%$, $TE=1{,}424$ min. Producción estándar: $\dfrac{60}{1{,}424}=42{,}1$ u/h.
# 
# ### Conceptos clave
# 
# - TN = TO·ritmo
# - TE = TN·(1+suplementos)
# - diagrama de flujo
# 


import numpy as np
med = [1.2, 1.1, 1.3, 1.2, 1.15]
TO = np.mean(med); ritmo = 1.05; sup = 0.14
TN = TO*ritmo; TE = TN*(1+sup)
print("tiempo observado:", round(float(TO),3), " normal:", round(float(TN),3), " estándar:", round(float(TE),3), "min")
print("producción por hora (estándar):", round(60/TE,1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# tiempo observado: 1.19  normal: 1.25  estándar: 1.424 min
# producción por hora (estándar): 42.1
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el tiempo normal?
# 2. ¿Para qué sirve un diagrama de flujo?
# 3. ¿Qué es el muestreo del trabajo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El observado ajustado por el ritmo del operario
# 2. Para ver pasos, esperas y transportes
# 3. Observaciones aleatorias para estimar proporciones de actividades
# 
# </details>
# 
# ### Problema de autoevaluación
# El tiempo estándar incluye…
# - A) Solo el observado
# - B) Ventas
# - C) Ninguno
# - D) Suplementos por fatiga y necesidades
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. TN por (1 + suplementos).
# 
# </details>

# ## PR1.3 · Capacidad, cuellos de botella y balance de línea
# 
# ### Idea intuitiva
# Una cadena es tan rápida como su eslabón más lento. Ese eslabón es el cuello de botella.
# 
# ### Desarrollo
# **Capacidad.** Es la producción máxima por unidad de tiempo. En un proceso en serie la fija la estación más lenta: el **cuello de botella**. Utilización $=\dfrac{\text{real}}{\text{capacidad}}$.
# 
# **Balance de línea.**
# 
# $$\text{ciclo}=\frac{\text{tiempo disponible}}{\text{demanda}},\qquad n_{min}=\left\lceil\frac{\sum T}{\text{ciclo}}\right\rceil,\qquad \text{eficiencia}=\frac{\sum T}{n\cdot\text{ciclo}} .$$
# 
# **Teoría de restricciones:** identificar, explotar, subordinar y elevar la restricción. **Ley de Little:** $L=\lambda W$ (WIP $=$ tasa $\times$ tiempo de flujo).
# 
# **Ejemplo resuelto.** Tareas $0{,}5;\,0{,}8;\,0{,}4;\,0{,}6;\,0{,}6$ min ($\sum=2{,}9$), $450$ min para $600$ u: ciclo $0{,}75$ min; $n=\lceil3{,}87\rceil=4$; eficiencia $\frac{2{,}9}{3}=96{,}7\%$. Estaciones $4,6,5$ min: cuello de $6$ min, capacidad $10$ u/h. Con $10$ u/h y $0{,}5$ h de flujo, WIP $=5$.
# 
# #### 💬 Conversación de estudio: «Producción y cuellos de botella»
# 
# **Ingeniera Teresa:** La estación 1 procesa 60 piezas por hora, la 2 procesa 40 y la 3, 50. ¿Cuál es la capacidad de la línea?
# 
# **Practicante Joel:** 40 piezas por hora: la estación 2 es el cuello de botella.
# 
# **Teresa:** ¿Qué ganamos mejorando la estación 1?
# 
# **Joel:** Nada, porque la línea no pasa de lo que da la 2. Hay que mejorar el cuello o balancear las tareas. Y la medición del trabajo da los tiempos estándar.
# 
# ### Conceptos clave
# 
# - ciclo = disponible/demanda
# - estaciones = ΣT/ciclo
# - eficiencia
# - Ley de Little $L = \lambda W$
# 


import math
tareas = [0.5, 0.8, 0.4, 0.6, 0.6]  # minutos
disp, dem = 450, 600
ciclo = disp/dem
n = math.ceil(sum(tareas)/ciclo)
print("tiempo de ciclo:", ciclo, "min  estaciones mínimas:", n, " eficiencia:", round(sum(tareas)/(n*ciclo)*100,1), "%")
est = [4.0, 6.0, 5.0]   # min/unidad por estación
print("cuello de botella:", max(est), "min → capacidad", round(60/max(est),1), "u/h")
print("WIP (Little) con 10 u/h y 0,5 h de flujo:", 10*0.5)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# tiempo de ciclo: 0.75 min  estaciones mínimas: 4  eficiencia: 96.7 %
# cuello de botella: 6.0 min → capacidad 10.0 u/h
# WIP (Little) con 10 u/h y 0,5 h de flujo: 5.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué dice la Ley de Little?
# 2. ¿Qué es el tiempo de ciclo?
# 3. ¿Qué propone la teoría de restricciones?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. WIP = tasa de salida × tiempo de flujo
# 2. El tiempo entre unidades terminadas, según la demanda
# 3. Mejorar primero el cuello de botella
# 
# </details>
# 
# ### Problema de autoevaluación
# La capacidad de un proceso en serie está dada por…
# - A) El promedio
# - B) La estación más lenta
# - C) La suma
# - D) La más rápida
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El cuello de botella.
# 
# </details>

# # Bloque PR2

# ## PR2.1 · Pronóstico de la demanda
# 
# ### Idea intuitiva
# Para saber cuánto producir, primero hay que estimar cuánto se va a vender.
# 
# ### Desarrollo
# **Pronóstico.** Cualitativos (juicio, Delphi) y cuantitativos: promedio móvil, **suavizamiento exponencial**, tendencia y estacionalidad (Holt–Winters), regresión.
# 
# $$F_{t+1}=\alpha A_t+(1-\alpha)F_t .$$
# 
# **Errores:** $MAD=\overline{|A-F|}$, $MSE$, $MAPE=\overline{|A-F|/A}$ y sesgo. Se escoge el método de menor error en datos de prueba, según el horizonte (corto, mediano, largo); se coordina con ventas (S&OP).
# 
# **Ejemplo resuelto.** Demanda $120,130,125,140,150,145$ con $\alpha=0{,}4$: pronósticos $120;\,120;\,124;\,124{,}4;\,130{,}6;\,138{,}4$. $MAD=8{,}76$; $MAPE=6{,}18\%$. Siguiente periodo: $0{,}4\cdot145+0{,}6\cdot138{,}4=141{,}0$.
# 
# ### Conceptos clave
# 
# - F_{t+1} $= \alpha A_{t} + (1 - \alpha)F_{t}$
# - MAD
# - MAPE
# - promedio móvil
# 


import numpy as np
d = np.array([120,130,125,140,150,145])
al = 0.4
F = [d[0]]
for a in d[:-1]: F.append(al*a + (1-al)*F[-1])
F = np.array(F)
print("pronóstico suavizado:", np.round(F,1))
print("MAD:", round(float(np.mean(abs(d-F))),2), " MAPE:", round(float(np.mean(abs(d-F)/d)*100),2), "%")
print("próximo periodo:", round(float(al*d[-1]+(1-al)*F[-1]),1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# pronóstico suavizado: [120.  120.  124.  124.4 130.6 138.4]
# MAD: 8.76  MAPE: 6.18 %
# próximo periodo: 141.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué hace el parámetro $\alpha$?
# 2. ¿Qué es S&OP?
# 3. ¿Qué es la estacionalidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pondera la información más reciente
# 2. Planificación de ventas y operaciones
# 3. Patrones que se repiten en periodos fijos
# 
# </details>
# 
# ### Problema de autoevaluación
# MAD mide…
# - A) El costo
# - B) La tendencia
# - C) El error absoluto medio
# - D) El inventario
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Promedio de los errores absolutos.
# 
# </details>

# ## PR2.2 · Gestión de inventarios: EOQ y punto de reorden
# 
# ### Idea intuitiva
# Pedir mucho cuesta almacenaje; pedir poco cuesta muchos pedidos. Hay un tamaño de pedido que minimiza el total.
# 
# ### Desarrollo
# **Costos.** De pedir ($S$), de mantener ($H=ic$) y de faltante.
# 
# $$EOQ=\sqrt{\frac{2DS}{H}},\qquad \text{costo total}=\frac DQ\,S+\frac Q2\,H,\qquad ROP=d\,L+SS,\qquad SS=z\,\sigma\sqrt L .$$
# 
# Sistemas $Q$ (cantidad fija) y $P$ (periodo fijo); clasificación ABC; *just in time*; nivel de servicio.
# 
# **Ejemplo resuelto.** $D=12\,000$, $S=\$50$, $H=\$2{,}4$: $EOQ=\sqrt{\frac{2\cdot12\,000\cdot50}{2{,}4}}=707{,}1$; $17$ pedidos al año; costo $\$1697{,}1$. Con demanda de $40$/día, $L=5$ días, $\sigma=6$, $z=1{,}65$: $SS=22{,}1$ y $ROP=200+22{,}1=222{,}1$.
# 
# ### Conceptos clave
# 
# - EOQ $= \sqrt{\frac{2DS}{H}}$
# - ROP $= d \cdot L + SS$
# - $SS = z\sigma \sqrt{L}$
# - ABC
# 


import math
D, S, H = 12000, 50, 2.4
Q = math.sqrt(2*D*S/H)
print("EOQ:", round(Q,1), " pedidos/año:", round(D/Q,1), " costo total:", round(D/Q*S+Q/2*H,1))
d_dia, L, sig, z = 40, 5, 6, 1.65
ss = z*sig*math.sqrt(L)
print("stock de seguridad:", round(ss,1), " punto de reorden:", round(d_dia*L+ss,1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# EOQ: 707.1  pedidos/año: 17.0  costo total: 1697.1
# stock de seguridad: 22.1  punto de reorden: 222.1
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el stock de seguridad?
# 2. ¿Qué es la clasificación ABC?
# 3. ¿Qué es just in time?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Inventario extra para cubrir variabilidad
# 2. Clasificar artículos por importancia en valor
# 3. Recibir los materiales justo cuando se necesitan
# 
# </details>
# 
# ### Problema de autoevaluación
# El EOQ minimiza…
# - A) La demanda
# - B) El inventario siempre
# - C) El costo total de pedir y mantener
# - D) Las ventas
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Balance entre pedir y almacenar.
# 
# </details>

# ## PR2.3 · Planificación agregada y MRP
# 
# ### Idea intuitiva
# Para armar un auto necesitas saber cuántos tornillos, ruedas y motores pedir y cuándo.
# 
# ### Desarrollo
# **Planificación agregada.** Se ajusta la capacidad (horas extra, subcontratación, turnos) o la demanda (precios, promociones) para cubrir la demanda esperada. Resultado: el **plan maestro** (MPS).
# 
# **MRP.** Con el MPS, la lista de materiales (BOM) y el inventario se calcula:
# 
# $$\text{necesidades netas}=\text{brutas}-\text{inventario disponible}-\text{recepciones},$$
# 
# y las órdenes se desfasan por el *lead time*. Reglas de lote: lote por lote, EOQ. MRP II y ERP integran capacidad, finanzas y compras.
# 
# **Ejemplo resuelto.** Brutas $0,30,0,50,20,0$ con $40$ en inventario y $lead=1$: las $30$ del periodo 2 se cubren con inventario (quedan $10$); en el periodo 4 faltan $50-10=40$; en el 5, $20$. Netas: $0,0,0,40,20,0$. Órdenes planificadas (un periodo antes): $0,0,40,20,0,0$.
# 
# ### Conceptos clave
# 
# - necesidades netas = brutas − inventario − recepciones
# - BOM
# - lead time
# - MRP II
# 


brutas = [0, 30, 0, 50, 20, 0]
onhand = 40; lead = 1
neto = []; inv = onhand
for b in brutas:
    n = max(0, b - inv); inv = max(0, inv - b)
    neto.append(n)
print("necesidades netas:", neto)
ordenes = neto[lead:] + [0]*lead
print("órdenes planificadas (desfasadas 1 periodo):", ordenes)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# necesidades netas: [0, 0, 0, 40, 20, 0]
# órdenes planificadas (desfasadas 1 periodo): [0, 0, 40, 20, 0, 0]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la lista de materiales?
# 2. ¿Qué es el lead time?
# 3. ¿Qué es ERP?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El detalle de componentes de un producto
# 2. El tiempo entre ordenar y recibir
# 3. Sistema integrado de planificación de recursos
# 
# </details>
# 
# ### Problema de autoevaluación
# El MRP calcula…
# - A) Los impuestos
# - B) Solo precios
# - C) Qué, cuánto y cuándo ordenar de cada componente
# - D) La publicidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. A partir de la lista de materiales y el MPS.
# 
# </details>

# ## PR2.4 · Programación de operaciones y secuenciación
# 
# ### Idea intuitiva
# Con varias órdenes y una máquina, el orden en que las hagas cambia cuánto esperan los clientes.
# 
# ### Desarrollo
# **Reglas de secuenciación.** FIFO; **SPT** (menor tiempo de proceso primero: minimiza el tiempo medio de flujo); **EDD** (fecha de entrega más próxima: minimiza el retraso máximo). Medidas: tiempo de flujo, retraso, número de trabajos tardíos. **Regla de Johnson** para dos máquinas (minimiza el *makespan*). Se usan diagramas de Gantt, programación finita y heurísticas.
# 
# **Ejemplo resuelto** (tiempo, entrega): A$(5,6)$, B$(2,15)$, C$(8,20)$, D$(3,9)$. SPT: B, D, A, C; flujo medio $8{,}75$; retraso total $4$. EDD: A, D, B, C; flujo medio $10{,}25$; retraso total $0$. SPT es más rápido en promedio; EDD cumple todas las fechas.
# 
# #### 💬 Conversación de estudio: «Planificar»
# 
# **Jefe Raúl:** Demanda anual de 1 200 unidades, costo por pedido 50 USD y costo anual de mantener una unidad 3 USD. ¿Cuánto pedir?
# 
# **Analista Ana:** EOQ = √(2·D·S/H) = √(2·1 200·50/3) = 200 unidades.
# 
# **Raúl:** ¿Cuándo hago el pedido?
# 
# **Ana:** En el punto de reorden: demanda durante el tiempo de entrega más un stock de seguridad.
# 
# ### Conceptos clave
# 
# - SPT
# - EDD
# - makespan
# - Johnson
# - Gantt
# 


trabajos = {"A":(5,6),"B":(2,15),"C":(8,20),"D":(3,9)}  # (tiempo, entrega)
for nombre, key in (("SPT",lambda x:x[1][0]),("EDD",lambda x:x[1][1])):
    ord_ = sorted(trabajos.items(), key=key)
    t=0; flujo=0; tard=0
    for n,(p,d) in ord_:
        t+=p; flujo+=t; tard+=max(0,t-d)
    print(nombre, [n for n,_ in ord_], " flujo medio:", flujo/len(ord_), " retraso total:", tard)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# SPT ['B', 'D', 'A', 'C']  flujo medio: 8.75  retraso total: 4
# EDD ['A', 'D', 'B', 'C']  flujo medio: 10.25  retraso total: 0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué hace EDD?
# 2. ¿Qué es makespan?
# 3. ¿Para qué sirve un diagrama de Gantt?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Prioriza fechas de entrega próximas
# 2. El tiempo total para terminar todos los trabajos
# 3. Para visualizar la programación en el tiempo
# 
# </details>
# 
# ### Problema de autoevaluación
# La regla SPT minimiza…
# - A) La calidad
# - B) El tiempo medio de flujo
# - C) El inventario
# - D) El retraso máximo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Procesa lo corto primero.
# 
# </details>

# # Bloque PR3

# ## PR3.1 · Control de calidad y gráficos de control
# 
# ### Idea intuitiva
# No basta con revisar el producto final: hay que vigilar el proceso para que no se salga de lo normal.
# 
# ### Desarrollo
# **Calidad** es cumplir requisitos y satisfacer al cliente. En el **control estadístico de procesos** se distinguen causas comunes y especiales. Gráfico $\bar X$–$R$: límites $\bar{\bar X}\pm A_2\bar R$.
# 
# $$C_p=\frac{LES-LEI}{6\sigma},\qquad C_{pk}=\min\left(\frac{LES-\mu}{3\sigma},\frac{\mu-LEI}{3\sigma}\right) .$$
# 
# Un proceso se considera capaz si $C_p\ge1{,}33$. Herramientas: Pareto, Ishikawa, histogramas, hojas de verificación, muestreo de aceptación; norma ISO 9001.
# 
# **Ejemplo resuelto.** Especificación $49$–$51$, $\mu=50{,}1$, $\sigma=0{,}35$: $C_p=\frac{2}{2{,}1}=0{,}95$; $C_{pk}=\min(0{,}857;\,1{,}048)=0{,}86$. No es capaz, y además está descentrado. Límites de control de la media con $n=5$: $50{,}1\pm\frac{3\cdot0{,}35}{\sqrt5}=[49{,}63;\ 50{,}57]$.
# 
# ### Conceptos clave
# 
# - LC = X̄ $\pm A2 \cdot \bar{R}$
# - $Cp = \frac{\mathrm{LES} - \mathrm{LEI}}{6\sigma }$
# - Cpk
# 


import numpy as np
rng = np.random.default_rng(1)
mu, sig, LEI, LES = 50.1, 0.35, 49, 51
Cp = (LES-LEI)/(6*sig); Cpk = min((LES-mu)/(3*sig), (mu-LEI)/(3*sig))
print("Cp =", round(Cp,2), " Cpk =", round(Cpk,2))
m = rng.normal(mu, sig/np.sqrt(5), 20)
LC = mu; ls = mu+3*sig/np.sqrt(5); li = mu-3*sig/np.sqrt(5)
print("límites de control: [", round(li,3), ",", round(ls,3), "]  puntos fuera:", int(((m>ls)|(m<li)).sum()))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Cp = 0.95  Cpk = 0.86
# límites de control: [ 49.63 , 50.57 ]  puntos fuera: 0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una causa especial?
# 2. ¿Qué es un diagrama de Pareto?
# 3. ¿Qué es ISO 9001?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una variación inusual con origen identificable
# 2. Un gráfico que prioriza las pocas causas más frecuentes
# 3. Norma de sistemas de gestión de calidad
# 
# </details>
# 
# ### Problema de autoevaluación
# Un Cpk bajo indica…
# - A) Proceso perfecto
# - B) Más ventas
# - C) Menos costo
# - D) Proceso descentrado o con mucha variación
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Se acerca a un límite o varía mucho.
# 
# </details>

# ## PR3.2 · Lean manufacturing y Six Sigma
# 
# ### Idea intuitiva
# Lean elimina desperdicios; Six Sigma reduce la variación. Juntos hacen procesos rápidos y confiables.
# 
# ### Desarrollo
# **Lean.** Valor definido por el cliente; **siete desperdicios** (sobreproducción, esperas, transporte, sobreprocesamiento, inventario, movimientos, defectos); 5S, *kanban* (sistema *pull*), SMED, *heijunka*, *jidoka*, mapa de flujo de valor (VSM) y *kaizen*.
# 
# **Six Sigma.** DMAIC: definir, medir, analizar, mejorar, controlar. Meta: $3{,}4$ defectos por millón.
# 
# $$OEE=D\times R\times C,\qquad DPMO=\frac{\text{defectos}}{\text{unidades}\times\text{oportunidades}}\times10^6 .$$
# 
# **Ejemplo resuelto.** Disponibilidad $0{,}90$, rendimiento $0{,}95$, calidad $0{,}98$: $OEE=0{,}838$. $45$ defectos en $5000$ unidades con $4$ oportunidades: $DPMO=2250$, nivel sigma $\approx4{,}34$ (con el desplazamiento convencional de $1{,}5$).
# 
# ### Conceptos clave
# 
# - OEE $= D \times R \times C$
# - DPMO = defectos/(unidades·oportunidades)·10⁶
# - DMAIC
# - kanban
# 


disp, rend, cal = 0.90, 0.95, 0.98
print("OEE =", round(disp*rend*cal,3))
def_, un, op = 45, 5000, 4
dpmo = def_/(un*op)*1e6
print("DPMO =", dpmo)
from scipy.stats import norm
print("nivel sigma ≈", round(float(norm.ppf(1-dpmo/1e6))+1.5,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# OEE = 0.838
# DPMO = 2250.0
# nivel sigma ≈ 4.34
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuáles son los siete desperdicios?
# 2. ¿Qué es DMAIC?
# 3. ¿Qué es 5S?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sobreproducción, esperas, transporte, sobreprocesamiento, inventario, movimientos, defectos
# 2. Definir, medir, analizar, mejorar y controlar
# 3. Organización: clasificar, ordenar, limpiar, estandarizar, disciplina
# 
# </details>
# 
# ### Problema de autoevaluación
# El kanban es un sistema…
# - A) Push (empujar)
# - B) De ventas
# - C) Financiero
# - D) Pull (jalar)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Produce solo cuando el cliente consume.
# 
# </details>

# ## PR3.3 · Mantenimiento y confiabilidad
# 
# ### Idea intuitiva
# Una máquina que se avería frena toda la fábrica. Mantener a tiempo cuesta menos que reparar de emergencia.
# 
# ### Desarrollo
# **Tipos de mantenimiento.** Correctivo, preventivo (por calendario), predictivo (por condición: vibración, termografía) y TPM.
# 
# $$R(t)=e^{-\lambda t},\qquad MTBF=\frac1\lambda,\qquad A=\frac{MTBF}{MTBF+MTTR}.$$
# 
# Sistemas en **serie:** $R=\prod R_i$; en **paralelo:** $R=1-\prod(1-R_i)$. Herramientas: AMEF y análisis de causa raíz; se evalúa el costo del ciclo de vida.
# 
# **Ejemplo resuelto.** $MTBF=500$ h, $MTTR=10$ h: disponibilidad $\frac{500}{510}=0{,}980$. $R(100\ \mathrm h)=e^{-0{,}2}=0{,}819$. Tres componentes con $0{,}95;\,0{,}90;\,0{,}98$: en serie $0{,}838$; en paralelo $0{,}9999$.
# 
# ### Conceptos clave
# 
# - $R(t) = e^{- \lambda t}$
# - MTBF $= \frac{1}{\lambda }$
# - A = MTBF/(MTBF+MTTR)
# - serie ΠRi
# - paralelo 1−Π(1−Ri)
# 


import math
MTBF, MTTR = 500, 10
print("disponibilidad:", round(MTBF/(MTBF+MTTR),4))
lam = 1/MTBF
print("R(100 h) =", round(math.exp(-lam*100),4))
R = [0.95, 0.9, 0.98]
serie = math.prod(R); par = 1-math.prod(1-r for r in R)
print("serie:", round(serie,4), " paralelo:", round(par,5))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# disponibilidad: 0.9804
# R(100 h) = 0.8187
# serie: 0.8379  paralelo: 0.9999
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es mantenimiento predictivo?
# 2. ¿Qué es el AMEF?
# 3. ¿Cuál es más confiable, serie o paralelo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El basado en la condición del equipo
# 2. Un análisis de modos y efectos de falla
# 3. El paralelo
# 
# </details>
# 
# ### Problema de autoevaluación
# La disponibilidad se calcula como…
# - A) 1/MTTR
# - B) MTTR/MTBF
# - C) MTBF/(MTBF+MTTR)
# - D) $\lambda \cdot t$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Tiempo operando sobre el total.
# 
# </details>

# ## PR3.4 · Cadena de suministro y producción senior
# 
# ### Idea intuitiva
# La cadena de suministro conecta proveedores, fábricas, almacenes y clientes. Un jefe de producción senior la gestiona de punta a punta.
# 
# ### Desarrollo
# **Cadena de suministro.** Aprovisionamiento, producción, distribución y logística inversa. **Efecto látigo:** la variabilidad se amplifica hacia atrás. Estrategias: JIT, postergación, almacenes centralizados, *outsourcing*, abastecimiento dual. Indicadores: *fill rate*, rotación, OEE, costo por unidad, **OTIF**. Gestión de riesgos (proveedores, logística, geopolítica), sostenibilidad y economía circular. Digitalización: ERP, MES, gemelos digitales, analítica e IoT.
# 
# **Tablero (ejemplo).**
# 
# | Indicador | Actual | Meta |
# |---|---|---|
# | OEE | $78\%$ | $85\%$ |
# | OTIF | $94\%$ | $98\%$ |
# | Rotación de inventario | $8{,}2$/año | — |
# | Costo por unidad | $\$12{,}40$ | — |
# 
# *Acción:* atacar las paradas no planificadas y la variabilidad del proveedor C.
# 
# #### 💬 Conversación de estudio: «Calidad y Lean»
# 
# **Gerente Nelly:** Los tornillos varían de longitud. ¿Cómo sabemos si el proceso está bien?
# 
# **Ingeniero Iván:** Con un gráfico de control: la media de cada muestra se grafica entre un límite superior y uno inferior. Si un punto sale, hay una causa especial.
# 
# **Nelly:** ¿Y cómo reducimos desperdicios?
# 
# **Iván:** Lean elimina esperas, sobreproducción y movimientos innecesarios; Six Sigma reduce la variación con el método DMAIC; y el mantenimiento preventivo evita paros.
# 
# ### Resultados y fórmulas
# 
# - efecto látigo
# - fill rate
# - OTIF
# - MES
# - gemelo digital
# - S&OP
# 

# ### Otro ejemplo
# 
# Tablero de producción (ejemplo):
# • OEE: 78 %  (meta 85 %)
# • OTIF: 94 %  (meta 98 %)
# • Rotación de inventario: 8,2 veces/año
# • Costo por unidad: \$12,40
# • Acción: atacar paradas no planificadas y variabilidad del proveedor C

# ### Ejercicios propuestos
# 1. ¿Qué mide OTIF?
# 2. ¿Qué es un MES?
# 3. ¿Qué es logística inversa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Entregas completas y a tiempo
# 2. Sistema de ejecución de manufactura
# 3. Devolución y reciclaje de productos
# 
# </details>
# 
# ### Problema de autoevaluación
# El efecto látigo consiste en…
# - A) Un método de costos
# - B) Un tipo de gráfico
# - C) Variaciones de demanda que se amplifican aguas arriba
# - D) Un impuesto
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Pequeños cambios generan grandes variaciones hacia el proveedor.
# 
# </details>
