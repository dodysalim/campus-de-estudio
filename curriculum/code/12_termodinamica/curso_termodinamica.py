#!/usr/bin/env python
# coding: utf-8

# # Termodinámica
# 
# Sistemas y propiedades, gas ideal, primera y segunda ley, entropía, ciclos Otto, Diesel, Brayton y Rankine, refrigeración, exergía, psicrometría y combustión.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **TD1**: 1. Sistemas, propiedades y estados; 2. Gas ideal y sus procesos; 3. Calor, trabajo y la primera ley; 4. Sistemas abiertos: entalpía y flujo estacionario
# - **TD2**: 1. Segunda ley, máquinas térmicas y Carnot; 2. Entropía y procesos reales; 3. Ciclos de motores: Otto, Diesel y Brayton; 4. Ciclo Rankine: centrales de vapor; 5. Refrigeración y bombas de calor
# - **TD3**: 1. Exergía: cuánta energía se puede realmente aprovechar; 2. Mezclas aire–vapor: psicrometría; 3. Combustión y balance de energía; 4. Análisis y mejora de una planta térmica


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


# # Bloque TD1

# ## TD1.1 · Sistemas, propiedades y estados
# 
# ### Idea intuitiva
# Para estudiar la energía, primero dibujas una frontera imaginaria alrededor de lo que te interesa (una olla, un motor) y miras qué entra y qué sale.
# 
# ### Desarrollo
# **Sistemas.** *Cerrado* (masa fija), *abierto* o volumen de control (la masa cruza la frontera) y *aislado*. **Propiedades:** intensivas ($T$, $P$, $\rho$: no dependen de la cantidad) y extensivas ($m$, $V$, $U$: sí dependen). Un **estado** es el conjunto de propiedades; un **proceso** es un cambio de estado; un **ciclo** regresa al estado inicial.
# 
# $$T(\mathrm K)=T(^\circ\mathrm C)+273{,}15,\qquad P_{abs}=P_{man}+P_{atm}.$$
# 
# **Ley cero:** si A y B están en equilibrio térmico con C, lo están entre sí.
# 
# **Ejemplo resuelto.** $25\,^\circ$C $=298{,}15$ K. Con $P_{man}=250$ kPa: $P_{abs}=351{,}3$ kPa. Para $2$ kg en $1{,}6$ m³: volumen específico $v=0{,}8$ m³/kg y densidad $1{,}25$ kg/m³.
# 
# ### Conceptos clave
# 
# - T(K) = T(°C) + 273,15
# - P_abs = P_man + P_atm
# - sistema cerrado / abierto / aislado
# - intensiva / extensiva
# 


T_C = 25
print("T =", T_C + 273.15, "K")
P_man, P_atm = 250, 101.325   # kPa
print("presión absoluta:", P_man + P_atm, "kPa")
m, V = 2.0, 1.6
print("volumen específico:", V/m, "m³/kg  densidad:", m/V, "kg/m³")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# T = 298.15 K
# presión absoluta: 351.325 kPa
# volumen específico: 0.8 m³/kg  densidad: 1.25 kg/m³
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un sistema cerrado?
# 2. ¿Qué es un ciclo?
# 3. ¿Cómo se pasa de $^\circ C$ a K?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno con masa fija
# 2. Una serie de procesos que vuelve al estado inicial
# 3. Sumando 273,15
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es una propiedad intensiva?
# - A) Temperatura
# - B) Masa
# - C) Volumen
# - D) Energía interna total
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. No depende de la cantidad de materia.
# 
# </details>

# ## TD1.2 · Gas ideal y sus procesos
# 
# ### Idea intuitiva
# Un gas ideal es un modelo simple de moléculas diminutas que casi no se atraen. Funciona bien para el aire a presión y temperatura normales.
# 
# ### Desarrollo
# **Gas ideal.** $PV=nRT=mRT$, con $R=8{,}314$ J/(mol·K) y $R_{aire}=0{,}287$ kJ/(kg·K). Para el aire $c_p=1{,}005$, $c_v=0{,}718$ kJ/(kg·K) y $\gamma=\dfrac{c_p}{c_v}\approx1{,}4$.
# 
# | Proceso | Condición | Trabajo $W=\int P\,dV$ |
# |---|---|---|
# | isotérmico | $PV=\text{cte}$ | $mRT\ln\dfrac{V_2}{V_1}$ |
# | isobárico | $V/T=\text{cte}$ | $P(V_2-V_1)$ |
# | isocórico | $P/T=\text{cte}$ | $0$ |
# | adiabático reversible | $PV^\gamma=\text{cte}$ | — |
# | politrópico | $PV^n=\text{cte}$ | — |
# 
# **Ejemplo resuelto.** $1$ kg de aire a $300$ K comprimido de $0{,}861$ a $0{,}2$ m³. Isotérmico: $W=0{,}287\cdot300\ln\frac{0{,}2}{0{,}861}=-125{,}7$ kJ (negativo: se comprime). Adiabático: $T_2=300\left(\frac{0{,}861}{0{,}2}\right)^{0{,}4}=537{,}9$ K ($264{,}8\,^\circ$C).
# 
# ### Conceptos clave
# 
# - PV = mRT
# - PVᵞ = cte (adiabático)
# - W_isot = mRT $\ln\left(\frac{V_{2}}{V_{1}}\right)$
# - W_isobárico $= P\Delta V$
# 


