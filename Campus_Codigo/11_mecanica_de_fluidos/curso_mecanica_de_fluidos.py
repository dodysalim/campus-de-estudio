#!/usr/bin/env python
# coding: utf-8

# # Mecánica de Fluidos
# 
# Propiedades, hidrostática, empuje, continuidad, Bernoulli, energía, medición de caudal, Reynolds, pérdidas en tuberías, bombas, flujo externo y canales abiertos.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **MF1**: 1. Qué es un fluido y sus propiedades; 2. Presión hidrostática y manometría; 3. Empuje y flotación (Arquímedes); 4. Fuerza sobre superficies sumergidas
# - **MF2**: 1. Caudal y ecuación de continuidad; 2. Ecuación de Bernoulli; 3. Ecuación general de la energía: bombas y turbinas; 4. Medición de caudal: Venturi, orificio, rotámetro
# - **MF3**: 1. Régimen laminar y turbulento: número de Reynolds; 2. Pérdidas por fricción: Darcy–Weisbach y diagrama de Moody; 3. Bombas: curva del sistema, punto de operación y NPSH; 4. Flujo externo: arrastre, sustentación y capa límite; 5. Flujo en canales abiertos y análisis dimensional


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


# # Bloque MF1

# ## MF1.1 · Qué es un fluido y sus propiedades
# 
# ### Idea intuitiva
# Un fluido es lo que se adapta a la forma de su recipiente: agua, aceite, aire. Un sólido se resiste a deformarse; un fluido fluye.
# 
# ### Desarrollo
# **Definición.** Un **fluido** se deforma continuamente bajo un esfuerzo cortante, por pequeño que sea.
# 
# **Propiedades.**
# 
# - Densidad $\rho=\dfrac mV$ (agua $1000$ kg/m³; aire $\approx1{,}2$ kg/m³).
# - Peso específico $\gamma=\rho g$; gravedad específica $SG=\rho/\rho_{agua}$.
# - Viscosidad dinámica $\mu$ (Pa·s) y cinemática $\nu=\mu/\rho$ (m²/s).
# - También: tensión superficial, compresibilidad y presión de vapor.
# 
# **Ley de Newton de la viscosidad:** $\tau=\mu\,\dfrac{du}{dy}$. Los fluidos *newtonianos* (agua, aire, aceites) cumplen esta relación lineal; los *no newtonianos* (pasta dental, sangre, kétchup) no.
# 
# **Ejemplo resuelto.** Aceite de $850$ kg en $1$ m³: $\rho=850$ kg/m³, $SG=0{,}85$, $\gamma=850\cdot9{,}81\approx8338$ N/m³. Con $\mu=0{,}1$ Pa·s, $du=2$ m/s sobre $dy=0{,}005$ m: $\tau=0{,}1\cdot\dfrac{2}{0{,}005}=40$ Pa.
# 
# ### Conceptos clave
# 
# - ρ = m/V
# - $\gamma = \rho g$
# - $SG = \frac{\rho }{\rho _{\mathrm{agua}}}$
# - ν $= \frac{\mu }{\rho }$
# - $\tau = \mu (\frac{du}{dy})$
# 


rho_agua, g = 1000, 9.81
m, V = 850, 1.0           # kg, m³ de un aceite
rho = m/V
print("densidad:", rho, "kg/m³  SG =", rho/rho_agua)
print("peso específico:", round(rho*g), "N/m³")
mu, du, dy = 0.1, 2.0, 0.005   # Pa·s, m/s, m
print("esfuerzo cortante:", mu*du/dy, "Pa")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# densidad: 850.0 kg/m³  SG = 0.85
# peso específico: 8338 N/m³
# esfuerzo cortante: 40.0 Pa
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la gravedad específica?
# 2. ¿Unidad de viscosidad dinámica?
# 3. ¿Un ejemplo de fluido no newtoniano?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El cociente entre la densidad del fluido y la del agua
# 2. $Pa \cdot s$
# 3. Sangre o pasta de dientes
# 
# </details>
# 
# ### Problema de autoevaluación
# Un fluido newtoniano cumple que el esfuerzo cortante…
# - A) Depende del color
# - B) Es constante
# - C) Es proporcional al gradiente de velocidad
# - D) Es cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\tau = \mu \cdot \frac{du}{dy}$.
# 
# </details>

