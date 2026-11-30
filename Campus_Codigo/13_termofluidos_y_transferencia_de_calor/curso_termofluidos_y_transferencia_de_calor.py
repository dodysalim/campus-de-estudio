#!/usr/bin/env python
# coding: utf-8

# # Termofluidos y Transferencia de Calor
# 
# Conducción, resistencias, aletas, régimen transitorio, convección forzada y natural, radiación, ebullición, intercambiadores LMTD y NTU, torres de enfriamiento, HVAC y diseño térmico.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **TF1**: 1. Los tres modos de transferir calor; 2. Conducción en paredes y circuito de resistencias; 3. Aletas y superficies extendidas; 4. Conducción transitoria y número de Biot
# - **TF2**: 1. Convección forzada: Re, Pr y Nu; 2. Convección natural; 3. Radiación térmica; 4. Ebullición y condensación
# - **TF3**: 1. Intercambiadores de calor: LMTD; 2. Método ε-NTU y efectividad; 3. Sistemas termohidráulicos: caída de presión y bombeo del intercambiador; 4. Torres de enfriamiento y sistemas HVAC; 5. Diseño y verificación de un sistema térmico (visión senior)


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


# # Bloque TF1

# ## TF1.1 · Los tres modos de transferir calor
# 
# ### Idea intuitiva
# El calor viaja de tres maneras: por contacto (la cuchara caliente en la sopa), moviéndose con el fluido (el aire caliente sube) y por radiación (el calor del sol que sientes en la cara).
# 
# ### Desarrollo
# **Tres modos.** El calor siempre fluye de mayor a menor temperatura (segunda ley).
# 
# - **Conducción** (sólidos o fluidos en reposo; vibración molecular y electrones), ley de Fourier: $q=-kA\dfrac{dT}{dx}$.
# - **Convección** (superficie y fluido en movimiento, natural o forzada), ley de Newton: $q=hA(T_s-T_\infty)$.
# - **Radiación** (ondas electromagnéticas, no necesita medio): $q=\varepsilon\sigma A\,(T_s^4-T_{alr}^4)$, con $\sigma=5{,}67\times10^{-8}$ W/(m²K⁴).
# 
# En la realidad se combinan.
# 
# **Ejemplo resuelto.** Pared de $10$ cm, $A=1$ m², $\Delta T=20$ K, $q=kA\Delta T/L$: cobre ($k=400$) $80\,000$ W; acero ($45$) $9000$ W; vidrio ($1{,}0$) $200$ W; aire ($0{,}026$) $5{,}2$ W. El aire en reposo es el mejor aislante, por eso funcionan las cámaras de aire y las espumas.
# 
# ### Conceptos clave
# 
# - Fourier: $q = - kA$ dT/dx
# - Newton: q = hA(T_s $- T_{\infty }$)
# - Radiación: $q = \varepsilon \sigma A(T_{s}^{4} - T_{\mathrm{alr}}^{4})$
# - $\sigma = 5{,}67 \times 10^{-8} \frac{W}{m^{2}K^{4}}$
# 