import math
R, T, m = 0.287, 300.0, 1.0    # kJ/kg·K, K, kg de aire
V1, V2 = 0.861, 0.2
W = m*R*T*math.log(V2/V1)
print("trabajo isotérmico:", round(W,1), "kJ (negativo = se comprime)")
T2 = T*(V1/V2)**0.4
print("T final adiabática:", round(T2,1), "K  (", round(T2-273.15,1), "°C )")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# trabajo isotérmico: -125.7 kJ (negativo = se comprime)
# T final adiabática: 537.9 K  ( 264.8 °C )
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es $\gamma$?
# 2. ¿Valor de R para el aire?
# 3. ¿Cómo se calcula el trabajo isobárico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. cp/cv
# 2. 0,287 $\frac{kJ}{kg} \cdot K$
# 3. $P \cdot \Delta V$
# 
# </details>
# 
# ### Problema de autoevaluación
# En un proceso isotérmico de gas ideal, ¿qué permanece constante?
# - A) La entropía
# - B) La presión
# - C) La temperatura
# - D) El volumen
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. PV = cte.
# 
# </details>

# ## TD1.3 · Calor, trabajo y la primera ley
# 
# ### Idea intuitiva
# La energía no se crea ni se destruye: si calientas una olla cerrada y no se mueve, todo el calor se convierte en energía interna (más temperatura).
# 
# ### Desarrollo
# **Calor y trabajo.** $Q$ es energía transferida por diferencia de temperatura; $W$ la transferida por una fuerza que mueve algo. Convención: $Q>0$ entra al sistema, $W>0$ lo realiza el sistema.
# 
# $$\Delta U=Q-W,\qquad Q=mc\,\Delta T,\qquad Q_{lat}=m\,h_{fg}\ (2257\ \text{kJ/kg para el agua}),\qquad \text{ciclo: }\sum Q=\sum W .$$
# 
# **Ejemplo resuelto.** Calentar $2$ kg de agua de $20$ a $80\,^\circ$C: $Q=2\cdot4{,}18\cdot60=501{,}6$ kJ. Evaporar $2$ kg: $2\cdot2257=4514$ kJ (nueve veces más). Si entran $500$ kJ y el sistema hace $180$ kJ de trabajo, $\Delta U=320$ kJ.
# 
# ### Conceptos clave
# 
# - $\Delta U = Q - W$
# - $Q = m c \Delta T$
# - Q_latente $= m$ h_fg
# - ciclo: Q_neto = W_neto
# 


m, c = 2.0, 4.18      # kg de agua, kJ/kg·K
Q = m*c*(80-20)
print("calor para calentar de 20 a 80 °C:", round(Q,1), "kJ")
print("calor para evaporar 2 kg:", 2*2257, "kJ")
Q_in, W_out = 500, 180
print("cambio de energía interna:", Q_in - W_out, "kJ")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# calor para calentar de 20 a 80 °C: 501.6 kJ
# calor para evaporar 2 kg: 4514 kJ
# cambio de energía interna: 320 kJ
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué convención de signo para W?
# 2. ¿Qué es calor latente?
# 3. ¿Qué dice la primera ley?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Positivo cuando el sistema realiza trabajo
# 2. Calor de cambio de fase sin cambio de temperatura
# 3. Se conserva la energía
# 
# </details>
# 
# ### Problema de autoevaluación
# Si un gas recibe 500 kJ de calor y realiza 180 kJ de trabajo, $\Delta U$ es…
# - A) −320 kJ
# - B) 320 kJ
# - C) 500 kJ
# - D) 680 kJ
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\Delta U = Q - W$.
# 
# </details>