# ## MF1.2 · Presión hidrostática y manometría
# 
# ### Idea intuitiva
# Al bucear, sientes más presión a más profundidad porque encima hay más agua. La presión depende de la profundidad, no del ancho del recipiente.
# 
# ### Desarrollo
# **Presión hidrostática.** En un fluido en reposo $P=P_0+\rho g h$: crece linealmente con la profundidad y es igual a la misma profundidad en un mismo fluido conectado. Además $P_{abs}=P_{man}+P_{atm}$ con $P_{atm}=101\,325$ Pa.
# 
# **Pascal.** La presión aplicada se transmite íntegra; en la prensa hidráulica $\dfrac{F_2}{F_1}=\dfrac{A_2}{A_1}$. En un manómetro de tubo en U, $\Delta P=\rho g\,\Delta h$; el barómetro marca $P_{atm}=\rho_{Hg}\,g\,h\approx760$ mm Hg.
# 
# **Ejemplo resuelto.** A $30$ m en agua: $P_{man}=1000\cdot9{,}81\cdot30=294{,}3$ kPa; $P_{abs}=294{,}3+101{,}3=395{,}6$ kPa $\approx3{,}9$ atm. Prensa con $A_1=0{,}01$, $A_2=0{,}5$ m² y $F_1=200$ N: $F_2=200\cdot\frac{0{,}5}{0{,}01}=10\,000$ N.
# 
# ### Conceptos clave
# 
# - $P = P_{0} + \rho gh$
# - P_abs = P_man + P_atm
# - $\frac{F_{2}}{F_{1}} = \frac{A_{2}}{A_{1}}$
# - $\Delta P = \rho g\Delta h$
# 


rho, g, Patm = 1000, 9.81, 101325
h = 30
Pman = rho*g*h
print("presión manométrica a 30 m:", round(Pman/1000,1), "kPa")
print("presión absoluta:", round((Pman+Patm)/1000,1), "kPa ≈", round((Pman+Patm)/Patm,2), "atm")
A1, A2, F1 = 0.01, 0.5, 200
print("prensa hidráulica: F2 =", F1*A2/A1, "N")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# presión manométrica a 30 m: 294.3 kPa
# presión absoluta: 395.6 kPa ≈ 3.9 atm
# prensa hidráulica: F2 = 10000.0 N
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué enuncia Pascal?
# 2. ¿Presión absoluta?
# 3. ¿Qué mide un barómetro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La presión aplicada se transmite íntegra
# 2. Manométrica más atmosférica
# 3. La presión atmosférica
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿De qué depende la presión en un punto de un fluido en reposo?
# - A) Del volumen total
# - B) De la profundidad, la densidad y g
# - C) De la forma
# - D) Del ancho del recipiente
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $P = P_{0} + \rho gh$.
# 
# </details>

# ## MF1.3 · Empuje y flotación (Arquímedes)
# 
# ### Idea intuitiva
# Un barco de acero flota y un clavo se hunde: no importa el material, importa cuánta agua desplazas comparada con tu peso.
# 
# ### Desarrollo
# **Principio de Arquímedes.** Un cuerpo sumergido recibe un empuje igual al peso del fluido que desplaza:
# 
# $$E=\rho_f\,g\,V_{sum}.$$
# 
# Flota si su densidad media es menor que la del fluido; en equilibrio de flotación $W=E$. Un cuerpo flotante es **estable** si el metacentro queda por encima del centro de gravedad. Aplicaciones: barcos, submarinos, globos, densímetros.
# 
# **Ejemplo resuelto.** Bloque de $600$ kg en $1$ m³: $\rho=600$ kg/m³ $<1000$, flota con fracción sumergida $\dfrac{600}{1000}=60\%$. Sumergido por completo el empuje sería $9810$ N frente a un peso de $5886$ N.
# 
# ### Conceptos clave
# 
# - $E = \rho _{f} \cdot g \cdot V_{\mathrm{sum}}$
# - flota si $\rho _{\mathrm{cuerpo}} < \rho _{\mathrm{fluido}}$
# - equilibrio: $W = E$
# 


rho_agua, g = 1000, 9.81
m_bloque, V_bloque = 600, 1.0
print("densidad del bloque:", m_bloque/V_bloque, "→", "flota" if m_bloque/V_bloque < rho_agua else "se hunde")
fraccion = (m_bloque/V_bloque)/rho_agua
print(f"fracción sumergida: {fraccion:.0%}")
print("empuje si se sumerge todo:", rho_agua*g*V_bloque, "N  peso:", m_bloque*g, "N")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# densidad del bloque: 600.0 → flota
# fracción sumergida: 60%
# empuje si se sumerge todo: 9810.0 N  peso: 5886.0 N
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿A qué es igual el empuje?
# 2. ¿Cómo flota un barco de acero?
# 3. ¿Qué determina la estabilidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Al peso del fluido desplazado
# 2. Su forma hueca baja la densidad media
# 3. La posición del metacentro
# 
# </details>
# 
# ### Problema de autoevaluación
# Un cuerpo flota si…
# - A) Es grande
# - B) Su densidad media es menor que la del fluido
# - C) Es liso
# - D) Es de metal
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El empuje supera el peso.
# 
# </details>