k_cobre, k_acero, k_vidrio, k_aire = 400, 45, 1.0, 0.026
A, dT, L = 1.0, 20.0, 0.1
for n,k in [("cobre",k_cobre),("acero",k_acero),("vidrio",k_vidrio),("aire",k_aire)]:
    print(f"{n:6s} q = {k*A*dT/L:9.1f} W (pared de 10 cm, ΔT = 20 K)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# cobre  q =   80000.0 W (pared de 10 cm, ΔT = 20 K)
# acero  q =    9000.0 W (pared de 10 cm, ΔT = 20 K)
# vidrio q =     200.0 W (pared de 10 cm, ΔT = 20 K)
# aire   q =       5.2 W (pared de 10 cm, ΔT = 20 K)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué ley rige la conducción?
# 2. ¿Qué mide h?
# 3. ¿Por qué el aire aísla?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Fourier
# 2. El coeficiente de transferencia por convección
# 3. Por su baja conductividad
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué modo de transferencia no necesita un medio material?
# - A) Ninguno
# - B) Conducción
# - C) Radiación
# - D) Convección
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las ondas electromagnéticas viajan en el vacío.
# 
# </details>

# ## TF1.2 · Conducción en paredes y circuito de resistencias
# 
# ### Idea intuitiva
# Una pared con ladrillo, aislante y yeso es como cables en serie: cada capa frena el calor. Sumas las 'resistencias'.
# 
# ### Desarrollo
# **Circuito de resistencias.**
# 
# $$\begin{gathered}R_{cond}=\frac L{kA},\qquad R_{conv}=\frac1{hA} \\ R_{cil}=\frac{\ln(r_2/r_1)}{2\pi kL},\qquad q=\frac{\Delta T}{\sum R} \\ U=\frac1{R_{tot}A}.\end{gathered}$$
# 
# En serie las resistencias se suman; en paralelo $\dfrac1R=\sum\dfrac1{R_i}$. En tubos aislados existe un **radio crítico** $r_{cr}=\dfrac kh$. Aplica a muros, ventanas, hornos, tuberías y electrónica.
# 
# **Ejemplo resuelto.** Muro de $10$ m²: convección interior ($h=8$) $0{,}0125$; yeso $2$ cm ($k=0{,}5$) $0{,}0040$; ladrillo $15$ cm ($0{,}7$) $0{,}0214$; aislante $5$ cm ($0{,}04$) $0{,}1250$; convección exterior ($h=25$) $0{,}0040$ K/W. $R_{tot}=0{,}1669$ K/W. Con $22\,^\circ$C dentro y $2\,^\circ$C fuera: $q=\frac{20}{0{,}1669}=119{,}8$ W y $U=0{,}60$ W/(m²K). El aislante aporta casi tres cuartos de la resistencia.
# 
# ### Conceptos clave
# 
# - R_cond = L/(kA)
# - R_conv = 1/(hA)
# - $q = \frac{\Delta T}{\sum R}$
# - U = 1/(R_tot A)
# - R_cil $= \frac{\ln\left(\frac{r_{2}}{r_{1}}\right)}{2\pi kL}$
# 


A = 10.0
capas = [("convección interior",1/(8*A)),("yeso 2 cm",0.02/(0.5*A)),("ladrillo 15 cm",0.15/(0.7*A)),("aislante 5 cm",0.05/(0.04*A)),("convección exterior",1/(25*A))]
R = sum(r for _,r in capas)
for n,r in capas: print(f"{n:20s} R = {r:.4f} K/W")
q = (22-2)/R
print(f"R total = {R:.4f} K/W  →  pérdida = {q:.1f} W  U = {1/(R*A):.2f} W/m²K")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# convección interior  R = 0.0125 K/W
# yeso 2 cm            R = 0.0040 K/W
# ladrillo 15 cm       R = 0.0214 K/W
# aislante 5 cm        R = 0.1250 K/W
# convección exterior  R = 0.0040 K/W
# R total = 0.1669 K/W  →  pérdida = 119.8 W  U = 0.60 W/m²K
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se calcula R de conducción plana?
# 2. ¿Qué es U?
# 3. ¿Qué capa domina la resistencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. L/(kA)
# 2. El coeficiente global de transferencia
# 3. La de menor conductividad, el aislante
# 
# </details>
# 
# ### Problema de autoevaluación
# En capas en serie, ¿qué se suma?
# - A) Las conductividades
# - B) Las áreas
# - C) Los calores específicos
# - D) Las resistencias térmicas
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. R_total $= \sum R$.
# 
# </details>

# ## TF1.3 · Aletas y superficies extendidas
# 
# ### Idea intuitiva
# Los radiadores de un motor o los disipadores de un computador tienen láminas para exponer más superficie al aire y soltar más calor.
# 
# ### Desarrollo
# **Aletas.** Aumentan el área de intercambio. Para una aleta larga, con perímetro $P$ y área transversal $A_c$:
# 
# $$m=\sqrt{\frac{hP}{kA_c}},\qquad q=\sqrt{hPkA_c}\,(T_b-T_\infty).$$
# 
# **Eficiencia** $\eta_f=\dfrac{q_{real}}{q_{ideal}}$ (si toda la aleta estuviera a $T_b$); **efectividad** $\varepsilon_f=\dfrac{q_{con}}{q_{sin}}$ (útil si $>2$). Convienen cuando $h$ es bajo (aire) y $k$ alto (aluminio, cobre): disipadores, radiadores, motores enfriados por aire.
# 
# **Ejemplo resuelto.** Aleta cilíndrica de aluminio ($k=200$), $D=1$ cm, $h=25$, $T_b=100\,^\circ$C, $T_\infty=25\,^\circ$C: $m=7{,}07$ m⁻¹; con aleta $q=8{,}33$ W, sin aleta $0{,}147$ W; efectividad $56{,}6$.
# 
# ### Conceptos clave
# 
# - $m = \sqrt{\frac{hP}{kA_{c}}}$
# - q_aleta larga = √(hPkA_c)(T_b − T_∞)
# - η_f = q/q_ideal
# - ε_f = q_aleta/q_sin
# 


import math
k, h, D, Tb, Tinf = 200.0, 25.0, 0.01, 100.0, 25.0   # aluminio, aire, aleta cilíndrica
P, Ac = math.pi*D, math.pi*D**2/4
m = math.sqrt(h*P/(k*Ac))
q = math.sqrt(h*P*k*Ac)*(Tb-Tinf)
q_sin = h*Ac*(Tb-Tinf)
print(f"m = {m:.2f} 1/m  q con aleta larga = {q:.2f} W  sin aleta = {q_sin:.3f} W  efectividad = {q/q_sin:.1f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# m = 7.07 1/m  q con aleta larga = 8.33 W  sin aleta = 0.147 W  efectividad = 56.6
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide la efectividad?
# 2. ¿Qué parámetro es m?
# 3. ¿Qué material es buen aletado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La mejora de transferencia frente a no tener aleta
# 2. $\sqrt{\frac{hP}{kA_{c}}}$
# 3. Aluminio o cobre
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuándo es útil una aleta?
# - A) Con h alto y k bajo
# - B) Siempre
# - C) Nunca
# - D) Con h bajo y k alto
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Cuando la convección es el cuello de botella.
# 
# </details>

# ## TF1.4 · Conducción transitoria y número de Biot
# 
# ### Idea intuitiva
# Una papa recién sacada del horno se enfría con el tiempo: su temperatura no es constante. Si es pequeña o conduce bien, toda se enfría pareja.
# 
# ### Desarrollo
# **Número de Biot.**
# 
# $$\begin{gathered}\mathrm{Bi}=\frac{hL_c}{k},\qquad L_c=\frac V{A_s} \\ \left(\frac{\text{resistencia interna}}{\text{resistencia superficial}}\right).\end{gathered}$$
# 
# Si $\mathrm{Bi}<0{,}1$ rige la **capacidad concentrada** (temperatura uniforme):
# 
# $$\frac{T-T_\infty}{T_i-T_\infty}=e^{-t/\tau},\qquad \tau=\frac{\rho Vc}{hA_s}.$$
# 
# Si $\mathrm{Bi}>0{,}1$ hay gradientes internos: gráficas de Heisler o métodos numéricos. Número de Fourier: $\mathrm{Fo}=\dfrac{\alpha t}{L^2}$, con $\alpha=\dfrac k{\rho c}$.
# 
# **Ejemplo resuelto.** Esfera de acero ($\rho=7800$, $c=480$, $k=45$) de $D=2$ cm con $h=60$: $L_c=D/6$, $\mathrm{Bi}=0{,}0044$ y $\tau=208$ s. Desde $400\,^\circ$C en aire a $25\,^\circ$C: $T(60\,\mathrm s)=306\,^\circ$C, $T(120)=236\,^\circ$C, $T(300)=114\,^\circ$C.
# 
# #### 💬 Conversación de estudio: «Conducción»
# 
# **Ingeniero Gabriel:** Una pared se comporta como una resistencia térmica: R = L/(kA), y las capas en serie suman resistencias.
# 
# **Alumna Lucía:** ¿Y las aletas?
# 
# **Gabriel:** Aumentan el área para disipar más calor. Y el número de Biot dice si la temperatura dentro de un sólido es casi uniforme.
# 
# ### Conceptos clave
# 
# - Bi = hL_c/k
# - T(t) = T_∞ + (T_i $- T_{\infty })e^{- \frac{t}{\tau }}$)
# - $\tau = \frac{\rho Vc}{hA}$
# - $Fo = \frac{\alpha t}{L^{2}}$
# 


import math
rho, c, k, h, D = 7800, 480, 45, 60, 0.02     # esfera de acero
V, A = math.pi*D**3/6, math.pi*D**2
Lc = V/A; Bi = h*Lc/k; tau = rho*V*c/(h*A)
print(f"Bi = {Bi:.4f} (<0.1 → capacidad concentrada)  τ = {tau:.0f} s")
Ti, Tinf = 400.0, 25.0
for t in (60, 120, 300):
    print(f"t = {t:3d} s  T = {Tinf + (Ti-Tinf)*math.exp(-t/tau):.1f} °C")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Bi = 0.0044 (<0.1 → capacidad concentrada)  τ = 208 s
# t =  60 s  T = 306.0 °C
# t = 120 s  T = 235.6 °C
# t = 300 s  T = 113.6 °C
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué compara Biot?
# 2. ¿Qué es la constante de tiempo?
# 3. ¿Qué es la difusividad térmica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Resistencia interna y resistencia superficial
# 2. $\frac{\rho Vc}{hA}$
# 3. $\frac{k}{\rho c}$
# 
# </details>
# 
# ### Problema de autoevaluación
# Capacidad concentrada es válida si…
# - A) $\operatorname{Re} < 2300$
# - B) Bi < 0,1
# - C) $Pr = 1$
# - D) $Bi > 10$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La resistencia interna es despreciable.
# 
# </details>

# # Bloque TF2

# ## TF2.1 · Convección forzada: Re, Pr y Nu
# 
# ### Idea intuitiva
# Soplar sobre un café caliente lo enfría más rápido: el aire en movimiento se lleva el calor. Cuánto, depende de tres números sin dimensiones.
# 
# ### Desarrollo
# **Números adimensionales.** $Re=\dfrac{\rho vD}{\mu}$; $Pr=\dfrac{\nu}{\alpha}=\dfrac{\mu c_p}{k}$; $Nu=\dfrac{hL}{k}$. El coeficiente $h$ sale de correlaciones, con propiedades a la temperatura de película.
# 
# - Tubo turbulento (Dittus–Boelter): $Nu=0{,}023\,Re^{0,8}Pr^{n}$ ($n=0{,}4$ calentando, $0{,}3$ enfriando).
# - Tubo laminar desarrollado: $Nu=3{,}66$ (pared a $T$ cte) o $4{,}36$ (flujo de calor cte).
# - Placa plana laminar: $Nu_x=0{,}332\,Re_x^{1/2}Pr^{1/3}$.
# - Cilindro en flujo cruzado: Churchill–Bernstein.
# 
# **Ejemplo resuelto.** Agua en tubo de $D=2{,}5$ cm a $1{,}5$ m/s: $Re=37\,425$, $Pr=6{,}97$, $Nu=0{,}023\cdot37\,425^{0,8}\cdot6{,}97^{0,4}=227{,}8$, $h=\dfrac{227{,}8\cdot0{,}6}{0{,}025}=5466$ W/(m²K).
# 
# ### Conceptos clave
# 
# - Nu = hL/k
# - $Pr = \frac{\mu cp}{k}$
# - Dittus–Boelter: $Nu = 0{,}023 \operatorname{Re} ^{0{,}8} Pr^{0{,}4}$
# - laminar en tubo: Nu = 3,66
# 


rho, mu, cp, k = 998, 1.0e-3, 4180, 0.6        # agua
D, v = 0.025, 1.5
Re = rho*v*D/mu; Pr = mu*cp/k
Nu = 0.023*Re**0.8*Pr**0.4
h = Nu*k/D
print(f"Re = {Re:.0f}  Pr = {Pr:.2f}  Nu = {Nu:.1f}  h = {h:.0f} W/m²K")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Re = 37425  Pr = 6.97  Nu = 227.8  h = 5466 W/m²K
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide Prandtl?
# 2. ¿Qué correlación sirve en tubo turbulento?
# 3. ¿A qué temperatura se evalúan las propiedades?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La relación entre difusión de momentum y de calor
# 2. Dittus–Boelter
# 3. A la de película o la media del fluido
# 
# </details>
# 
# ### Problema de autoevaluación
# El número de Nusselt compara…
# - A) Inercia con viscosidad
# - B) Calor con trabajo
# - C) Masa con volumen
# - D) Convección con conducción
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Nu = hL/k.
# 
# </details>

# ## TF2.2 · Convección natural
# 
# ### Idea intuitiva
# El aire junto a una estufa se calienta, pesa menos y sube; el aire frío baja a ocupar su lugar. Ese movimiento espontáneo es la convección natural.
# 
# ### Desarrollo
# **Convección natural.** Nace de la variación de densidad con la temperatura.
# 
# $$Gr=\frac{g\beta\,\Delta T\,L^3}{\nu^2},\qquad Ra=Gr\,Pr,\qquad \beta=\frac1T\ \text{(gas ideal)}.$$
# 
# Placa vertical (Churchill–Chu): $Nu=\left\{0{,}825+\dfrac{0{,}387\,Ra^{1/6}}{[1+(0{,}492/Pr)^{9/16}]^{8/27}}\right\}^2$.
# 
# **Valores típicos de $h$ (W/m²K):** aire natural $2$–$25$; aire forzado $25$–$250$; agua forzada $100$–$15\,000$; ebullición o condensación $2500$–$100\,000$.
# 
# **Ejemplo resuelto.** Placa vertical de $0{,}5$ m a $80\,^\circ$C en aire a $20\,^\circ$C: $Ra=4{,}44\times10^8$, $Nu=95{,}7$, $h=\dfrac{95{,}7\cdot0{,}028}{0{,}5}=5{,}4$ W/(m²K).
# 
# ### Conceptos clave
# 
# - $Gr = g\beta \Delta T \frac{L^{3}}{\nu ^{2}}$
# - $Ra = Gr \cdot Pr$
# - β = 1/T (gas ideal)
# - Churchill–Chu
# 


g, T_s, T_inf = 9.81, 80.0+273.15, 20.0+273.15
Tf = (T_s+T_inf)/2; beta = 1/Tf
nu, alpha, k, Pr, L = 1.9e-5, 2.7e-5, 0.028, 0.71, 0.5     # aire a ~320 K
Ra = g*beta*(T_s-T_inf)*L**3/(nu*alpha)
Nu = (0.825 + 0.387*Ra**(1/6)/(1+(0.492/Pr)**(9/16))**(8/27))**2
h = Nu*k/L
print(f"Ra = {Ra:.2e}  Nu = {Nu:.1f}  h = {h:.2f} W/m²K")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ra = 4.44e+08  Nu = 95.7  h = 5.36 W/m²K
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es Rayleigh?
# 2. ¿Cuánto vale $\beta$ para un gas ideal?
# 3. ¿Qué h es típico del aire natural?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $Gr \cdot Pr$
# 2. 1/T
# 3. 2–25 $\frac{W}{m^{2}K}$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué provoca la convección natural?
# - A) Una bomba
# - B) Diferencias de densidad por temperatura
# - C) El viento
# - D) Un ventilador
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Empuje por diferencias de densidad.
# 
# </details>

# ## TF2.3 · Radiación térmica
# 
# ### Idea intuitiva
# Un fogón calienta tus manos aunque haya aire frío en medio: el calor viaja como luz infrarroja. Todo cuerpo con temperatura emite radiación.
# 
# ### Desarrollo
# **Radiación.** Cuerpo negro $E_b=\sigma T^4$; superficie real $E=\varepsilon\sigma T^4$ con $0<\varepsilon<1$. **Kirchhoff:** $\alpha=\varepsilon$. Superficie pequeña en un entorno grande: $q=\varepsilon\sigma A(T_s^4-T_{alr}^4)$. Entre superficies: red con $R=\dfrac{1-\varepsilon}{\varepsilon A}$ y $\dfrac1{A_1F_{12}}$ (factores de visión). **Wien:** $\lambda_{máx}=\dfrac{2898}{T}\ \mu\mathrm m$ (T en K). Los escudos de radiación reducen el intercambio. Es dominante en hornos, calderas, espacio y paneles solares.
# 
# **Ejemplo resuelto.** $\varepsilon=0{,}85$, $A=2$ m², $T_s=400$ K, entorno $300$ K: $q=0{,}85\cdot5{,}67\times10^{-8}\cdot2\,(400^4-300^4)=1687$ W. Wien: $300$ K emite en $9{,}66\ \mu$m (infrarrojo); $1000$ K en $2{,}90$; el Sol ($5800$ K) en $0{,}50\ \mu$m (visible).
# 
# ### Conceptos clave
# 
# - $E = \varepsilon \sigma T^{4}$
# - $q = \varepsilon \sigma A(T_{s}^{4} - T_{\mathrm{alr}}^{4})$
# - Wien: λ_máx = 2898/T $[\mu m]$
# - $R = \frac{1 - \varepsilon}{\varepsilon A}$
# 


sigma = 5.67e-8
eps, A = 0.85, 2.0
Ts, Talr = 400.0, 300.0      # K
q = eps*sigma*A*(Ts**4 - Talr**4)
print(f"calor radiado neto: {q:.1f} W")
for T in (300, 1000, 5800):
    print(f"T = {T} K → λ máx = {2898/T:.2f} μm")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# calor radiado neto: 1686.8 W
# T = 300 K → λ máx = 9.66 μm
# T = 1000 K → λ máx = 2.90 μm
# T = 5800 K → λ máx = 0.50 μm
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la emisividad?
# 2. ¿Qué dice la ley de Wien?
# 3. ¿Qué es un factor de visión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La relación entre la emisión real y la del cuerpo negro
# 2. La longitud de onda de máxima emisión es inversa a T
# 3. La fracción de radiación de una superficie que llega a otra
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cómo depende la emisión de radiación de la temperatura?
# - A) No depende
# - B) Con T
# - C) Con $T^{4}$
# - D) Con $T^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ley de Stefan–Boltzmann.
# 
# </details>

# ## TF2.4 · Ebullición y condensación
# 
# ### Idea intuitiva
# Cuando el agua hierve o el vapor se vuelve gotas, intercambian muchísimo calor con muy poca diferencia de temperatura: por eso las centrales y los refrigeradores los usan.
# 
# ### Desarrollo
# **Curva de ebullición.** Convección natural → **ebullición nucleada** (coeficientes muy altos) → **flujo crítico de calor** (CHF) → transición → **ebullición en película** (mala transferencia; hay que evitarla por riesgo de sobrecalentamiento y falla).
# 
# **Condensación.** En película (la gota fina fluye por la pared) o en gotas (más eficiente, difícil de mantener). Usos: calderas, evaporadores, condensadores, tubos de calor (*heat pipes*), enfriamiento electrónico por inmersión. Se diseña siempre por debajo del CHF con margen de seguridad.
# 
# **Ejemplo (agua, 1 atm).** Con exceso de temperatura de $5$–$30\,^\circ$C: ebullición nucleada, $h\approx10\,000$–$50\,000$ W/(m²K). Hacia $30\,^\circ$C: CHF $\approx1{,}1$ MW/m². Con más de $120\,^\circ$C: ebullición en película, $h$ bajo y peligro de quemado.
# 
# #### 💬 Conversación de estudio: «Convección y radiación»
# 
# **Profesor Pedro:** En convección forzada se calcula Nu con Re y Pr; la natural depende de la flotabilidad.
# 
# **Alumna Camila:** ¿Y la radiación?
# 
# **Pedro:** Sigue la ley de Stefan–Boltzmann: q = εσT⁴, con T en kelvin. Y la ebullición y la condensación mueven mucho calor con poca diferencia de temperatura.
# 
# ### Resultados y fórmulas
# 
# - ebullición nucleada
# - flujo crítico (CHF)
# - película
# - condensación en película / gotas
# - tubo de calor
# 

# ### Otro ejemplo
# 
# Curva de ebullición (agua, 1 atm):
# ΔT_exceso ≈ 5 – 30 °C  → ebullición nucleada  h ≈ 10 000 – 50 000 W/m²K
# ΔT_exceso ≈ 30 °C       → flujo crítico ≈ 1,1 MW/m²
# ΔT_exceso > 120 °C      → ebullición en película h bajo (¡peligro de quemado!)

# ### Ejercicios propuestos
# 1. ¿Qué tipo de condensación es más eficiente?
# 2. ¿Qué es un tubo de calor?
# 3. ¿Por qué la ebullición nucleada es tan eficaz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En gotas
# 2. Un dispositivo que transporta calor mediante evaporación y condensación
# 3. Por la agitación que producen las burbujas
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Por qué debe evitarse operar sobre el flujo crítico de calor?
# - A) Porque la transferencia cae y la superficie puede sobrecalentarse
# - B) Porque se congela
# - C) Porque aumenta la presión de vapor
# - D) Porque no hay ebullición
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se forma una película de vapor aislante.
# 
# </details>

# # Bloque TF3

# ## TF3.1 · Intercambiadores de calor: LMTD
# 
# ### Idea intuitiva
# Un radiador, una caldera o un enfriador pasan calor de un fluido caliente a uno frío sin mezclarlos. Hay que saber qué tan grande debe ser.
# 
# ### Desarrollo
# **Intercambiadores.** Balance: $Q=\dot m_cc_{p,c}(T_{c,e}-T_{c,s})=\dot m_fc_{p,f}(T_{f,s}-T_{f,e})$. Diseño:
# 
# $$Q=U\,A\,\Delta T_{ml}\,F,\qquad \Delta T_{ml}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)} .$$
# 
# El contraflujo es más eficiente que el flujo paralelo; $F$ corrige para carcasa-tubos o flujo cruzado. Tipos: doble tubo, carcasa y tubos, placas, aletados, contacto directo. El ensuciamiento añade resistencias $R_f$ al cálculo de $U$.
# 
# **Ejemplo resuelto.** Agua caliente $2$ kg/s de $90$ a $60\,^\circ$C: $Q=2\cdot4180\cdot30=250{,}8$ kW. Fluido frío de $20$ a $45\,^\circ$C en contraflujo: $\Delta T_1=45$, $\Delta T_2=40$, $\Delta T_{ml}=42{,}45$ K. Con $U=800$: $A=\dfrac{250\,800}{800\cdot42{,}45}=7{,}38$ m².
# 
# ### Conceptos clave
# 
# - Q = ṁ $cp \Delta T$
# - $Q = U A \Delta T_{\mathrm{ml}} F$
# - $\Delta T_{\mathrm{ml}} = \frac{\Delta T_{1} - \Delta T_{2}}{\ln\left(\frac{\Delta T_{1}}{\Delta T_{2}}\right)}$
# 


import math
m_c, cp_c, Tc_in, Tc_out = 2.0, 4180, 90.0, 60.0
Q = m_c*cp_c*(Tc_in-Tc_out)
Tf_in, Tf_out = 20.0, 45.0
dT1, dT2 = Tc_in-Tf_out, Tc_out-Tf_in          # contraflujo
lmtd = (dT1-dT2)/math.log(dT1/dT2)
U = 800.0
A = Q/(U*lmtd)
print(f"Q = {Q/1000:.1f} kW  ΔT_ml = {lmtd:.2f} K  área requerida = {A:.2f} m²")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Q = 250.8 kW  ΔT_ml = 42.45 K  área requerida = 7.38 m²
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el ensuciamiento?
# 2. ¿Para qué sirve el factor F?
# 3. ¿Qué tipo es compacto y eficiente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Depósitos que reducen U
# 2. Corrige LMTD para configuraciones no contraflujo puras
# 3. El de placas
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué configuración es más eficiente?
# - A) Contraflujo
# - B) Flujo paralelo
# - C) Igual
# - D) Depende del color
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Mayor $\Delta T$ media.
# 
# </details>

# ## TF3.2 · Método ε-NTU y efectividad
# 
# ### Idea intuitiva
# A veces ya tienes el intercambiador y quieres saber cuánto calor entregará con sus temperaturas de entrada: el método NTU lo calcula sin iterar.
# 
# ### Desarrollo
# **Método $\varepsilon$–NTU** (se conocen $UA$ y las entradas, no las salidas).
# 
# $$\begin{gathered}C=\dot m c_p,\qquad C_r=\frac{C_{min}}{C_{max}} \\ \mathrm{NTU}=\frac{UA}{C_{min}},\qquad \varepsilon=\frac Q{Q_{máx}} \\ Q_{máx}=C_{min}(T_{c,e}-T_{f,e}).\end{gathered}$$
# 
# Contraflujo: $\varepsilon=\dfrac{1-e^{-\mathrm{NTU}(1-C_r)}}{1-C_r e^{-\mathrm{NTU}(1-C_r)}}$ (y $\varepsilon=\dfrac{\mathrm{NTU}}{1+\mathrm{NTU}}$ si $C_r=1$). Flujo paralelo: $\varepsilon=\dfrac{1-e^{-\mathrm{NTU}(1+C_r)}}{1+C_r}$.
# 
# **Ejemplo resuelto.** $UA=2400$ W/K, $C_c=8360$, $C_f=5000$ W/K: $C_{min}=5000$, $C_r=0{,}598$, $\mathrm{NTU}=0{,}480$, $\varepsilon=0{,}346$. Con entradas a $90$ y $20\,^\circ$C: $Q=0{,}346\cdot5000\cdot70=121{,}2$ kW y el fluido frío sale a $20+\frac{121\,200}{5000}=44{,}2\,^\circ$C.
# 
# ### Conceptos clave
# 
# - NTU = UA/C_min
# - ε = Q/Q_máx
# - ε_contraflujo(NTU, C_r)
# - $Q = \varepsilon$ C_min $\Delta T_{\mathrm{ent}}$
# 


import math
UA, Cc, Cf = 2400.0, 8360.0, 5000.0         # W/K
Cmin, Cmax = min(Cc,Cf), max(Cc,Cf); Cr = Cmin/Cmax; NTU = UA/Cmin
eps = (1-math.exp(-NTU*(1-Cr)))/(1-Cr*math.exp(-NTU*(1-Cr)))
Q = eps*Cmin*(90-20)
print(f"NTU = {NTU:.3f}  Cr = {Cr:.3f}  ε = {eps:.3f}  Q = {Q/1000:.1f} kW")
print("temperatura de salida del fluido frío:", round(20+Q/Cf,1), "°C")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# NTU = 0.480  Cr = 0.598  ε = 0.346  Q = 121.2 kW
# temperatura de salida del fluido frío: 44.2 °C
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la efectividad?
# 2. ¿Qué es C_r?
# 3. ¿Qué es NTU?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Q real dividido por Q máximo posible
# 2. C_min/C_máx
# 3. UA/C_min
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuándo es conveniente el método $\varepsilon - \mathrm{NTU}$?
# - A) Cuando no se conocen las temperaturas de salida
# - B) Cuando se conocen todas las temperaturas
# - C) Cuando no hay fluidos
# - D) Nunca
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Evita iterar.
# 
# </details>

# ## TF3.3 · Sistemas termohidráulicos: caída de presión y bombeo del intercambiador
# 
# ### Idea intuitiva
# Un intercambiador no solo transfiere calor: obliga al fluido a pasar por tubos, y eso cuesta energía de bombeo. Más transferencia suele significar más caída de presión.
# 
# ### Desarrollo
# **Compromiso de diseño.** Más velocidad aumenta $h$ (menos área) pero la caída de presión crece con $v^2$ y la potencia de bombeo con $v^3$.
# 
# $$\Delta P=f\frac LD\frac{\rho v^2}2+\text{(entradas, salidas, retornos)},\qquad P_{bombeo}=\frac{\dot m\,\Delta P}{\rho\,\eta}.$$
# 
# Se minimiza el costo total (inversión más operación). Límites en agua: $\approx1$ m/s para evitar ensuciamiento y $\approx3$ m/s para evitar erosión; también vibración, dilatación, corrosión y limpieza.
# 
# **Ejemplo resuelto** (tubo de $2$ cm, $5$ m, agua). $v=0{,}8$ m/s: $h=3457$, $\Delta P=2{,}2$ kPa. $v=1{,}5$: $h=5716$, $\Delta P=6{,}7$ kPa. $v=3{,}0$: $h=9951$ (casi 3 veces), $\Delta P=22{,}7$ kPa y potencia $\propto v^3$ ($27$ veces la de $v=1$).
# 
# ### Conceptos clave
# 
# - $\Delta P = \frac{f(\frac{L}{D})\rho v^{2}}{2}$
# - P_bombeo $= \frac{ṁ\Delta P}{\rho \eta}$
# - v_agua óptima ≈ 1–3 m/s
# 


import math
rho, mu, cp, k = 998, 1.0e-3, 4180, 0.6
D, L = 0.02, 5.0
for v in (0.8, 1.5, 3.0):
    Re = rho*v*D/mu; Pr = mu*cp/k
    h = 0.023*Re**0.8*Pr**0.4*k/D
    f = 0.316*Re**-0.25
    dP = f*(L/D)*rho*v**2/2
    print(f"v={v} m/s  h={h:5.0f} W/m²K  ΔP={dP/1000:5.1f} kPa  potencia ∝ v³ = {v**3:5.1f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# v=0.8 m/s  h= 3457 W/m²K  ΔP=  2.2 kPa  potencia ∝ v³ =   0.5
# v=1.5 m/s  h= 5716 W/m²K  ΔP=  6.7 kPa  potencia ∝ v³ =   3.4
# v=3.0 m/s  h= 9951 W/m²K  ΔP= 22.7 kPa  potencia ∝ v³ =  27.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué limita la velocidad máxima?
# 2. ¿Qué limita la mínima?
# 3. ¿Qué se optimiza?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La erosión y la caída de presión
# 2. El ensuciamiento
# 3. El costo total de inversión y operación
# 
# </details>
# 
# ### Problema de autoevaluación
# Al duplicar la velocidad, la potencia de bombeo aumenta aproximadamente…
# - A) 8 veces
# - B) 2 veces
# - C) 4 veces
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Va con $v^{3}$.
# 
# </details>

# ## TF3.4 · Torres de enfriamiento y sistemas HVAC
# 
# ### Idea intuitiva
# Las torres enfrían agua dejando que una parte se evapore, como cuando el sudor te enfría. Los sistemas HVAC combinan todo: calor, humedad, aire y energía.
# 
# ### Desarrollo
# **Torre de enfriamiento.** El agua caliente cae a contracorriente con aire; una parte se evapora y el resto se enfría hasta cerca de la temperatura de bulbo húmedo.
# 
# $$\text{rango}=T_{ent}-T_{sal},\qquad \text{aproximación}=T_{sal}-T_{bh}\ (3\text{–}6\ \mathrm K),\qquad Q=\dot m\,c_p\,\text{rango}.$$
# 
# Evaporación $\approx1\%$ del caudal por cada $7\,^\circ$C de rango. **Carga de edificios:** conducción, radiación solar, ocupantes, iluminación, equipos, ventilación e infiltración. Componentes: *chillers*, manejadoras, ductos, difusores, bombas, variadores. Eficiencia: EER/SEER, kW/TR; estrategias: recuperación de calor, *free cooling*, almacenamiento térmico.
# 
# **Ejemplo resuelto.** $25$ kg/s, de $35$ a $29\,^\circ$C, $T_{bh}=25\,^\circ$C: rango $6$ K, aproximación $4$ K, $Q=25\cdot4{,}18\cdot6=627$ kW $=178{,}3$ TR. Agua evaporada $\approx771$ kg/h.
# 
# ### Conceptos clave
# 
# - rango = T_ent − T_sal
# - aproximación = T_sal − T_bh
# - Q = ṁ cp rango
# - carga = suma de ganancias
# - kW/TR
# 


m, cp = 25.0, 4.18       # kg/s de agua
T_ent, T_sal, T_bh = 35.0, 29.0, 25.0
rango, aprox = T_ent-T_sal, T_sal-T_bh
Q = m*cp*rango
evap = m*rango/7*0.01
print(f"rango = {rango} K  aproximación = {aprox} K  calor rechazado = {Q:.0f} kW")
print(f"agua evaporada ≈ {evap*3600:.0f} kg/h")
print("capacidad:", round(Q/3.517,1), "TR")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# rango = 6.0 K  aproximación = 4.0 K  calor rechazado = 627 kW
# agua evaporada ≈ 771 kg/h
# capacidad: 178.3 TR
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el rango?
# 2. ¿Qué es la aproximación?
# 3. ¿Qué es free cooling?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La diferencia entre temperatura de entrada y salida del agua
# 2. La diferencia entre la salida del agua y el bulbo húmedo
# 3. Enfriar con aire exterior frío sin usar el chiller
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿A qué temperatura tiende a enfriarse el agua en una torre?
# - A) Cero
# - B) Bulbo húmedo del aire
# - C) La de rocío del suelo
# - D) Bulbo seco
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Límite teórico de enfriamiento evaporativo.
# 
# </details>

# ## TF3.5 · Diseño y verificación de un sistema térmico (visión senior)
# 
# ### Idea intuitiva
# Un senior no resuelve fórmulas sueltas: define el problema, estima, calcula, simula, valida y decide con criterios técnicos, económicos y de seguridad.
# 
# ### Desarrollo
# **Metodología profesional.**
# 
# 1. Requisitos y restricciones (carga, temperaturas, caudales, espacio, normas).
# 2. Estimación rápida de órdenes de magnitud.
# 3. Balances de masa y energía.
# 4. Configuración y materiales.
# 5. Cálculo térmico e hidráulico.
# 6. Verificación con simulación (CFD, EES, Aspen, Modelica) y datos reales (termografía, balances de planta).
# 7. Análisis económico (VAN, TIR, retorno) y de riesgo.
# 8. Seguridad y normas (ASME, TEMA, API, ASHRAE, NTE INEN).
# 9. Puesta en marcha, mantenimiento y monitoreo.
# 
# Se dejan márgenes de $10$–$20\%$ por ensuciamiento y variabilidad, y se documenta con trazabilidad.
# 
# **Lista de verificación.** Balance de energía cerrado (error $<2\%$); margen de área por ensuciamiento; velocidades dentro de límites; caída de presión dentro del presupuesto de bombeo; temperaturas de pared seguras y sin riesgo de congelamiento; normas y pruebas hidrostáticas.
# 
# #### 💬 Conversación de estudio: «Intercambiadores»
# 
# **Ingeniero Rafael:** Con el método LMTD o con ε-NTU dimensionas un intercambiador. Además verificas la caída de presión y la bomba.
# 
# **Colega Nadia:** ¿Y las torres de enfriamiento?
# 
# **Rafael:** Disipan calor evaporando una parte del agua. Y todo se verifica con balances de energía.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{requisitos } \to \text{estimación } \to \text{balances } \to \text{diseño } \to \text{verificación } \to \text{economía } \to \frac{\text{seguridad}}{\text{normas }} \to \text{operación}$$
# 

# ### Otro ejemplo
# 
# Lista de verificación de un diseño térmico:
# ☐ Balance de energía cerrado (error < 2 %)
# ☐ Margen de área por ensuciamiento (10–20 %)
# ☐ Velocidades dentro de límites (erosión / ensuciamiento)
# ☐ Caída de presión ≤ presupuesto de bombeo
# ☐ Temperaturas de pared seguras y sin riesgo de congelamiento
# ☐ Normas aplicables y pruebas hidrostáticas

# ### Ejercicios propuestos
# 1. ¿Qué primer paso tiene un diseño?
# 2. ¿Qué herramienta simula flujo y calor?
# 3. ¿Qué norma regula intercambiadores de carcasa y tubos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Definir requisitos y restricciones
# 2. CFD
# 3. TEMA
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué margen suele añadirse por ensuciamiento y variabilidad?
# - A) 200 %
# - B) 10–20 %
# - C) 1 %
# - D) 0 %
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Para que el equipo cumpla en toda su vida útil.
# 
# </details>