# ## TD1.4 · Sistemas abiertos: entalpía y flujo estacionario
# 
# ### Idea intuitiva
# En una turbina, una bomba o un intercambiador entra y sale fluido continuamente. La entalpía incluye la energía del fluido y el 'esfuerzo' de empujarlo.
# 
# ### Desarrollo
# **Entalpía.** $h=u+Pv$. Para un volumen de control en régimen estacionario:
# 
# $$\dot Q-\dot W=\dot m\left[(h_2-h_1)+\frac{v_2^2-v_1^2}{2}+g(z_2-z_1)\right].$$
# 
# Dispositivos: **turbina** ($\dot W=\dot m(h_1-h_2)$, adiabática), compresor y bomba (consumen trabajo), tobera (acelera el flujo), **válvula de estrangulamiento** ($h_1=h_2$), intercambiador (energía cedida $=$ recibida) y cámara de mezcla. Gas ideal: $\Delta h=c_p\Delta T$.
# 
# **Ejemplo resuelto.** Turbina con $\dot m=5$ kg/s de aire que baja de $900$ a $600$ K: $\dot W=5\cdot1{,}005\cdot300=1507$ kW. Calentar ese aire de $300$ a $500$ K requiere $5\cdot1{,}005\cdot200=1005$ kW.
# 
# #### 💬 Conversación de estudio: «Primera ley»
# 
# **Ingeniero Alfredo:** A un gas le damos 500 J de calor y realiza 200 J de trabajo. ¿Cuánto cambia su energía interna?
# 
# **Alumna Camila:** ΔU = Q − W = 300 J.
# 
# **Alfredo:** ¿Y si es un gas ideal en un proceso isotérmico?
# 
# **Camila:** ΔU = 0, así que Q = W.
# 
# **Alfredo:** En un sistema abierto, como una turbina, usamos la entalpía.
# 
# ### Conceptos clave
# 
# - h = u + Pv
# - Q̇ − Ẇ = ṁ $\Delta (h + \frac{v^{2}}{2} + gz)$
# - turbina: Ẇ $= ṁ(h_{1} - h_{2})$
# - válvula: $h_{1} = h_{2}$
# 


cp = 1.005           # kJ/kg·K, aire
m_dot = 5.0          # kg/s
T1, T2 = 900.0, 600.0
W_turb = m_dot*cp*(T1-T2)
print("potencia de la turbina:", round(W_turb), "kW")
Q_cal = m_dot*cp*(500-300)
print("calor para calentar el aire de 300 a 500 K:", round(Q_cal), "kW")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# potencia de la turbina: 1507 kW
# calor para calentar el aire de 300 a 500 K: 1005 kW
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la entalpía?
# 2. ¿Qué hace una tobera?
# 3. ¿Qué realiza una turbina?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. u + Pv
# 2. Aumenta la velocidad del fluido
# 3. Trabajo extraído del fluido
# 
# </details>
# 
# ### Problema de autoevaluación
# En una válvula de estrangulamiento ideal se conserva…
# - A) La presión
# - B) La entropía
# - C) El volumen
# - D) La entalpía
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. $h_{1} = h_{2}$.
# 
# </details>

# # Bloque TD2

# ## TD2.1 · Segunda ley, máquinas térmicas y Carnot
# 
# ### Idea intuitiva
# El calor fluye solo de caliente a frío por sí mismo. Un motor aprovecha esa 'caída' de calor para producir trabajo, pero nunca puede convertirlo todo.
# 
# ### Desarrollo
# **Segunda ley.** *Kelvin–Planck:* ningún dispositivo cíclico convierte todo el calor en trabajo. *Clausius:* el calor no fluye espontáneamente de frío a caliente.
# 
# $$\begin{gathered}\eta=\frac{W_{neto}}{Q_H}=1-\frac{Q_L}{Q_H} \\ \eta_{Carnot}=1-\frac{T_L}{T_H},\qquad \mathrm{COP}_R=\frac{Q_L}W \\ \mathrm{COP}_{BC}=\frac{Q_H}W .\end{gathered}$$
# 
# El ciclo de **Carnot** (dos isotermas y dos adiabáticas reversibles) fija el máximo posible, con temperaturas absolutas. Para un refrigerador de Carnot $\mathrm{COP}_R=\dfrac{T_L}{T_H-T_L}$.
# 
# **Ejemplo resuelto.** Entre $873{,}15$ K y $573{,}15$ K: $\eta_{max}=34{,}4\%$. De $1000$ kJ, trabajo máximo $343{,}6$ kJ y calor rechazado mínimo $656{,}4$ kJ. Refrigerador de $-10$ a $35\,^\circ$C: $\mathrm{COP}=\frac{263{,}15}{45}=5{,}85$.
# 
# ### Conceptos clave
# 
# - η = 1 − Q_L/Q_H
# - η_Carnot = 1 − T_L/T_H
# - COP_R = Q_L/W
# - COP_BC = Q_H/W
# 