# ## MF1.4 · Fuerza sobre superficies sumergidas
# 
# ### Idea intuitiva
# Una compuerta de una represa soporta el empuje del agua. Como la presión crece con la profundidad, la fuerza no actúa en el centro, sino más abajo.
# 
# ### Desarrollo
# **Fuerza sobre una superficie plana.** Para un área $A$ con centroide a profundidad $h_c$:
# 
# $$F=\rho\,g\,h_c\,A,\qquad y_{cp}=y_c+\frac{I_c}{y_c\,A},\qquad I_c^{\text{(rectángulo)}}=\frac{bh^3}{12}.$$
# 
# El **centro de presión** queda más profundo que el centroide. En superficies curvas se calculan componentes: la horizontal (como la proyección plana) y la vertical (peso del fluido sobre la superficie).
# 
# **Ejemplo resuelto.** Compuerta de $b=2$ m, $h=3$ m con borde superior a $1$ m: $h_c=2{,}5$, $A=6$ m², $F=1000\cdot9{,}81\cdot2{,}5\cdot6=147{,}2$ kN. $I_c=\frac{2\cdot27}{12}=4{,}5$ y $y_{cp}=2{,}5+\frac{4{,}5}{2{,}5\cdot6}=2{,}8$ m.
# 
# #### 💬 Conversación de estudio: «Presión en un fluido»
# 
# **Ingeniero Pedro:** A 10 m de profundidad en agua, ¿qué presión manométrica hay?
# 
# **Alumna Laura:** P = ρ g h = 1 000 · 9,8 · 10 ≈ 98 kPa.
# 
# **Pedro:** ¿Y para qué sirve un manómetro?
# 
# **Laura:** Mide diferencias de presión por la altura de una columna. Y el empuje sobre un cuerpo sumergido es el peso del fluido desalojado.
# 
# ### Conceptos clave
# 
# - $F = \rho g$ h_c A
# - y_cp = y_c + I_c/(y_c A)
# - I_c(rect) $= b \frac{h^{3}}{12}$
# 


