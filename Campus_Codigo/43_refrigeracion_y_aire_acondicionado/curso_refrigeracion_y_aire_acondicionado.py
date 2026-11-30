#!/usr/bin/env python
# coding: utf-8

# # Refrigeración y Aire Acondicionado
# 
# Del calor y el ciclo de compresión de vapor a refrigerantes, componentes, instrumentos, vacío y carga, sobrecalentamiento, refrigeración doméstica y comercial, aire acondicionado, carga térmica y diagnóstico de fallas.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **RF1**: 1. Calor, temperatura, presión y unidades; 2. El ciclo de compresión de vapor; 3. Refrigerantes: tipos, seguridad y medio ambiente
# - **RF2**: 1. Compresores; 2. Condensadores y evaporadores; 3. Dispositivos de expansión y accesorios
# - **RF3**: 1. Herramientas e instrumentos del técnico; 2. Procedimientos: recuperación, prueba de fugas, vacío y carga; 3. Sobrecalentamiento y subenfriamiento
# - **RF4**: 1. Refrigeración doméstica y comercial; 2. Aire acondicionado: split e inverter; 3. Cálculo de carga térmica básico
# - **RF5**: 1. Electricidad del sistema: compresor, capacitores y relés; 2. Diagnóstico de fallas; 3. Mantenimiento, eficiencia y normas ambientales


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


# # Bloque RF1

# ## RF1.1 · Calor, temperatura, presión y unidades
# 
# ### Explicado fácil
# Refrigerar no es 'fabricar frío': es sacar calor de un lugar y llevarlo a otro. El frío es solo la ausencia de calor.
# 
# ### Desarrollo
# **Calor y temperatura no son lo mismo.** La temperatura dice *qué tan caliente* está algo; el calor es la *energía* que pasa de un cuerpo caliente a uno frío. Refrigerar es **extraer calor** de un lugar y llevarlo a otro.
# 
# **Calor sensible** (cambia la temperatura): $Q=m\,c\,\Delta T$. Enfriar 50 kg de agua de 25 °C a 4 °C ($c=4{,}186\ \text{kJ/kg·K}$): $Q=50\cdot4{,}186\cdot21\approx4395\ \text{kJ}$. **Calor latente** (cambia el estado a temperatura constante): $Q=m\,L$; fundir hielo exige 334 kJ/kg y evaporar agua, 2257 kJ/kg.
# 
# **Unidades de capacidad:** $1\ \text{TR}=12\,000\ \text{BTU/h}=3{,}517\ \text{kW}$ y $1\ \text{kW}=3412\ \text{BTU/h}$.
# 
# **Presión.** $P_{abs}=P_{man}+P_{atm}$ con $P_{atm}=101{,}3\ \text{kPa}=14{,}7\ \text{psi}$. Un líquido hierve a menor temperatura cuando baja la presión: por eso el refrigerante hierve a −10 °C dentro del evaporador.
# 
# **Error típico:** leer el manómetro como si fuera presión absoluta en cálculos de relación de compresión.
# 
# ### Sintaxis clave
# 
# ```
# Q = m·c·ΔT
# Q = m·L
# 1 TR = 12 000 BTU/h = 3,517 kW
# P_abs = P_man + P_atm
# ```
# 


m, c, dT = 50, 4.186, 25 - 4        # enfriar 50 kg de agua de 25 a 4 °C
Q = m*c*dT
print("Calor a retirar:", round(Q), "kJ =", round(Q/3600,2), "kWh")
print("Hielo: fundir 10 kg necesita", 10*334, "kJ")
kW = 3.517
print("1 TR =", kW, "kW =", round(kW*3412.14), "BTU/h")
print("40 psig son", 40+14.7, "psia")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Calor a retirar: 4395 kJ = 1.22 kWh
# Hielo: fundir 10 kg necesita 3340 kJ
# 1 TR = 3.517 kW = 12000 BTU/h
# 40 psig son 54.7 psia
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el calor latente?
# 2. ¿Cuántos BTU/h tiene 1 TR?
# 3. ¿Cómo se pasa de presión manométrica a absoluta?
# 4. ¿Refrigerar es producir frío o extraer calor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El que cambia el estado sin cambiar la temperatura
# 2. 12 000
# 3. Sumando la presión atmosférica
# 4. Extraer calor
# 
# </details>
# 
# ### Pregunta de práctica
# Una tonelada de refrigeración equivale a…
# - A) 1,2 kW
# - B) 1 000 BTU/h
# - C) 12 000 BTU/h
# - D) 120 000 BTU/h
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 1 TR = 12 000 BTU/h ≈ 3,517 kW.
# 
# </details>

# ## RF1.2 · El ciclo de compresión de vapor
# 
# ### Explicado fácil
# El refrigerante recorre un circuito cerrado: en el evaporador hierve y absorbe calor; en el condensador se vuelve líquido y lo suelta afuera.
# 
# ### Desarrollo
# **Cuatro procesos, un circuito cerrado.**
# 
# 1. **Compresión:** el compresor sube presión y temperatura del vapor.
# 2. **Condensación:** a alta presión el vapor cede calor al exterior y se vuelve líquido.
# 3. **Expansión:** el dispositivo de expansión baja la presión; el líquido se enfría.
# 4. **Evaporación:** a baja presión el refrigerante hierve y absorbe calor del espacio.
# 
# El calor que expulsa el condensador es el que absorbió el evaporador **más** el trabajo del compresor: $Q_c=Q_e+W$.
# 
# **Eficiencia.** $COP=\dfrac{Q_e}{W}$. El límite teórico (Carnot) con $T_e=-10\ °\text{C}$ y $T_c=40\ °\text{C}$ es $COP_{max}=\dfrac{263{,}15}{50}=5{,}26$. Un sistema real con $Q_e=3{,}5\ \text{kW}$ y $W=1{,}2\ \text{kW}$ tiene $COP\approx2{,}9$.
# 
# **Lado de baja** (evaporador, succión) y **lado de alta** (descarga, condensador, línea de líquido): saber en cuál estás evita mezclar diagnósticos.
# 
# ### Sintaxis clave
# 
# ```
# COP = Q_e/W
# COP(Carnot) = Te/(Tc − Te)
# Q_e = ṁ·(h1 − h4)
# ```
# 