TH, TL = 600+273.15, 300+273.15
eta = 1 - TL/TH
print("eficiencia máxima (Carnot):", round(eta*100,1), "%")
QH = 1000
print("trabajo máximo:", round(eta*QH,1), "kJ  calor rechazado mínimo:", round(QH*(1-eta),1), "kJ")
print("COP de un refrigerador Carnot (−10 °C a 35 °C):", round(263.15/(308.15-263.15),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# eficiencia máxima (Carnot): 34.4 %
# trabajo máximo: 343.6 kJ  calor rechazado mínimo: 656.4 kJ
# COP de un refrigerador Carnot (−10 °C a 35 °C): 5.85
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué temperaturas se usan en Carnot?
# 2. ¿Qué es el COP?
# 3. ¿Qué es Carnot?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Absolutas (kelvin)
# 2. Efecto útil dividido por el trabajo
# 3. El ciclo reversible de máxima eficiencia
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Por qué ninguna máquina térmica tiene eficiencia del 100 %?
# - A) Por la gravedad
# - B) Segunda ley: siempre debe rechazar calor a un foco frío
# - C) Porque la primera ley lo prohíbe
# - D) Por falta de materiales
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Kelvin–Planck.
# 
# </details>

# ## TD2.2 · Entropía y procesos reales
# 
# ### Idea intuitiva
# La entropía mide el 'desorden' o, mejor, cuánta energía se vuelve menos útil. Un café caliente se enfría solo, pero nunca se calienta solo: esa dirección la marca la entropía.
# 
# ### Desarrollo
# **Entropía.** $dS=\dfrac{\delta Q_{rev}}T$. Principio: $S_{gen}\ge0$ ($=0$ reversible, $>0$ irreversible, $<0$ imposible). Para gas ideal $\Delta s=c_p\ln\dfrac{T_2}{T_1}-R\ln\dfrac{P_2}{P_1}$. Un proceso **isentrópico** es adiabático y reversible. Eficiencias isentrópicas: turbina $\eta_T=\dfrac{W_{real}}{W_s}$; compresor $\eta_C=\dfrac{W_s}{W_{real}}$.
# 
# **Ejemplo resuelto.** Pasar $1000$ kJ de $500$ K a $300$ K genera $S_{gen}=1000\left(\frac1{300}-\frac1{500}\right)=1{,}333$ kJ/K $>0$: irreversible. Compresor de aire de $300$ K, $100$ kPa a $560$ K, $800$ kPa: $\Delta s=1{,}005\ln\frac{560}{300}-0{,}287\ln8=0{,}0305$ kJ/(kg·K).
# 
# ### Conceptos clave
# 
# - $dS = \frac{\delta Q_{\mathrm{rev}}}{T}$
# - S_gen $\ge 0$
# - $\Delta s = cp \ln\left(\frac{T_{2}}{T_{1}}\right) - R \ln\left(\frac{P_{2}}{P_{1}}\right)$
# - η_T = W_real/W_s
# 


import math
Q, TH, TL = 1000.0, 500.0, 300.0
Sgen = Q*(1/TL - 1/TH)
print("entropía generada al pasar 1000 kJ de 500 K a 300 K:", round(Sgen,3), "kJ/K (>0: irreversible)")
cp, R = 1.005, 0.287
T1,T2,P1,P2 = 300, 560, 100, 800
ds = cp*math.log(T2/T1) - R*math.log(P2/P1)
print("Δs del aire en el compresor:", round(ds,4), "kJ/kg·K")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# entropía generada al pasar 1000 kJ de 500 K a 300 K: 1.333 kJ/K (>0: irreversible)
# Δs del aire en el compresor: 0.0305 kJ/kg·K
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un proceso isentrópico?
# 2. ¿Qué mide la eficiencia isentrópica?
# 3. ¿Qué prohíbe S_gen < 0?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Adiabático y reversible
# 2. Qué tan cerca está el equipo real del ideal
# 3. Procesos imposibles
# 
# </details>
# 
# ### Problema de autoevaluación
# Un proceso real irreversible cumple…
# - A) S_gen no existe
# - B) S_gen $= 0$
# - C) S_gen $> 0$
# - D) S_gen $< 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Siempre se genera entropía.
# 
# </details>

# ## TD2.3 · Ciclos de motores: Otto, Diesel y Brayton
# 
# ### Idea intuitiva
# Un motor de auto repite cuatro pasos: aspirar, comprimir, quemar-expandir y expulsar. Cada ciclo ideal modela una de esas máquinas.
# 
# ### Desarrollo
# **Ciclo Otto** (gasolina) con relación de compresión $r$:
# 
# $$\eta_{Otto}=1-\frac1{r^{\gamma-1}}.$$
# 
# **Diesel:** compresión mayor y combustión a presión constante. **Brayton** (turbina de gas): compresor, cámara y turbina; con relación de presiones $r_p$
# 
# $$\eta_{Brayton}=1-\frac1{r_p^{(\gamma-1)/\gamma}} .$$
# 
# Mejora con regeneración o enfriamiento intermedio. En la práctica las eficiencias reales son menores por fricción, pérdidas de calor y combustión incompleta.
# 
# **Ejemplo resuelto** ($\gamma=1{,}4$). Otto: $r=8\to56{,}5\%$; $r=10\to60{,}2\%$; $r=12\to63{,}0\%$. Brayton: $r_p=8\to44{,}8\%$; $12\to50{,}8\%$; $20\to57{,}5\%$.
# 
# ### Conceptos clave
# 
# - $\eta _{\mathrm{Otto}} = 1 - \frac{1}{r^{\gamma - 1}}$
# - $\eta _{\mathrm{Brayton}} = 1 - \frac{1}{r_{p}^{\frac{\gamma - 1}{\gamma }}}$
# 


g = 1.4
for r in (8, 10, 12):
    print(f"Otto r={r}: η = {1-1/r**(g-1):.1%}")
for rp in (8, 12, 20):
    print(f"Brayton r_p={rp}: η = {1-1/rp**((g-1)/g):.1%}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Otto r=8: η = 56.5%
# Otto r=10: η = 60.2%
# Otto r=12: η = 63.0%
# Brayton r_p=8: η = 44.8%
# Brayton r_p=12: η = 50.8%
# Brayton r_p=20: η = 57.5%
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué motor usa gas combustible en turbina?
# 2. ¿Qué limita r en gasolina?
# 3. ¿Cómo se mejora Brayton?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Brayton
# 2. La detonación (golpeteo)
# 3. Con regeneración e interenfriamiento
# 
# </details>
# 
# ### Problema de autoevaluación
# En el ciclo Otto, aumentar la relación de compresión…
# - A) Elimina el calor rechazado
# - B) La reduce
# - C) Aumenta la eficiencia teórica
# - D) No la cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\eta = 1 - \frac{1}{r^{\gamma - 1}}$.
# 
# </details>

# ## TD2.4 · Ciclo Rankine: centrales de vapor
# 
# ### Idea intuitiva
# Una central térmica hierve agua, el vapor mueve una turbina, se condensa y una bomba la devuelve a la caldera: un ciclo cerrado que usa el agua una y otra vez.
# 
# ### Desarrollo
# **Ciclo Rankine.** 1→2 bomba (líquido, isentrópica); 2→3 caldera (calor a $P$ cte); 3→4 turbina (expansión isentrópica); 4→1 condensador (rechazo a $P$ cte).
# 
# $$\eta=\frac{w_{turb}-w_{bomba}}{q_{caldera}} .$$
# 
# Mejora subiendo presión y temperatura de la caldera, bajando la presión del condensador, con **recalentamiento** (menos humedad en la turbina) y **regeneración** (calentadores de agua). *Cogeneración* aprovecha el calor residual; el *ciclo combinado* (Brayton + Rankine) supera $55\%$.
# 
# **Ejemplo resuelto** ($8$ MPa, $500\,^\circ$C, condensador $10$ kPa): $h_1=191{,}8$, $h_2=199{,}9$, $h_3=3399{,}5$, $h_4=2129{,}9$ kJ/kg. $w_t=1269{,}6$, $w_b=8{,}1$, $q_{in}=3199{,}6$: $\eta=\dfrac{1261{,}5}{3199{,}6}=39{,}4\%$.
# 
# ### Conceptos clave
# 
# - η = (w_turb − w_bomba)/q_caldera
# - recalentamiento
# - regeneración
# - cogeneración
# - ciclo combinado
# 


# Entalpías (kJ/kg) de tablas de vapor para P_caldera = 8 MPa, T = 500 °C, P_cond = 10 kPa
h1, h2 = 191.8, 199.9        # salida del condensador, salida de la bomba
h3, h4 = 3399.5, 2129.9      # entrada y salida de la turbina
wt, wb = h3-h4, h2-h1
qin = h3-h2
print("trabajo turbina:", round(wt,1), " bomba:", round(wb,1), "kJ/kg")
print("eficiencia del ciclo:", round((wt-wb)/qin*100,1), "%")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# trabajo turbina: 1269.6  bomba: 8.1 kJ/kg
# eficiencia del ciclo: 39.4 %
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Para qué sirve el recalentamiento?
# 2. ¿Qué es un ciclo combinado?
# 3. ¿Qué hace el condensador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reducir la humedad en la turbina y aumentar el trabajo
# 2. Brayton más Rankine
# 3. Rechaza calor y condensa el vapor
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué componente del Rankine consume menos trabajo?
# - A) La bomba
# - B) La turbina
# - C) La caldera
# - D) El condensador
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Comprimir un líquido es barato.
# 
# </details>

# ## TD2.5 · Refrigeración y bombas de calor
# 
# ### Idea intuitiva
# Tu nevera no 'crea frío': saca calor de adentro y lo tira afuera con ayuda de un compresor, como una bomba de agua que sube calor.
# 
# ### Desarrollo
# **Compresión de vapor.** Evaporador (el refrigerante absorbe $Q_L$ al hervir) → compresor (sube $P$) → condensador (rechaza $Q_H$) → válvula de expansión ($h$ cte).
# 
# $$\mathrm{COP}_R=\frac{h_1-h_4}{h_2-h_1},\qquad \mathrm{COP}_{BC}=\mathrm{COP}_R+1,\qquad 1\ \mathrm{TR}=3{,}517\ \mathrm{kW}.$$
# 
# Refrigerantes: R-134a, R-410A, R-32, propano (R-290), CO₂ (R-744); se evalúan por su **GWP** (calentamiento global) y **ODP** (ozono).
# 
# **Ejemplo resuelto** (R-134a típico): $h_1=395$, $h_2=430$, $h_3=h_4=250$ kJ/kg. $q_L=145$, $w=35$: $\mathrm{COP}_R=4{,}14$ y $\mathrm{COP}_{BC}=\frac{180}{35}=5{,}14$. Para $3$ TR $=10{,}55$ kW, el caudal de refrigerante es $\frac{10{,}55}{145}=0{,}073$ kg/s.
# 
# #### 💬 Conversación de estudio: «Segunda ley»
# 
# **Profesora Rosa:** Un motor térmico opera entre 600 K y 300 K. ¿Cuál es su rendimiento máximo?
# 
# **Alumno Esteban:** El de Carnot: 1 − 300/600 = 50 %.
# 
# **Rosa:** ¿Y uno real?
# 
# **Esteban:** Menor, por irreversibilidades. El Otto y el Diesel son ciclos de motores; el Brayton, de turbinas de gas; y el Rankine, de centrales de vapor. En refrigeración, el COP mide la eficiencia.
# 
# ### Conceptos clave
# 
# - COP_R $= \frac{h_{1} - h_{4}}{h_{2} - h_{1}}$
# - COP_BC = COP_R + 1
# - $1 TR = 3{,}517 kW$
# 


h1, h2, h3 = 395.0, 430.0, 250.0    # kJ/kg (R-134a, valores típicos)
h4 = h3                              # válvula: h cte
qL, w, qH = h1-h4, h2-h1, h2-h3
print("COP refrigeración:", round(qL/w,2), "  COP bomba de calor:", round(qH/w,2))
print("capacidad 3 TR =", round(3*3.517,2), "kW  → caudal de refrigerante:", round(3*3.517/qL,3), "kg/s")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# COP refrigeración: 4.14   COP bomba de calor: 5.14
# capacidad 3 TR = 10.55 kW  → caudal de refrigerante: 0.073 kg/s
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué hace la válvula de expansión?
# 2. ¿Qué relación hay entre COP_BC y COP_R?
# 3. ¿Qué es 1 TR?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Baja la presión del refrigerante
# 2. COP_BC = COP_R + 1
# 3. 3,517 kW
# 
# </details>
# 
# ### Problema de autoevaluación
# El COP de un refrigerador es…
# - A) Siempre menor que 1
# - B) Trabajo / calor
# - C) Calor extraído del espacio frío / trabajo del compresor
# - D) Q_H / Q_L
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Puede ser mayor que 1.
# 
# </details>

# # Bloque TD3

# ## TD3.1 · Exergía: cuánta energía se puede realmente aprovechar
# 
# ### Idea intuitiva
# Un balde de agua tibia contiene energía, pero casi nada de esa energía puede mover una turbina. La exergía mide la energía útil, la que realmente puede producir trabajo.
# 
# ### Desarrollo
# **Exergía.** Es el trabajo útil máximo al llevar un sistema al equilibrio con el ambiente ($T_0$, $P_0$).
# 
# $$\mathrm{Ex}_Q=Q\left(1-\frac{T_0}T\right),\qquad X_{dest}=T_0\,S_{gen},\qquad \eta_{II}=\frac{\text{exergía útil}}{\text{exergía suministrada}}.$$
# 
# Cada irreversibilidad destruye exergía; el análisis indica dónde se desperdicia más (caldera, condensador, turbina) y qué mejora priorizar.
# 
# **Ejemplo resuelto** ($T_0=298{,}15$ K). $1000$ kJ de calor a $400$ K valen $255$ kJ de exergía; a $600$ K, $503$ kJ; a $1200$ K, $752$ kJ: el calor a mayor temperatura es más valioso. Con $S_{gen}=3{,}2$ kJ/K se destruyen $298{,}15\cdot3{,}2=954$ kJ.
# 
# ### Conceptos clave
# 
# - Ex_Q $= Q(1 - \frac{T_{0}}{T})$
# - X_dest $= T_{0}$ S_gen
# - η_II = Ex_útil/Ex_entrada
# 


T0 = 298.15
Q = 1000.0
for T in (400, 600, 1200):
    print(f"1000 kJ de calor a {T} K → exergía {Q*(1-T0/T):.0f} kJ")
Sgen = 3.2   # kJ/K
print("exergía destruida:", round(T0*Sgen), "kJ")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1000 kJ de calor a 400 K → exergía 255 kJ
# 1000 kJ de calor a 600 K → exergía 503 kJ
# 1000 kJ de calor a 1200 K → exergía 752 kJ
# exergía destruida: 954 kJ
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la destrucción de exergía?
# 2. ¿Qué es la eficiencia de segunda ley?
# 3. ¿Para qué sirve?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $T_{0}$ por la entropía generada
# 2. Exergía útil sobre exergía suministrada
# 3. Para encontrar dónde se pierde más potencial de trabajo
# 
# </details>
# 
# ### Problema de autoevaluación
# El calor a mayor temperatura tiene…
# - A) Nada
# - B) Menos exergía
# - C) Más exergía
# - D) Igual exergía
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $1 - \frac{T_{0}}{T}$ crece con T.
# 
# </details>

# ## TD3.2 · Mezclas aire–vapor: psicrometría
# 
# ### Idea intuitiva
# El aire siempre trae algo de vapor de agua. Cuánta humedad tiene decide si hay confort, si se forma rocío y cuánto cuesta acondicionarlo.
# 
# ### Desarrollo
# **Mezcla aire–vapor.**
# 
# $$\varphi=\frac{P_v}{P_{sat}(T)},\qquad \omega=0{,}622\,\frac{P_v}{P-P_v},\qquad h=1{,}005\,T+\omega\,(2501+1{,}86\,T)\ \ [\mathrm{kJ/kg\ aire\ seco},\ T\text{ en }^\circ\mathrm C].$$
# 
# La **temperatura de rocío** es aquella a la que el aire se satura. Procesos en la carta psicrométrica: calentamiento sensible, enfriamiento y deshumidificación, humidificación, mezcla, enfriamiento evaporativo, torres de enfriamiento. Es la base de la climatización (HVAC).
# 
# **Ejemplo resuelto.** $30\,^\circ$C, $\varphi=60\%$, $101{,}325$ kPa: $\omega=0{,}0160$ kg/kg, $h=71{,}1$ kJ/kg y temperatura de rocío $21{,}4\,^\circ$C.
# 
# ### Conceptos clave
# 
# - φ = P_v/P_sat
# - ω = 0,622 P_v/(P − P_v)
# - h = 1,005T + ω(2501 + 1,86T)
# 


import math
def psat(T):   # kPa, ecuación de Antoine aproximada (T en °C)
    return 0.61078*math.exp(17.27*T/(T+237.3))
T, phi, P = 30.0, 0.60, 101.325
Pv = phi*psat(T)
w = 0.622*Pv/(P-Pv)
h = 1.005*T + w*(2501+1.86*T)
Tr = 237.3*math.log(Pv/0.61078)/(17.27-math.log(Pv/0.61078))
print(f"ω = {w:.4f} kg/kg  h = {h:.1f} kJ/kg  T rocío = {Tr:.1f} °C")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ω = 0.0160 kg/kg  h = 71.1 kJ/kg  T rocío = 21.4 °C
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la temperatura de rocío?
# 2. ¿Qué es $\omega$?
# 3. ¿Qué hace una torre de enfriamiento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La temperatura a la que el aire se satura
# 2. Masa de vapor por masa de aire seco
# 3. Enfría agua por evaporación
# 
# </details>
# 
# ### Problema de autoevaluación
# La humedad relativa es…
# - A) T_rocío
# - B) P_v / P_sat a la misma temperatura
# - C) h
# - D) $\omega$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Fracción de la saturación.
# 
# </details>

# ## TD3.3 · Combustión y balance de energía
# 
# ### Idea intuitiva
# Quemar un combustible es una reacción con oxígeno que libera calor. Hay que saber cuánto aire se necesita y cuánta energía se obtiene.
# 
# ### Desarrollo
# **Combustión.** Metano con aire teórico: $\mathrm{CH_4}+2(\mathrm{O_2}+3{,}76\,\mathrm{N_2})\to\mathrm{CO_2}+2\,\mathrm{H_2O}+7{,}52\,\mathrm{N_2}$. El **exceso de aire** $\lambda>1$ asegura combustión completa pero enfría la llama. **PCS** incluye la condensación del agua; **PCI** no. PCI aproximado (MJ/kg): metano $50$, gasolina $44$, diésel $43$, GLP $46$.
# 
# $$AF=\frac{m_{aire}}{m_{comb}},\qquad \eta_{caldera}=\frac{Q_{útil}}{\dot m\,\mathrm{PCI}} .$$
# 
# **Ejemplo resuelto.** $AF=\dfrac{2(32+3{,}76\cdot28{,}01)}{16{,}04}=17{,}12$ kg aire/kg CH₄. Con $0{,}02$ kg/s: potencia térmica $=50\,000\cdot0{,}02=1000$ kW; con $\eta=88\%$ quedan $880$ kW útiles. CO₂ emitido: $0{,}02\cdot\frac{44{,}01}{16{,}04}\cdot3600=197{,}5$ kg/h.
# 
# ### Conceptos clave
# 
# - $CH_{4} + 2(O_{2} + 3{,}76N_{2}) \to CO_{2} + 2H_{2}O + 7{,}52N_{2}$
# - AF = m_aire/m_comb
# - η_caldera = Q_útil/(ṁ PCI)
# 


M = {"C":12.011,"H":1.008,"O":15.999,"N":14.007}
m_aire_mol = 2*(32 + 3.76*28.0134)
m_CH4 = 12.011 + 4*1.008
print("relación aire–combustible teórica:", round(m_aire_mol/m_CH4,2), "kg aire/kg CH4")
PCI, m_dot = 50.0e3, 0.02        # kJ/kg, kg/s
Q_total = PCI*m_dot
print("potencia térmica:", Q_total, "kW   con η = 88 % →", round(0.88*Q_total), "kW útiles")
print("CO₂ emitido:", round(m_dot*44.01/m_CH4*3600,1), "kg/h")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# relación aire–combustible teórica: 17.12 kg aire/kg CH4
# potencia térmica: 1000.0 kW   con η = 88 % → 880 kW útiles
# CO₂ emitido: 197.5 kg/h
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el exceso de aire?
# 2. ¿Qué mide la eficiencia de caldera?
# 3. ¿Qué gases contaminan en combustión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Aire adicional al teórico
# 2. Calor útil sobre energía del combustible
# 3. CO, NOx, hollín y $CO_{2}$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué incluye el poder calorífico superior (PCS)?
# - A) Solo el $CO_{2}$
# - B) La condensación del vapor de agua producido
# - C) El aire
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. PCS = PCI + calor latente del agua.
# 
# </details>

# ## TD3.4 · Análisis y mejora de una planta térmica
# 
# ### Idea intuitiva
# Un ingeniero senior no solo calcula un ciclo: decide qué cambiar para ahorrar dinero y energía manteniendo la seguridad.
# 
# ### Desarrollo
# **Método de análisis de una planta.** (1) Definir volumen de control y balances de masa y energía; (2) obtener propiedades (tablas, CoolProp); (3) calcular eficiencias de primera y segunda ley por equipo; (4) ubicar las mayores pérdidas; (5) evaluar alternativas (recuperar calor residual, regeneración, cogeneración, ciclo combinado, bombas de calor, aislamiento, variadores); (6) análisis económico (costo, ahorro, retorno, VAN); (7) sensibilidad e incertidumbre.
# 
# **Indicadores.** Consumo específico de calor (*heat rate*), factor de planta, intensidad de emisiones; normas de seguridad de equipos a presión (ASME).
# 
# **Ejemplo resuelto (gases de escape a $350\,^\circ$C).** Calor recuperable $800$ kW durante $6000$ h/año. Ahorro de gas: $\dfrac{800\cdot6000}{0{,}85\cdot9{,}8}\approx576\,000$ m³/año; a $\$0{,}25$/m³ son $\approx\$144\,000$ al año. Con una inversión de $\$180\,000$, el retorno es $\dfrac{180}{144}\approx1{,}25$ años.
# 
# #### 💬 Conversación de estudio: «Exergía y psicrometría»
# 
# **Ingeniera Daniela:** La exergía mide cuánto trabajo útil puede obtenerse realmente de una energía.
# 
# **Alumno Hugo:** ¿Y la psicrometría?
# 
# **Daniela:** Estudia mezclas de aire y vapor de agua: humedad relativa, temperatura de rocío. Y en combustión usamos balances de masa y energía.
# 
# ### Resultados y fórmulas
# 
# - balances
# - eficiencia 1ª y 2ª ley
# - pérdidas principales
# - alternativas
# - VAN / retorno
# - heat rate
# - ASME
# 

# ### Otro ejemplo
# 
# Ejemplo de decisión: recuperar calor de gases de escape (350 °C)
# • Calor recuperable: 800 kW térmicos · 6 000 h/año
# • Ahorro de gas: 800 × 6000 / (0,85 × 9,8 kWh/m³) ≈ 576 000 m³/año
# • Inversión: \$180 000 · Ahorro: \$0,25 / m³ ≈ \$144 000/año → retorno ≈ 1,25 años

# ### Ejercicios propuestos
# 1. ¿Qué primer paso tiene todo análisis?
# 2. ¿Qué es heat rate?
# 3. ¿Qué norma regula equipos a presión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Definir el volumen de control y los balances
# 2. Energía térmica consumida por unidad de energía eléctrica
# 3. ASME
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué indicador económico responde cuánto tarda en recuperarse la inversión?
# - A) Exergía
# - B) Entropía
# - C) Periodo de retorno
# - D) Reynolds
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Inversión dividida por el ahorro anual.
# 
# </details>