rho, g = 1000, 9.81
b, h, prof_sup = 2.0, 3.0, 1.0      # ancho, alto de la compuerta; profundidad de su borde superior
A = b*h; hc = prof_sup + h/2
F = rho*g*hc*A
Ic = b*h**3/12
ycp = hc + Ic/(hc*A)
print("fuerza:", round(F/1000,1), "kN")
print("centro de presión a", round(ycp,3), "m de profundidad (centroide:", hc, "m)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# fuerza: 147.2 kN
# centro de presión a 2.8 m de profundidad (centroide: 2.5 m)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el momento de inercia de un rectángulo?
# 2. ¿Cómo se calcula F sobre una placa plana?
# 3. ¿Cómo es la componente vertical en superficies curvas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\frac{bh^{3}}{12}$
# 2. $\rho g$ h_c A
# 3. El peso del fluido sobre la superficie
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Dónde está el centro de presión respecto al centroide?
# - A) Coincide
# - B) Más profundo
# - C) Al lado
# - D) Más arriba
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La presión aumenta con la profundidad.
# 
# </details>

# # Bloque MF2

# ## MF2.1 · Caudal y ecuación de continuidad
# 
# ### Idea intuitiva
# Si aprietas la manguera con el dedo, el agua sale más rápido: la misma cantidad de agua por segundo pasa por una abertura más pequeña.
# 
# ### Desarrollo
# **Caudal.** Volumétrico $Q=A\,v$ (m³/s) y másico $\dot m=\rho A v$.
# 
# **Continuidad.** Flujo incompresible estacionario: $A_1v_1=A_2v_2$. Compresible: $\rho_1A_1v_1=\rho_2A_2v_2$. Una **línea de corriente** es tangente a la velocidad. Tipos de flujo: laminar o turbulento, estacionario o no, ideal (sin fricción) o real.
# 
# **Ejemplo resuelto.** Tubo de $10$ cm que se reduce a $5$ cm, con $v_1=2$ m/s: $Q=\frac{\pi(0{,}10)^2}{4}\cdot2=15{,}71$ L/s. Como el área cae a la cuarta parte, $v_2=8$ m/s.
# 
# ### Conceptos clave
# 
# - $Q = A v$
# - ṁ $= \rho A v$
# - $A_{1}v_{1} = A_{2}v_{2}$
# 


import math
d1, d2, v1 = 0.10, 0.05, 2.0   # diámetros (m), velocidad en 1 (m/s)
A = lambda d: math.pi*d**2/4
Q = A(d1)*v1
v2 = Q/A(d2)
print("caudal:", round(Q*1000,2), "L/s")
print("velocidad en la sección estrecha:", round(v2,2), "m/s")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# caudal: 15.71 L/s
# velocidad en la sección estrecha: 8.0 m/s
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué enuncia la continuidad?
# 2. ¿Unidad de caudal?
# 3. ¿Qué es una línea de corriente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Q es constante en flujo incompresible estacionario
# 2. $\mathrm{m^3/s}$
# 3. Una curva tangente a la velocidad en cada punto
# 
# </details>
# 
# ### Problema de autoevaluación
# Si el diámetro se reduce a la mitad, la velocidad…
# - A) Se reduce a la mitad
# - B) Se cuadruplica
# - C) No cambia
# - D) Se duplica
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El área baja a un cuarto: v sube 4×.
# 
# </details>

# ## MF2.2 · Ecuación de Bernoulli
# 
# ### Idea intuitiva
# Es la conservación de la energía para fluidos: la energía de un trocito de agua se reparte entre presión, velocidad y altura; si una sube, otra baja.
# 
# ### Desarrollo
# **Bernoulli** (flujo ideal, estacionario, incompresible, sobre una línea de corriente):
# 
# $$\begin{gathered}\frac P{\rho g}+\frac{v^2}{2g}+z=\text{cte},\qquad \Longleftrightarrow \\ P+\tfrac12\rho v^2+\rho g z=\text{cte}.\end{gathered}$$
# 
# Son alturas de presión, de velocidad y de elevación. Casos: **Torricelli** $v=\sqrt{2gh}$; **Venturi** (en el estrechamiento sube $v$ y baja $P$: $\Delta P=\frac12\rho(v_2^2-v_1^2)$); tubo de Pitot; sustentación. Limitaciones: sin fricción, bombas, turbinas ni transferencia de calor.
# 
# **Ejemplo resuelto.** Tanque con salida a $2{,}5$ m bajo la superficie: $v=\sqrt{2\cdot9{,}81\cdot2{,}5}=7{,}0$ m/s. Venturi con $v_1=2$ y $v_2=8$ m/s: $\Delta P=\frac12\cdot1000\,(64-4)=30$ kPa.
# 
# ### Conceptos clave
# 
# - P + ½ρv² + ρgz = cte
# - Torricelli: $v = \sqrt{2gh}$
# - Venturi: $\Delta P = \tfrac{1}{2}\rho (v_{2}^{2} - v_{1}^{2})$
# 


import math
g = 9.81
h = 2.5
print("velocidad de salida (Torricelli):", round(math.sqrt(2*g*h),2), "m/s")
rho, v1, v2 = 1000, 2.0, 8.0
print("caída de presión en el Venturi:", round(0.5*rho*(v2**2 - v1**2)/1000,1), "kPa")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# velocidad de salida (Torricelli): 7.0 m/s
# caída de presión en el Venturi: 30.0 kPa
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué supone Bernoulli?
# 2. ¿Qué calcula Torricelli?
# 3. ¿Qué mide un tubo de Pitot?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Flujo ideal, estacionario e incompresible
# 2. La velocidad de salida por un orificio
# 3. La velocidad del flujo
# 
# </details>
# 
# ### Problema de autoevaluación
# En el estrechamiento de un Venturi…
# - A) La presión disminuye
# - B) La presión aumenta
# - C) La presión no cambia
# - D) Cambia la densidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Mayor velocidad, menor presión.
# 
# </details>

# ## MF2.3 · Ecuación general de la energía: bombas y turbinas
# 
# ### Idea intuitiva
# Bernoulli no incluye la bomba que empuja el agua ni la fricción que la frena. La ecuación de la energía suma esas ayudas y pérdidas.
# 
# ### Desarrollo
# **Ecuación de la energía.**
# 
# $$\frac{P_1}\gamma+\frac{v_1^2}{2g}+z_1+h_{bomba}-h_{turbina}-h_{perd}=\frac{P_2}\gamma+\frac{v_2^2}{2g}+z_2.$$
# 
# Potencia hidráulica $P_h=\gamma\,Q\,H$; potencia al eje $P_{eje}=\dfrac{P_h}{\eta}$. El coeficiente de energía cinética $\alpha$ vale $2$ en laminar y $\approx1{,}05$ en turbulento. Es la herramienta diaria en sistemas de tuberías reales.
# 
# **Ejemplo resuelto.** $Q=0{,}02$ m³/s, $H=35$ m, $\eta=0{,}70$: $P_h=1000\cdot9{,}81\cdot0{,}02\cdot35=6867$ W; $P_{eje}=\frac{6867}{0{,}70}=9810$ W $=13{,}16$ hp.
# 
# ### Conceptos clave
# 
# - H_bomba = ΔP/γ + Δv²/2g + Δz + h_L
# - P_hid $= \gamma Q H$
# - P_eje $= \frac{P_{\mathrm{hid}}}{\eta }$
# 


g, rho = 9.81, 1000
Q, H, eta = 0.02, 35, 0.70
P_hid = rho*g*Q*H
print("potencia hidráulica:", round(P_hid), "W")
print("potencia al eje:", round(P_hid/eta), "W =", round(P_hid/eta/745.7,2), "hp")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# potencia hidráulica: 6867 W
# potencia al eje: 9810 W = 13.16 hp
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué añade respecto a Bernoulli?
# 2. ¿Qué relación da la potencia al eje?
# 3. ¿Qué significa h_L?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Bombas, turbinas y pérdidas
# 2. Potencia hidráulica dividida por la eficiencia
# 3. Pérdidas de carga por fricción y accesorios
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cómo se calcula la potencia hidráulica?
# - A) $\rho \cdot v$
# - B) $P \cdot A$
# - C) $m \cdot a$
# - D) $\gamma \cdot Q \cdot H$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Peso específico × caudal × altura.
# 
# </details>

# ## MF2.4 · Medición de caudal: Venturi, orificio, rotámetro
# 
# ### Idea intuitiva
# Para saber cuánta agua pasa por un tubo, se mide una diferencia de presión y se deduce el caudal.
# 
# ### Desarrollo
# **Medidores de presión diferencial** (Venturi, placa orificio, tobera):
# 
# $$Q=C_d\,A_2\sqrt{\frac{2\,\Delta P}{\rho\,(1-\beta^4)}},\qquad \beta=\frac{d_2}{d_1},$$
# 
# con $C_d\approx0{,}98$ (Venturi) y $\approx0{,}6$ (orificio). Otros: rotámetro, electromagnético, ultrasónico, turbina, Coriolis (másico), vórtices. Se elige según precisión, costo, fluido, pérdida de carga y rango; la calibración es clave.
# 
# **Ejemplo resuelto.** $\Delta P=20$ kPa, $d_1=10$ cm, $d_2=5$ cm ($\beta=0{,}5$), $C_d=0{,}98$: $Q=0{,}98\cdot1{,}963\times10^{-3}\sqrt{\frac{40\,000}{1000\cdot0{,}9375}}=12{,}57$ L/s.
# 
# #### 💬 Conversación de estudio: «El agua en movimiento»
# 
# **Técnica Rosa:** Por una tubería de 0,1 m² de área pasa agua a 2 m/s. ¿Cuál es el caudal?
# 
# **Aprendiz Jorge:** Q = A·v = 0,2 m³/s.
# 
# **Rosa:** Si la tubería se reduce a la mitad del área, ¿qué pasa con la velocidad?
# 
# **Jorge:** Por continuidad, se duplica: 4 m/s. Y por Bernoulli, al aumentar la velocidad baja la presión.
# 
# **Rosa:** ¿Dónde usamos eso?
# 
# **Jorge:** En el tubo Venturi, para medir caudal con la diferencia de presión. Y con la ecuación de la energía agregamos bombas y turbinas.
# 
# ### Conceptos clave
# 
# - Q = C_d $A_{2} \sqrt{\frac{2\Delta P}{\rho (1 - \beta ^{4})}}$
# - $\beta = \frac{d_{2}}{d_{1}}$
# 


import math
rho, dP = 1000, 20000      # Pa
d1, d2, Cd = 0.10, 0.05, 0.98
beta = d2/d1; A2 = math.pi*d2**2/4
Q = Cd*A2*math.sqrt(2*dP/(rho*(1-beta**4)))
print("caudal por Venturi:", round(Q*1000,2), "L/s")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# caudal por Venturi: 12.57 L/s
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué medidor mide caudal másico?
# 2. ¿Qué mide el rotámetro?
# 3. ¿Qué es $\beta$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Coriolis
# 2. Caudal con un flotador en un tubo cónico
# 3. La relación de diámetros $\frac{d_{2}}{d_{1}}$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué miden los medidores de presión diferencial?
# - A) La caída de presión para deducir el caudal
# - B) La temperatura
# - C) La densidad
# - D) El color
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Q depende de $\sqrt{\Delta }P$.
# 
# </details>

# # Bloque MF3

# ## MF3.1 · Régimen laminar y turbulento: número de Reynolds
# 
# ### Idea intuitiva
# El humo de una vela sube liso al principio (laminar) y luego se agita en remolinos (turbulento). El número de Reynolds dice en qué régimen está.
# 
# ### Desarrollo
# **Número de Reynolds.**
# 
# $$\begin{gathered}Re=\frac{\rho\,v\,D}{\mu}=\frac{vD}{\nu} \\ \left(\frac{\text{inercia}}{\text{viscosidad}}\right).\end{gathered}$$
# 
# En tubos: laminar $Re<2300$; transición $2300$–$4000$; turbulento $Re>4000$. En laminar el perfil es parabólico ($v_{máx}=2v_{prom}$) y $f=\dfrac{64}{Re}$; en turbulento el perfil es más plano y hay mezcla. El régimen decide cómo se calculan la fricción y la transferencia de calor.
# 
# **Ejemplo resuelto.** Agua ($\mu=10^{-3}$ Pa·s) en $D=5$ cm: con $v=0{,}02$ m/s, $Re=1000$ (laminar); con $v=0{,}5$ m/s, $Re=25\,000$ (turbulento).
# 
# ### Conceptos clave
# 
# - $\operatorname{Re} = \frac{\rho vD}{\mu }$
# - laminar $< 2300$
# - turbulento $> 4000$
# - f = 64/Re (laminar)
# 


rho, mu = 1000, 1.0e-3
D = 0.05
for v in (0.02, 0.5):
    Re = rho*v*D/mu
    print(f"v={v} m/s → Re={Re:.0f} →", "laminar" if Re<2300 else "turbulento" if Re>4000 else "transición")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# v=0.02 m/s → Re=1000 → laminar
# v=0.5 m/s → Re=25000 → turbulento
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Re crítico en tuberías?
# 2. ¿Cuál es el perfil en laminar?
# 3. ¿Cuánto vale f en laminar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\approx 2300$
# 2. Parabólico
# 3. 64/Re
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué compara el número de Reynolds?
# - A) Inercia y viscosidad
# - B) Presión y temperatura
# - C) Masa y volumen
# - D) Calor y trabajo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Fuerzas de inercia frente a viscosas.
# 
# </details>

# ## MF3.2 · Pérdidas por fricción: Darcy–Weisbach y diagrama de Moody
# 
# ### Idea intuitiva
# El agua roza con las paredes del tubo y pierde energía, como un auto que frena en un camino de tierra. A mayor longitud, velocidad y rugosidad, más pérdida.
# 
# ### Desarrollo
# **Darcy–Weisbach.**
# 
# $$h_f=f\,\frac LD\,\frac{v^2}{2g},\qquad h_m=K\frac{v^2}{2g},\qquad h_L=h_f+\sum h_m .$$
# 
# El factor $f$ depende de $Re$ y de la rugosidad relativa $\varepsilon/D$ (diagrama de Moody o **Haaland**: $\dfrac1{\sqrt f}\approx-1{,}8\log_{10}\!\left[\left(\frac{\varepsilon/D}{3{,}7}\right)^{1,11}+\frac{6{,}9}{Re}\right]$). Hazen–Williams es una alternativa empírica para agua.
# 
# **Ejemplo resuelto.** $D=5$ cm, $L=100$ m, $\varepsilon=4{,}6\times10^{-5}$ m, $v=2$ m/s: $Re=10^5$, $f=0{,}0217$, $h_f=8{,}84$ m. Dos codos ($K=0{,}9$) y una válvula ($K=10$): $h_m=11{,}8\cdot\frac{4}{19{,}62}=2{,}41$ m. Total $11{,}25$ m.
# 
# ### Conceptos clave
# 
# - h_f $= f$ (L/D) $\frac{v^{2}}{2g}$
# - Haaland
# - h_m $= K \frac{v^{2}}{2g}$
# - h_L = h_f $+ \sum h_{m}$
# 


import math
rho, mu, g = 1000, 1.0e-3, 9.81
D, L, eps, v = 0.05, 100, 4.6e-5, 2.0
Re = rho*v*D/mu
f = (-1.8*math.log10((eps/D/3.7)**1.11 + 6.9/Re))**-2
hf = f*(L/D)*v**2/(2*g)
hm = (0.9*2 + 10)*v**2/(2*g)   # dos codos K=0.9 y una válvula K=10
print("Re =", round(Re), " f =", round(f,4))
print("pérdida por fricción:", round(hf,2), "m   menores:", round(hm,2), "m   total:", round(hf+hm,2), "m")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Re = 100000  f = 0.0217
# pérdida por fricción: 8.84 m   menores: 2.41 m   total: 11.25 m
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué son las pérdidas menores?
# 2. ¿Qué ecuación explícita aproxima f?
# 3. ¿Qué es K?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las de accesorios como codos y válvulas
# 2. Haaland
# 3. El coeficiente de pérdida de un accesorio
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿De qué depende el factor de fricción en régimen turbulento?
# - A) Solo la presión
# - B) Re y la rugosidad relativa
# - C) La temperatura ambiente
# - D) Solo la longitud
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Diagrama de Moody.
# 
# </details>

# ## MF3.3 · Bombas: curva del sistema, punto de operación y NPSH
# 
# ### Idea intuitiva
# Una bomba y una tubería negocian: la bomba da energía según su curva y la tubería exige según su resistencia. Donde se cruzan está el punto de operación.
# 
# ### Desarrollo
# **Curvas.** La bomba entrega $H(Q)$ decreciente; el sistema requiere $H_{sist}=H_{est}+KQ^2$ creciente. El **punto de operación** es su intersección; el mejor rendimiento está en el BEP.
# 
# **Semejanza.** $Q\propto N$, $H\propto N^2$, $P\propto N^3$ (variador de frecuencia). **Cavitación:** si la presión de succión cae bajo la de vapor se forman burbujas que dañan la bomba; se evita con $NPSH_{disp}>NPSH_{req}$. En serie se suman alturas; en paralelo, caudales.
# 
# **Ejemplo resuelto.** $H_b=40-8000Q^2$ y $H_s=15+20\,000Q^2$: $28\,000Q^2=25\Rightarrow Q=29{,}9$ L/s, $H=32{,}9$ m. Al 80 % de velocidad: $H_b=25{,}6-8000Q^2$, $Q=19{,}5$ L/s, $H=22{,}6$ m.
# 
# ### Conceptos clave
# 
# - H_sist = H_est $+ K Q^{2}$
# - $Q \propto N, H \propto N^{2}, P \propto N^{3}$
# - NPSH_d > NPSH_r
# - serie: $\sum H$
# - paralelo: $\sum Q$
# 


import numpy as np
from scipy.optimize import brentq
H_bomba = lambda Q: 40 - 8000*Q**2          # m, Q en m³/s
H_sist  = lambda Q: 15 + 20000*Q**2
Q = brentq(lambda q: H_bomba(q)-H_sist(q), 0, 0.2)
print("punto de operación: Q =", round(Q*1000,2), "L/s  H =", round(H_sist(Q),2), "m")
r = 0.8   # variador al 80 %: la curva de la bomba se escala con las leyes de semejanza
H80 = lambda Q: 40*r**2 - 8000*Q**2
Q80 = brentq(lambda q: H80(q)-H_sist(q), 0, 0.2)
print("a 80 % de velocidad: Q =", round(Q80*1000,2), "L/s  H =", round(H_sist(Q80),2), "m")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# punto de operación: Q = 29.88 L/s  H = 32.86 m
# a 80 % de velocidad: Q = 19.46 L/s  H = 22.57 m
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué causa la cavitación?
# 2. ¿Cómo cambia la potencia con la velocidad?
# 3. ¿Bombas en paralelo suman…?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Presión en la succión por debajo de la de vapor
# 2. Con el cubo
# 3. Caudales
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué es el punto de operación?
# - A) El punto de ebullición
# - B) El caudal máximo
# - C) La intersección de la curva de la bomba y la del sistema
# - D) La presión atmosférica
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Donde coinciden altura entregada y requerida.
# 
# </details>

# ## MF3.4 · Flujo externo: arrastre, sustentación y capa límite
# 
# ### Idea intuitiva
# Sacar la mano por la ventanilla de un auto en marcha: sientes el aire empujarla (arrastre). Una capa muy fina de aire pegada a la superficie decide casi todo.
# 
# ### Desarrollo
# **Fuerzas sobre cuerpos.**
# 
# $$F_D=\tfrac12\rho v^2C_DA,\qquad F_L=\tfrac12\rho v^2C_LA .$$
# 
# $C_D\approx0{,}47$ (esfera, $Re$ alto), $\approx1{,}2$ (placa perpendicular), $0{,}04$–$0{,}3$ (cuerpos aerodinámicos). **Capa límite:** región donde la velocidad pasa de $0$ a la del flujo; laminar al inicio y turbulenta desde $Re_x=\frac{\rho vx}{\mu}\approx5\times10^5$. Su separación aumenta el arrastre y provoca pérdida de sustentación (*stall*). Velocidad terminal: peso $=$ arrastre $+$ empuje.
# 
# **Ejemplo resuelto.** Auto a $30$ m/s ($108$ km/h), $C_D=0{,}30$, $A=2{,}2$ m²: $F_D=0{,}5\cdot1{,}2\cdot900\cdot0{,}30\cdot2{,}2=356$ N y $P=356\cdot30=10{,}7$ kW. Al duplicar $v$, el arrastre se multiplica por $4$ (y la potencia por $8$).
# 
# ### Conceptos clave
# 
# - F_D $= \tfrac{1}{2}\rho v^{2}C_{D} A$
# - F_L $= \tfrac{1}{2}\rho v^{2}C_{L} A$
# - Re_x $= \frac{\rho vx}{\mu }$
# - velocidad terminal
# 


rho, v = 1.2, 30.0      # aire, 30 m/s (108 km/h)
Cd, A = 0.30, 2.2
FD = 0.5*rho*v**2*Cd*A
print("arrastre:", round(FD,1), "N")
print("potencia para vencerlo:", round(FD*v/1000,2), "kW")
print("a 60 m/s el arrastre se multiplica por", (60/30)**2)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# arrastre: 356.4 N
# potencia para vencerlo: 10.69 kW
# a 60 m/s el arrastre se multiplica por 4.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la capa límite?
# 2. ¿Qué causa el stall?
# 3. ¿Qué cambia C_D?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La zona cerca de la pared donde la velocidad cambia de 0 a la del flujo
# 2. La separación de la capa límite
# 3. La forma del cuerpo y el número de Reynolds
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la velocidad se duplica, el arrastre…
# - A) Se reduce
# - B) Se duplica
# - C) Se cuadruplica
# - D) Se mantiene
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. F_D $\propto v^{2}$.
# 
# </details>

# ## MF3.5 · Flujo en canales abiertos y análisis dimensional
# 
# ### Idea intuitiva
# El río y la acequia no están llenos ni a presión: el agua fluye por gravedad con una superficie libre. Y para ensayar en modelo a escala, se usan números sin dimensiones.
# 
# ### Desarrollo
# **Manning** (flujo uniforme en canal): $v=\dfrac1n R_h^{2/3}S^{1/2}$, con $R_h=\dfrac A{P_m}$. **Froude:** $Fr=\dfrac v{\sqrt{gy}}$; subcrítico $<1$, crítico $=1$, supercrítico $>1$; el **resalto hidráulico** ocurre al pasar de supercrítico a subcrítico.
# 
# **Análisis dimensional.** El teorema $\Pi$ de Buckingham reduce las variables a grupos adimensionales ($Re$, $Fr$, $Eu$, $Ma$). Para la **semejanza** un modelo debe igualar los grupos relevantes: $Fr$ con superficie libre y $Re$ en flujos a presión.
# 
# **Ejemplo resuelto.** Canal rectangular $b=3$ m, $y=1{,}2$ m, $n=0{,}015$, $S=0{,}001$: $A=3{,}6$, $P_m=5{,}4$, $R_h=0{,}667$ m; $v=1{,}61$ m/s; $Q=5{,}79$ m³/s; $Fr=\frac{1{,}61}{\sqrt{9{,}81\cdot1{,}2}}=0{,}47$ (subcrítico).
# 
# #### 💬 Conversación de estudio: «Flujo real»
# 
# **Ingeniera Camila:** Con el número de Reynolds distingues el flujo laminar del turbulento: Re < 2 300 laminar, más de 4 000 turbulento en tubos.
# 
# **Alumno Fernando:** ¿Y las pérdidas por fricción?
# 
# **Camila:** Darcy–Weisbach: h_f = f (L/D)(v²/2g), con f del diagrama de Moody. Y una bomba opera donde su curva corta la curva del sistema; el NPSH evita la cavitación.
# 
# ### Conceptos clave
# 
# - v = (1/n) $R_{h}^{\frac{2}{3}} S^{\frac{1}{2}}$
# - R_h = A/P_m
# - $Fr = \frac{v}{\sqrt{g y}}$
# - teorema Π
# - semejanza
# 


import math
b, y, n, S, g = 3.0, 1.2, 0.015, 0.001, 9.81
A = b*y; Pm = b + 2*y; Rh = A/Pm
v = (1/n)*Rh**(2/3)*S**0.5
print("radio hidráulico:", round(Rh,3), "m  velocidad:", round(v,2), "m/s  caudal:", round(v*A,2), "m³/s")
Fr = v/math.sqrt(g*y); print("Froude:", round(Fr,2), "→", "subcrítico" if Fr<1 else "supercrítico")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# radio hidráulico: 0.667 m  velocidad: 1.61 m/s  caudal: 5.79 m³/s
# Froude: 0.47 → subcrítico
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué calcula la ecuación de Manning?
# 2. ¿Qué es el teorema Π?
# 3. ¿Qué número se iguala en modelos con superficie libre?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La velocidad en flujo uniforme en canales abiertos
# 2. Reduce variables a grupos adimensionales
# 3. Froude
# 
# </details>
# 
# ### Problema de autoevaluación
# Un Froude mayor que 1 indica flujo…
# - A) Laminar
# - B) Supercrítico
# - C) Estático
# - D) Subcrítico
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Más rápido que las ondas superficiales.
# 
# </details>