Te, Tc = -10 + 273.15, 40 + 273.15
cop_carnot = Te/(Tc-Te)
print("COP máximo teórico:", round(cop_carnot,2))
Qe, W = 3.5, 1.2     # kW
print("COP real:", round(Qe/W,2))
print("Calor expulsado en el condensador:", Qe+W, "kW")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# COP máximo teórico: 5.26
# COP real: 2.92
# Calor expulsado en el condensador: 4.7 kW
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuáles son los cuatro procesos del ciclo?
# 2. ¿Dónde se absorbe el calor del ambiente a enfriar?
# 3. ¿Qué componente eleva la presión del vapor?
# 4. ¿Qué calor expulsa el condensador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Compresión, condensación, expansión y evaporación
# 2. En el evaporador
# 3. El compresor
# 4. El del evaporador más el trabajo del compresor
# 
# </details>
# 
# ### Pregunta de práctica
# ¿En qué componente baja la presión del refrigerante líquido?
# - A) En el dispositivo de expansión
# - B) En el condensador
# - C) En el compresor
# - D) En el visor
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El capilar o la válvula de expansión estrangulan el flujo.
# 
# </details>

# ## RF1.3 · Refrigerantes: tipos, seguridad y medio ambiente
# 
# ### Explicado fácil
# Cada refrigerante es un compromiso entre eficiencia, seguridad y daño al ambiente. No se pueden mezclar ni sustituir al azar.
# 
# ### Desarrollo
# **Elegir y manejar el refrigerante.** Cada uno tiene presiones, aceites y riesgos distintos. **No se mezclan ni se sustituyen al azar.**
# 
# | Familia | Ejemplos | Seguridad | Notas |
# |---|---|---|---|
# | CFC/HCFC | R-12, R-22 | A1 | Dañan la capa de ozono; en eliminación por el Protocolo de Montreal |
# | HFC | R-134a, R-410A, R-404A | A1 | Sin ODP, GWP alto; se reducen (Kigali) |
# | Bajo GWP | R-32, R-1234yf | A2L | Poco inflamables |
# | Hidrocarburos | R-290, R-600a | A3 | Muy inflamables; poca carga |
# | Naturales | R-744 (CO₂), R-717 (amoníaco) | A1 / B2L | CO₂ trabaja a presiones muy altas; el amoníaco es tóxico |
# 
# **ODP** mide el daño al ozono; **GWP**, el aporte al calentamiento. Las mezclas zeotrópicas (serie 400) se cargan en fase **líquida**.
# 
# **Regla de oro:** nunca se ventea refrigerante. Se recupera, se recicla o se destruye, y quien lo manipula debe estar capacitado y certificado según las normas de su país.
# 
# #### 💬 Conversación de estudio: «¿Por qué no podemos soltarlo?»
# 
# **Aprendiz Diego:** Maestro, el equipo viejo es de R-22 y casi no queda gas. ¿Le echo un poco de lo que tengo, que es R-410A?
# 
# **Técnico Salazar:** ¿Qué dice la placa del compresor?
# 
# **Diego:** R-22.
# 
# **Técnico Salazar:** Entonces no. Cada refrigerante trabaja a presiones y con aceite distintos. El R-410A trabaja con presiones bastante más altas y se carga con POE; mezclar daña el compresor.
# 
# **Diego:** Entonces, ¿le suelto el poco gas que queda para cambiarlo por otro?
# 
# **Técnico Salazar:** Tampoco. El R-22 es un HCFC: daña la capa de ozono. Lo recuperamos con la máquina y lo entregamos. Soltarlo es mala práctica y, además, ilegal en muchos países.
# 
# **Diego:** ¿Y si no hay fuga y solo falta gas?
# 
# **Técnico Salazar:** Siempre hay una fuga si falta gas. Primero la buscamos, la reparamos y probamos con nitrógeno. Después hacemos vacío y cargamos lo que indica la placa.
# 
# ### Sintaxis clave
# 
# ```
# Seguridad: A1
# A2L
# A3
# B
# ODP y GWP
# no ventear: recuperar
# ```
# 


refrigerantes = {
  "R-134a": ("A1", 1430), "R-410A": ("A1", 2088), "R-32": ("A2L", 675),
  "R-290": ("A3", 3), "R-600a": ("A3", 3), "R-404A": ("A1", 3922)}
for n, (clase, gwp) in refrigerantes.items():
    print(f"{n:7s} seguridad {clase:4s}  GWP ≈ {gwp}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# R-134a  seguridad A1    GWP ≈ 1430
# R-410A  seguridad A1    GWP ≈ 2088
# R-32    seguridad A2L   GWP ≈ 675
# R-290   seguridad A3    GWP ≈ 3
# R-600a  seguridad A3    GWP ≈ 3
# R-404A  seguridad A1    GWP ≈ 3922
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide el GWP?
# 2. ¿Qué protocolo elimina los CFC y HCFC?
# 3. ¿Qué clase de seguridad es el propano R-290?
# 4. ¿Se puede liberar refrigerante a la atmósfera?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El potencial de calentamiento global
# 2. El Protocolo de Montreal
# 3. A3
# 4. No
# 
# </details>
# 
# ### Pregunta de práctica
# El R-600a (isobutano) usado en neveras es…
# - A) Un CFC
# - B) Muy inflamable (A3)
# - C) Tóxico y venenoso
# - D) No inflamable
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Clase A3: exige cuidado con chispas y flamas.
# 
# </details>

# # Bloque RF2

# ## RF2.1 · Compresores
# 
# ### Explicado fácil
# El compresor es el corazón: aspira vapor frío a baja presión y lo expulsa caliente y a alta presión.
# 
# ### Desarrollo
# **El compresor.** Aspira vapor a baja presión y lo descarga a alta. Tipos: **alternativo** (pistón), **rotativo**, **scroll** (espiral, silencioso y eficiente), **tornillo** y **centrífugo** (grandes potencias). Por construcción: **hermético** (soldado), **semihermético** (con tapas) y **abierto** (motor afuera). El **inverter** varía la velocidad y modula la capacidad.
# 
# **Relación de compresión** $r=\dfrac{P_{desc,abs}}{P_{succ,abs}}$. Con 10,2 bar y 2,0 bar absolutos: $r\approx5{,}1$. Si la succión cae por fuga o restricción, $r$ sube (a 1,2 bar sería 8,5) y el compresor se recalienta.
# 
# **Aceite:** debe ser compatible (POE con HFC; aceite mineral con R-600a). **Nunca** debe comprimir líquido: el **golpe de líquido** rompe válvulas y bielas.
# 
# **Protecciones:** térmico interno, presostato de alta y de baja.
# 
# ### Sintaxis clave
# 
# ```
# r = P_descarga(abs)/P_succión(abs)
# compresor inverter: velocidad variable
# ```
# 


Pd, Ps = 10.2, 2.0     # bar abs (R-134a, condensando ≈ 40 °C, evaporando ≈ -10 °C)
print("Relación de compresión:", round(Pd/Ps,2))
Pd, Ps = 10.2, 1.2
print("Con baja presión de succión (fuga/obstrucción):", round(Pd/Ps,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Relación de compresión: 5.1
# Con baja presión de succión (fuga/obstrucción): 8.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué compresor es de tipo espiral?
# 2. ¿Qué aceite se usa con refrigerantes HFC?
# 3. ¿Qué es el golpe de líquido?
# 4. ¿Cómo se calcula la relación de compresión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Scroll
# 2. POE
# 3. Cuando el compresor intenta comprimir líquido
# 4. Presión absoluta de descarga entre presión absoluta de succión
# 
# </details>
# 
# ### Pregunta de práctica
# Un compresor hermético se caracteriza porque…
# - A) El motor y el compresor van sellados en un mismo casco
# - B) Se puede abrir con tornillos
# - C) Tiene el motor afuera
# - D) No usa aceite
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es una unidad soldada; no se repara en campo.
# 
# </details>

# ## RF2.2 · Condensadores y evaporadores
# 
# ### Explicado fácil
# Son dos intercambiadores de calor: uno suelta el calor al aire de afuera, el otro lo recoge de lo que quieres enfriar.
# 
# ### Desarrollo
# **Intercambiadores.** El **condensador** cede calor (por aire, por agua o evaporativo); el **evaporador** lo absorbe del aire, del agua o del producto. Las **aletas** aumentan el área; el **ventilador** mueve el aire.
# 
# $Q=U\,A\,\Delta T$: con $U=35\ \text{W/m}^2\text{K}$, $A=12\ \text{m}^2$ y $\Delta T=13\ \text{K}$, $Q\approx5{,}5\ \text{kW}$. Si el condensador se ensucia y $U$ baja 40 %, la capacidad de cesión cae a $\approx3{,}3\ \text{kW}$: la presión de condensación sube, el compresor consume más y el equipo enfría menos.
# 
# **Referencia:** la temperatura de condensación por aire suele quedar 10 a 20 K por encima de la del aire exterior. **Evaporador:** si se escarcha o se tapa, baja el caudal de aire y se forma hielo; el **desescarche** (resistencias, gas caliente o parada) lo elimina.
# 
# **Mantenimiento:** limpiar con el equipo desenergizado, con agua a baja presión y sin doblar las aletas.
# 
# ### Sintaxis clave
# 
# ```
# Q = U·A·ΔT
# temperatura de condensación ≈ T aire + 10 a 20 K
# ```
# 


U, A = 35, 12            # W/m²K, m² (ejemplo)
T_cond, T_aire = 45, 32
Q = U*A*(T_cond-T_aire)
print("Calor cedido:", round(Q), "W =", round(Q/1000,2), "kW")
U_sucio = 0.6*U
print("Con el condensador sucio (U 40 % menor):", round(U_sucio*A*(T_cond-T_aire)), "W")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Calor cedido: 5460 W = 5.46 kW
# Con el condensador sucio (U 40 % menor): 3276 W
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace el evaporador?
# 2. ¿Cómo se limpia un condensador por aire?
# 3. ¿Qué es el desescarche?
# 4. ¿Qué sucede si el evaporador está obstruido por hielo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Absorbe calor del recinto
# 2. Con agua a baja presión o aire, con el equipo desenergizado
# 3. Eliminar la escarcha del evaporador
# 4. Cae el flujo de aire y baja la capacidad
# 
# </details>
# 
# ### Pregunta de práctica
# Un condensador sucio provoca…
# - A) Mayor presión de condensación y menor eficiencia
# - B) Menor presión de descarga
# - C) Menos consumo
# - D) Más enfriamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cede peor el calor, y el compresor trabaja más.
# 
# </details>

# ## RF2.3 · Dispositivos de expansión y accesorios
# 
# ### Explicado fácil
# La válvula es la 'llave' que dosifica cuánto refrigerante entra al evaporador. Los accesorios cuidan que el circuito esté limpio, seco y protegido.
# 
# ### Desarrollo
# **Expansión y accesorios.**
# 
# | Dispositivo | Cómo regula | Uso típico |
# |---|---|---|
# | Tubo capilar | Fijo (largo y diámetro) | Neveras, equipos pequeños |
# | TXV | Sobrecalentamiento con bulbo | Comercial, split medianos |
# | EEV | Electrónico, variable | Inverter, VRF |
# 
# **Accesorios:** filtro secador (retiene humedad y partículas; se cambia cada vez que se abre el circuito), visor de líquido, acumulador de succión (protege al compresor del líquido), separador de aceite, recibidor, solenoide, presostatos y válvulas de servicio.
# 
# **Por qué importa la humedad:** forma ácidos con el aceite y refrigerante y puede congelarse en el dispositivo de expansión, tapando el flujo. Por eso se hace **vacío profundo** antes de cargar.
# 
# **Carga crítica:** en un sistema con capilar, la masa de refrigerante debe ser exacta; con TXV hay más tolerancia.
# 
# #### 💬 Conversación de estudio: «El equipo enfría poco»
# 
# **Clienta Rosa:** Mi aire acondicionado sopla pero la casa no se enfría.
# 
# **Técnico Ernesto:** ¿Hay hielo en la unidad interior o en las tuberías?
# 
# **Rosa:** Sí, en la tubería gruesa.
# 
# **Técnico Ernesto:** Hielo en la succión suele indicar poco flujo de calor al evaporador. Primero revisaría el filtro y el ventilador: un filtro tapado deja pasar poco aire.
# 
# **Rosa:** El filtro estaba muy sucio, ya lo lavé.
# 
# **Técnico Ernesto:** Dejamos que se derrita y volvemos a medir. Si el hielo reaparece, medimos presiones, sobrecalentamiento y subenfriamiento. Un sobrecalentamiento alto con subenfriamiento bajo apuntaría a poco gas; uno bajo, a poco aire o a un evaporador sucio.
# 
# **Rosa:** ¿Y por qué no le agrega gas de una vez?
# 
# **Técnico Ernesto:** Porque agregar sin medir puede ser peor, y porque si falta gas hay una fuga que primero se repara. Medimos, luego decidimos.
# 
# ### Fórmulas y reglas
# 
# ```
# TXV: mantiene sobrecalentamiento
# capilar: fijo
# filtro secador: siempre reemplazar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Dispositivo         Control                    Uso típico
# ------------------  -------------------------  ---------------------------
# Tubo capilar        Fijo (longitud y diámetro) Neveras, equipos pequeños
# Válvula TXV         Sobrecalentamiento         Comercial, split medianos
# Válvula EEV         Electrónico, variable      Inverter, VRF, comercial
# Filtro secador      Retiene humedad/partículas Siempre tras abrir el circuito
# ```

# ### Ejercicios
# 1. ¿Qué dispositivo de expansión no tiene partes móviles?
# 2. ¿Cuándo se cambia el filtro secador?
# 3. ¿Qué protege el acumulador de succión?
# 4. ¿Qué problema causa la humedad dentro del circuito?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El tubo capilar
# 2. Cada vez que se abre el circuito
# 3. Al compresor del retorno de líquido
# 4. Ácidos y congelación en la expansión
# 
# </details>
# 
# ### Pregunta de práctica
# La válvula de expansión termostática regula el flujo según…
# - A) La presión del filtro
# - B) El voltaje
# - C) El sobrecalentamiento a la salida del evaporador
# - D) El color del aceite
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Su bulbo mide la temperatura de salida del evaporador.
# 
# </details>

# # Bloque RF3

# ## RF3.1 · Herramientas e instrumentos del técnico
# 
# ### Explicado fácil
# Un buen técnico mide antes de cambiar piezas: con el juego de instrumentos correcto se 've' lo que pasa dentro del circuito.
# 
# ### Desarrollo
# **Herramientas básicas.**
# 
# - **Manifold** con manómetros de baja (azul) y alta (rojo) y manguera de servicio (amarilla).
# - **Vacuómetro** digital (micrones) y **bomba de vacío** de dos etapas.
# - **Balanza** electrónica para cargar por masa.
# - **Máquina de recuperación** y cilindro de recuperación.
# - Termómetros de contacto, **pinza amperimétrica**, multímetro con capacímetro.
# - **Detector de fugas** electrónico, agua jabonosa.
# - Cortatubos, abocardador, expansor, equipo de soldar con regulador de nitrógeno.
# 
# **Calibra y revisa** mangueras y juntas: una manguera con fuga falsea la lectura y pierde refrigerante. Usa gafas, guantes y calzado adecuados; en azoteas, arnés y escalera firme. **Los manómetros leen presión relativa**; su escala de temperatura solo vale para el refrigerante impreso en ella.
# 
# ### Fórmulas y reglas
# 
# ```
# Manifold
# vacuómetro
# bomba
# balanza
# recuperadora
# pinza
# detector de fugas
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación al llegar a un servicio:
# □ EPP, permisos y zona segura (azotea, escalera, energía)
# □ Pinza amperimétrica, termómetros y manómetros calibrados
# □ Mangueras sin fugas y con juntas en buen estado
# □ Cilindro de recuperación vacío y dentro de fecha
# □ Nitrógeno y regulador para pruebas de presión
# □ Registro del equipo: marca, modelo, refrigerante y placa
# ```

# ### Ejercicios
# 1. ¿De qué color es la manguera de baja en un manifold?
# 2. ¿Con qué se carga con precisión el refrigerante?
# 3. ¿Qué equipo retira el refrigerante del sistema?
# 4. ¿Para qué sirve el detector de fugas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Azul
# 2. Con una balanza
# 3. La máquina de recuperación
# 4. Para localizar fugas de refrigerante
# 
# </details>
# 
# ### Pregunta de práctica
# El vacuómetro se usa para…
# - A) Medir la corriente
# - B) Medir la temperatura
# - C) Cargar refrigerante
# - D) Saber cuándo el circuito alcanzó el vacío adecuado
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Mide el nivel de vacío en micrones.
# 
# </details>

# ## RF3.2 · Procedimientos: recuperación, prueba de fugas, vacío y carga
# 
# ### Explicado fácil
# Hay un orden: recuperar, reparar, probar con nitrógeno, hacer vacío y recién entonces cargar. Saltar un paso cuesta un compresor.
# 
# ### Desarrollo
# **El orden de un servicio completo.**
# 
# 1. **Recuperar** el refrigerante.
# 2. **Reparar** (al soldar, pasar **nitrógeno seco** a baja presión por dentro para evitar óxido).
# 3. **Prueba de presión con nitrógeno**, nunca con aire ni oxígeno; buscar fugas con agua jabonosa.
# 4. **Vacío** hasta unos **500 micrones** (o lo que indique el fabricante) y comprobar que **no sube** al cerrar la válvula (prueba de mantenimiento del vacío).
# 5. **Carga** por masa con balanza, o por sobrecalentamiento y subenfriamiento. Las mezclas, en fase líquida.
# 6. **Verificación:** corriente, temperaturas, presiones, ausencia de fugas.
# 
# **Por qué nitrógeno:** inerte y seco. El oxígeno con aceite es explosivo y el aire contiene humedad. **Registra** lo que hiciste: vacío alcanzado, carga final, corriente y observaciones.
# 
# **Error típico:** hacer vacío con el sistema abierto a una fuga: la bomba aspira aire y el vacuómetro no baja.
# 
# ### Fórmulas y reglas
# 
# ```
# Recuperar → reparar → nitrógeno → vacío (≈ 500 micrones) → cargar → verificar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Registro de servicio (modelo):
# Equipo: ___   Refrigerante: ___   Carga de placa: ___ g
# Vacío alcanzado: ___ micrones   Sube a: ___ en 10 min
# Carga final: ___ g   Sobrecalentamiento: ___ K   Subenfriamiento: ___ K
# Corriente del compresor: ___ A (placa: ___ A)
# Fugas detectadas: sí / no   Observaciones: ___
# ```

# ### Ejercicios
# 1. ¿Con qué gas se hace la prueba de presión?
# 2. ¿Para qué se circula nitrógeno al soldar?
# 3. ¿A cuántos micrones se suele hacer el vacío?
# 4. ¿Se debe usar oxígeno para presurizar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con nitrógeno seco
# 2. Para evitar óxido en el interior de la tubería
# 3. 500
# 4. No
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de cargar un sistema se debe…
# - A) Soldar sin nitrógeno
# - B) Llenar con aire
# - C) Hacer vacío y comprobar que se mantiene
# - D) Soplar con oxígeno
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El vacío elimina aire y humedad.
# 
# </details>

# ## RF3.3 · Sobrecalentamiento y subenfriamiento
# 
# ### Explicado fácil
# Son los dos 'signos vitales' del sistema: te dicen si el refrigerante está bien cargado y si el evaporador y el condensador trabajan como deben.
# 
# ### Desarrollo
# **Los signos vitales del circuito.**
# 
# $$SH=T_{succión}-T_{sat}(P_{baja}),\qquad SC=T_{sat}(P_{alta})-T_{líquido}.$$
# 
# Con R-134a, $P_{baja}=190\ \text{kPa}_{man}$ → $\approx291\ \text{kPa}_{abs}$ → $T_{sat}\approx-0{,}2\ °\text{C}$; si la línea marca 6 °C, $SH\approx6\ \text{K}$. Con $P_{alta}=900\ \text{kPa}_{man}$ → $T_{sat}\approx39{,}4\ °\text{C}$; con línea de líquido a 33 °C, $SC\approx6\ \text{K}$.
# 
# | SH | SC | Posible causa |
# |---|---|---|
# | Alto | Bajo | Falta de refrigerante |
# | Bajo | Alto | Exceso de carga o condensador obstruido |
# | Alto | Normal/alto | Restricción antes del evaporador |
# 
# Valores típicos: SH de 5 a 8 K y SC de 4 a 8 K **con TXV**; verifica siempre las especificaciones del fabricante. Mide presión y temperatura **en el mismo punto**, con el sistema estable.
# 
# #### 💬 Conversación de estudio: «Leer el manifold»
# 
# **Instructora Valeria:** Tengo un equipo con R-134a: baja a 190 kPa manométricos y la línea de succión a 6 °C. ¿Qué sobrecalentamiento tiene?
# 
# **Alumno Kevin:** Primero paso a absoluta: 190 más 101,3, unos 291 kPa. En la tabla P-T, eso es casi 0 °C. Entonces el SH es 6 menos 0: unos 6 K.
# 
# **Instructora Valeria:** ¿Está bien?
# 
# **Kevin:** Para una TXV, de 5 a 8 K es lo normal, así que sí.
# 
# **Instructora Valeria:** Ahora la alta: 900 kPa manométricos y la línea de líquido a 33 °C.
# 
# **Kevin:** 900 más 101,3 son 1001; la tabla da cerca de 39 °C. El subenfriamiento sería 39 menos 33: unos 6 K, también normal.
# 
# **Instructora Valeria:** Y si el SH fuera 20 K y el SC 1 K, ¿qué sospecharías?
# 
# **Kevin:** Falta de gas: poco líquido en el condensador y vapor muy recalentado.
# 
# **Instructora Valeria:** Bien. Lo siguiente es buscar la fuga y reparar antes de recargar.
# 
# ### Sintaxis clave
# 
# ```
# SH = T_succión − T_sat(P_baja)
# SC = T_sat(P_alta) − T_línea líquido
# ```
# 


# R-134a: presión absoluta (kPa) y temperatura de saturación (°C), valores de referencia redondeados
TAB = [(200.6,-10),(292.8,0),(414.6,10),(571.7,20),(770.2,30),(1016.6,40),(1318,50)]
def tsat(p_kpa):
    for (p0,t0),(p1,t1) in zip(TAB,TAB[1:]):
        if p0 <= p_kpa <= p1: return t0+(t1-t0)*(p_kpa-p0)/(p1-p0)
    raise ValueError("fuera de la tabla")
p_baja_man = 190          # kPa manométrica
p_alta_man = 900
sat_b = tsat(p_baja_man+101.3)
sat_a = tsat(p_alta_man+101.3)
T_succion, T_liquido = 6.0, 33.0
print("Tsat baja:", round(sat_b,1), "°C   Tsat alta:", round(sat_a,1), "°C")
print("Sobrecalentamiento:", round(T_succion-sat_b,1), "K")
print("Subenfriamiento:", round(sat_a-T_liquido,1), "K")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Tsat baja: -0.2 °C   Tsat alta: 39.4 °C
# Sobrecalentamiento: 6.2 K
# Subenfriamiento: 6.4 K
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el sobrecalentamiento?
# 2. ¿Para qué sirve la tabla P-T?
# 3. ¿Qué indica un subenfriamiento muy alto?
# 4. ¿Cuál es el SH típico con TXV?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Temperatura de la succión menos la temperatura de saturación
# 2. Para convertir presión en temperatura de saturación
# 3. Sobrecarga o restricción en el condensador
# 4. De 5 a 8 K
# 
# </details>
# 
# ### Pregunta de práctica
# Si el sobrecalentamiento es muy alto y el subenfriamiento muy bajo, lo más probable es…
# - A) Filtro limpio
# - B) Exceso de refrigerante
# - C) Falta de refrigerante
# - D) Compresor nuevo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Poca carga: vapor demasiado caliente y poco líquido en el condensador.
# 
# </details>

# # Bloque RF4

# ## RF4.1 · Refrigeración doméstica y comercial
# 
# ### Explicado fácil
# Una nevera y un cuarto frío funcionan con el mismo ciclo, solo cambian el tamaño, el refrigerante y el control.
# 
# ### Desarrollo
# **Nevera doméstica.** Sistema sellado: compresor hermético, condensador, filtro secador, **tubo capilar** y evaporador. Control con termostato (o placa electrónica), relé de arranque y protector térmico. El sistema **no frost** añade ventilador, resistencia de desescarche y temporizador.
# 
# **Refrigerantes:** R-134a y, en equipos nuevos, **R-600a** (inflamable, carga de unas decenas de gramos). Con R-600a no se usa llama sin recuperar, ventilar y comprobar.
# 
# **Comercial:** vitrinas, cuartos fríos y congeladores con unidad condensadora, **TXV o EEV**, presostatos y desescarche programado.
# 
# | Conservación | Temperatura de referencia |
# |---|---|
# | Refrigerados | 0 a 5 °C |
# | Congelados | −18 °C o menos |
# 
# **Cadena de frío:** un producto que se descongela y se vuelve a congelar pierde calidad y puede ser inseguro.
# 
# ### Fórmulas y reglas
# 
# ```
# Doméstico: sellado, capilar
# Comercial: TXV/EEV, presostatos, desescarche
# ```
# 

# ### Otro ejemplo
# 
# ```
# Nevera no frost - componentes de control:
# • Termostato o controlador electrónico
# • Ventilador del evaporador y del condensador
# • Resistencia de desescarche + termostato de desescarche (bimetal)
# • Temporizador o placa electrónica
# • Compresor con relé y protector térmico
# ```

# ### Ejercicios
# 1. ¿Qué dispositivo de expansión usa una nevera doméstica?
# 2. ¿A qué temperatura se conserva la carne congelada?
# 3. ¿Qué incluye el sistema no frost además del ventilador?
# 4. ¿Qué refrigerante inflamable usan muchas neveras nuevas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un tubo capilar
# 2. −18 °C o menos
# 3. Resistencia de desescarche
# 4. R-600a
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Por qué hay que ser cuidadoso al reparar una nevera con R-600a?
# - A) Porque es inflamable
# - B) Porque es radiactivo
# - C) Porque es venenoso
# - D) Porque no se puede recuperar
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El isobutano es A3: ventilar y evitar fuentes de ignición.
# 
# </details>

# ## RF4.2 · Aire acondicionado: split e inverter
# 
# ### Explicado fácil
# Un aire acondicionado es una nevera 'al revés': saca el calor de la habitación y lo bota afuera, y además controla la humedad.
# 
# ### Desarrollo
# **Split.** Unidad **interior** (evaporador, ventilador, filtro, drenaje) y **exterior** (compresor, condensador, ventilador), unidas por dos tubos de cobre aislados: **líquido** (delgado) y **succión/gas** (grueso) más el cableado.
# 
# **Inverter:** compresor de velocidad variable, más eficiente y silencioso; usa sensores y válvula EEV. **Bomba de calor:** una **válvula de 4 vías** invierte el ciclo para calentar.
# 
# **Eficiencia.** $EER=\dfrac{\text{BTU/h}}{W}$ y $COP=\dfrac{EER}{3{,}412}$. Un equipo de 12 000 BTU/h que consume 1100 W: $EER=10{,}9$ y $COP=3{,}2$. Funcionando 8 h al día durante 30 días consume unos 264 kWh.
# 
# **Instalación:** pendiente del drenaje, abocardado correcto, prueba con nitrógeno, vacío, apertura de válvulas y verificación de corriente. **Mantenimiento:** filtros cada pocas semanas, serpentines una o dos veces al año y drenaje libre.
# 
# ### Sintaxis clave
# 
# ```
# EER = BTU/h ÷ W
# COP = EER/3,412
# split: interior + exterior
# ```
# 


btu, watts = 12000, 1100
EER = btu/watts
print("EER:", round(EER,2), "  COP:", round(EER/3.412,2))
horas, tarifa = 8*30, 0.10
kwh = watts/1000*horas
print("Consumo mensual:", round(kwh), "kWh  →", round(kwh*tarifa,1), "USD")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# EER: 10.91   COP: 3.2
# Consumo mensual: 264 kWh  → 26.4 USD
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace la válvula de 4 vías?
# 2. ¿Cuántos BTU/h tiene un equipo de 1 tonelada?
# 3. ¿Cómo se calcula el EER?
# 4. ¿Cada cuánto se limpian los filtros?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Invierte el ciclo para calentar
# 2. 12 000
# 3. BTU/h entre vatios
# 4. Cada pocas semanas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué línea de un split es más gruesa?
# - A) El cable eléctrico
# - B) La de líquido
# - C) La de succión (gas)
# - D) Ambas iguales
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El vapor ocupa más volumen que el líquido.
# 
# </details>

# ## RF4.3 · Cálculo de carga térmica básico
# 
# ### Explicado fácil
# Antes de elegir un equipo hay que saber cuánto calor entra al local: paredes, techo, ventanas, gente, luces y aparatos.
# 
# ### Desarrollo
# **Carga térmica.** Es el calor que entra al local: $Q=U\,A\,\Delta T$ por paredes y techo, radiación por ventanas, personas (≈ 100–120 W cada una), luces y equipos, y aire exterior por infiltración o ventilación.
# 
# **Ejemplo.** Tres personas (330 W), 200 W de luces y 300 W de equipos: $830\ \text{W}\approx2832\ \text{BTU/h}$ de calor interno. Paredes: $U=1{,}8\ \text{W/m}^2\text{K}$, $A=45\ \text{m}^2$, $\Delta T=8\ \text{K}$ → 648 W. Falta sumar sol, techo e infiltración.
# 
# **Regla gruesa** para confort en clima cálido: 500–700 BTU/h por m². Para un cuarto de 20 m²: unos 12 000 BTU/h. Es solo una **estimación**; un proyecto serio usa métodos normalizados y añade 10–20 % de margen.
# 
# **Error típico:** poner un equipo sobredimensionado: enfría rápido pero no deshumidifica y arranca y para muchas veces (ciclos cortos).
# 
# #### 💬 Conversación de estudio: «Elegir el equipo»
# 
# **Dueña Patricia:** Tengo un local de 25 m² con vidrio al oeste. ¿Compro un aire de 12 000 o de 24 000 BTU/h?
# 
# **Ing. Marcelo:** Con 600 BTU/h por m² saldrían unos 15 000 BTU/h como punto de partida. Pero tienes mucho vidrio, gente y equipos. ¿Cuántas personas trabajan?
# 
# **Patricia:** Seis, más cuatro computadoras.
# 
# **Marcelo:** Seis personas son unos 660 W y cuatro computadoras unos 400 W: más de 1000 W. Eso suma unos 3600 BTU/h solo de calor interno, más el sol del oeste.
# 
# **Patricia:** Entonces el de 24 000 seguro.
# 
# **Marcelo:** No necesariamente. Si pasamos de lo necesario, el equipo enfría rápido, se apaga y no deshumidifica. Calculamos con método y probablemente aterricemos en 18 000 BTU/h, con inverter para modular.
# 
# **Patricia:** ¿Y el consumo?
# 
# **Marcelo:** Un inverter de ese tamaño tiene mejor EER. Lo comparamos por EER o SEER, no solo por el precio.
# 
# ### Sintaxis clave
# 
# ```
# Q = U·A·ΔT
# Q = m·c·ΔT
# Q_total = Σ ganancias
# margen 10–20 %
# ```
# 


area = 20          # m²
btu_m2 = 600       # regla práctica
print("Estimación gruesa:", area*btu_m2, "BTU/h")
gente, w_persona, luces, equipos = 3, 110, 200, 300
Qint = gente*w_persona + luces + equipos
print("Calor interno:", Qint, "W =", round(Qint*3.412), "BTU/h")
U, A, dT = 1.8, 45, 8
print("Paredes:", round(U*A*dT), "W")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Estimación gruesa: 12000 BTU/h
# Calor interno: 830 W = 2832 BTU/h
# Paredes: 648 W
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué fórmula calcula el calor por conducción?
# 2. ¿Qué margen se añade al cálculo?
# 3. ¿En qué se convierte casi toda la potencia de las luminarias?
# 4. ¿La regla de BTU por m² es un método exacto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Q = U·A·ΔT
# 2. 10 a 20 %
# 3. En calor
# 4. No, es una estimación gruesa
# 
# </details>
# 
# ### Pregunta de práctica
# Una persona sentada en un local aporta calor de aproximadamente…
# - A) 0 W
# - B) 5 W
# - C) 100 a 120 W
# - D) 1000 W
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El cuerpo humano emite calor sensible y latente.
# 
# </details>

# # Bloque RF5

# ## RF5.1 · Electricidad del sistema: compresor, capacitores y relés
# 
# ### Explicado fácil
# El compresor monofásico necesita un 'empujón' al arrancar: el capacitor y el relé se lo dan.
# 
# ### Desarrollo
# **Circuito eléctrico del compresor monofásico.** Tres bornes: **C** (común), **S** (arranque), **R** (marcha). Con el equipo desconectado: $R_{S-R}=R_{C-S}+R_{C-R}$. Si $R_{C-S}=3{,}2\ \Omega$ y $R_{C-R}=1{,}4\ \Omega$, esperas $4{,}6\ \Omega$ entre S y R.
# 
# Un devanado **abierto** (resistencia infinita) o con **continuidad hacia la carcasa** indica motor dañado.
# 
# **Capacitor de marcha** (µF, siempre en el circuito) y de **arranque** (solo mientras arranca). Se mide con capacímetro; un capacitor de 35 µF que mide 29 µF está 17 % bajo: cambia. **Relé de arranque** (corriente, potencial o PTC) y **protector térmico** completan el conjunto. Compara la corriente medida con la **RLA** de placa.
# 
# **Seguridad:** descarga los capacitores con una resistencia, no con un destornillador, y comprueba ausencia de tensión.
# 
# ### Sintaxis clave
# 
# ```
# R(S–R) = R(C–S) + R(C–R)
# I(medida) ≤ RLA
# capacitor ±5–10 %
# ```
# 


Rcs, Rcr = 3.2, 1.4
print("R(S–R) esperada:", round(Rcs+Rcr,2), "Ω")
RLA, I = 6.8, 7.9
print("Corriente medida / RLA:", round(I/RLA,2))
C_placa, C_med = 35, 29
print("Capacitor desviado:", round((C_placa-C_med)/C_placa*100,1), "% → cambiar" if (C_placa-C_med)/C_placa>0.10 else "% → aceptable")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# R(S–R) esperada: 4.6 Ω
# Corriente medida / RLA: 1.16
# Capacitor desviado: 17.1 % → cambiar
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide un capacímetro?
# 2. ¿Cómo se descarga un capacitor de forma segura?
# 3. Si R(C-S) = 4 Ω y R(C-R) = 2 Ω, ¿cuánto es R(S-R)?
# 4. ¿Qué indica la sigla RLA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La capacitancia en microfaradios
# 2. Con una resistencia
# 3. 6 Ω
# 4. La corriente nominal de marcha
# 
# </details>
# 
# ### Pregunta de práctica
# Los bornes del compresor monofásico son…
# - A) C (común), S (arranque) y R (marcha)
# - B) L1, L2, L3
# - C) A, B, C, D
# - D) + y –
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se identifican midiendo resistencias.
# 
# </details>

# ## RF5.2 · Diagnóstico de fallas
# 
# ### Explicado fácil
# Diagnosticar es leer síntomas: presiones, temperaturas, corriente y lo que dice el usuario. Una pieza cambiada sin medir es una pieza tirada.
# 
# ### Desarrollo
# **Tabla de tendencias** (no son reglas absolutas):
# 
# | Síntoma | Succión | Descarga | SH | SC | Causa probable |
# |---|---|---|---|---|---|
# | Poco enfriamiento | baja | baja | alto | bajo | Falta de refrigerante |
# | Poco enfriamiento | alta | baja | — | — | Compresor sin eficiencia |
# | Hielo en evaporador | baja | baja/normal | bajo | normal | Poco aire o evaporador sucio |
# | Disparo por alta presión | normal | alta | bajo | alto | Condensador sucio o sobrecarga |
# 
# **Método:** síntomas del usuario → inspección (suciedad, aceite en uniones, ruidos) → medición (tensión, corriente, presiones, SH, SC) → comparar con placa y fabricante → reparar → verificar.
# 
# **Regla:** no cambies piezas por intuición. Cambiar un compresor sin hallar la causa (por ejemplo, falta de enfriamiento del motor o humedad) lo destruirá otra vez.
# 
# ### Fórmulas y reglas
# 
# ```
# Síntoma → inspección → medición → comparación → reparación → verificación
# ```
# 

# ### Otro ejemplo
# 
# ```
# Síntoma                    Succión  Descarga  SH      SC      Causa probable
# -------------------------  -------  --------  ------  ------  ---------------------------
# Poco enfriamiento          baja     baja      alto    bajo    Falta de refrigerante
# Poco enfriamiento          alta     baja      —       —       Compresor sin eficiencia
# Poco enfriamiento, hielo   baja     baja/norm bajo    normal  Poco aire en evaporador
# Disparo por alta presión   normal   alta      bajo    alto    Condensador sucio/sobrecarga
# ```

# ### Ejercicios
# 1. ¿Qué cuadro causa un condensador sucio?
# 2. ¿Qué mide la corriente del compresor?
# 3. ¿Qué se hace antes de cambiar una pieza?
# 4. ¿Qué indica el aceite en una conexión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Alta presión de descarga
# 2. Una pinza amperimétrica
# 3. Medir y comparar con los valores del fabricante
# 4. Una posible fuga
# 
# </details>
# 
# ### Pregunta de práctica
# Presión de succión baja, sobrecalentamiento alto y subenfriamiento bajo indican…
# - A) Exceso de refrigerante
# - B) Condensador sucio
# - C) Compresor perfecto
# - D) Falta de refrigerante
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Es el cuadro típico de una fuga.
# 
# </details>

# ## RF5.3 · Mantenimiento, eficiencia y normas ambientales
# 
# ### Explicado fácil
# Un equipo limpio gasta menos, dura más y daña menos al ambiente. El mantenimiento preventivo sale más barato que la reparación.
# 
# ### Desarrollo
# **Mantenimiento preventivo.** Limpiar filtros, evaporador y condensador; revisar aislamiento térmico, bornes, ventiladores, rodamientos, drenajes y fugas; medir corriente y temperaturas; llevar registro.
# 
# **Eficiencia.** Como orden de magnitud, cada +10 K en la temperatura de condensación aumenta el consumo entre 20 % y 30 %. Mantener limpio el condensador es la medida de ahorro más barata.
# 
# **Ambiente.** Reparar fugas, no ventear, recuperar y reciclar; registrar las cargas; capacitarse y certificarse según la normativa del país.
# 
# **Seguridad.** Superficies calientes, alta tensión, trabajo en altura y cilindros de gas bien sujetos. En recintos cerrados, una fuga de refrigerante desplaza el aire (asfixia) y, con A2L o A3, puede inflamarse: ventila antes y durante.
# 
# #### 💬 Conversación de estudio: «Un contrato de mantenimiento»
# 
# **Gerente Lucía:** ¿Por qué debo pagar mantenimiento si los equipos funcionan?
# 
# **Técnico Bruno:** Porque funcionan gastando de más. Un condensador sucio sube la presión de condensación; por cada 10 K más, el consumo sube entre 20 % y 30 %.
# 
# **Lucía:** ¿Y qué hace usted en cada visita?
# 
# **Bruno:** Limpiamos filtros y serpentines, medimos corriente, presión, sobrecalentamiento y subenfriamiento, revisamos bornes y ventiladores, y dejamos un registro con fecha.
# 
# **Lucía:** ¿Y si encuentra una fuga?
# 
# **Bruno:** La reparamos, probamos con nitrógeno, hacemos vacío y recién recargamos. Nunca soltamos el gas al aire: se recupera.
# 
# **Lucía:** Entonces el mantenimiento me ahorra luz y evita paros.
# 
# **Bruno:** Y alarga la vida del compresor. Un equipo limpio y bien cargado trabaja más fresco.
# 
# ### Sintaxis clave
# 
# ```
# COP = Qe/W
# EER = BTU/h/W
# limpieza ⇒ menor presión de condensación
# ```
# 


import math
kw_base = 1.0
for dT in (0, 5, 10):
    consumo = kw_base*(1.25**(dT/10))    # ≈ +25 % por cada 10 K
    print(f"+{dT:2d} K en condensación → consumo ≈ {consumo:.2f} kW")
print("COP de un sistema con Qe = 3,5 kW y W = 1,0 kW:", 3.5/1.0)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# + 0 K en condensación → consumo ≈ 1.00 kW
# + 5 K en condensación → consumo ≈ 1.12 kW
# +10 K en condensación → consumo ≈ 1.25 kW
# COP de un sistema con Qe = 3,5 kW y W = 1,0 kW: 3.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mantenimiento reduce el consumo por alta condensación?
# 2. ¿Qué riesgo hay en un recinto cerrado con fuga de refrigerante?
# 3. ¿Qué es el EER?
# 4. ¿Se debe registrar el refrigerante cargado y recuperado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Limpiar el condensador
# 2. Asfixia e inflamabilidad
# 3. BTU/h entre vatios
# 4. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es la mejor práctica ambiental con el refrigerante usado?
# - A) Soltarlo al aire
# - B) Echarlo al desagüe
# - C) Quemarlo
# - D) Recuperarlo y entregarlo para reciclar o destruir
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Nunca se ventea: se recupera.
# 
# </details>
