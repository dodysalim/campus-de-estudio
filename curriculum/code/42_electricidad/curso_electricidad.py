#!/usr/bin/env python
# coding: utf-8

# # Electricidad
# 
# Desde la tensión y la Ley de Ohm hasta instalaciones, trifásica, motores, circuitos de mando, corrección del factor de potencia, energía solar y diagnóstico de fallas. Con seguridad desde el primer día.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **EL1**: 1. Tensión, corriente y resistencia; 2. Ley de Ohm, potencia y energía; 3. Circuitos serie y paralelo; 4. Leyes de Kirchhoff y divisor de tensión
# - **EL2**: 1. Seguridad eléctrica: riesgos, protección y bloqueo; 2. El multímetro: medir tensión, corriente, resistencia y continuidad
# - **EL3**: 1. Corriente alterna: frecuencia, valor eficaz y fase; 2. Potencia en corriente alterna y factor de potencia; 3. Instalación residencial: circuitos, conductores y protecciones; 4. Puesta a tierra y protección diferencial
# - **EL4**: 1. Sistemas trifásicos; 2. Transformadores; 3. Motores de inducción y arranque; 4. Circuitos de mando: contactores, relés y arranque directo
# - **EL5**: 1. Cálculo de cargas, sección de conductores y caída de tensión; 2. Corrección del factor de potencia y calidad de energía; 3. Energía solar fotovoltaica: dimensionamiento básico; 4. Diagnóstico de fallas y mantenimiento eléctrico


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


# # Bloque EL1

# ## EL1.1 · Tensión, corriente y resistencia
# 
# ### Explicado fácil
# Piensa en el agua de una manguera: la presión es la tensión, el caudal es la corriente y lo angosta que está la manguera es la resistencia.
# 
# ### Desarrollo
# **Las tres magnitudes básicas.** La **carga** $Q$ (culombios, C) es lo que se mueve; la **corriente** $I$ es cuántas cargas pasan por segundo, $I=\dfrac{Q}{t}$ (amperios, A); la **tensión** o voltaje $V$ es la energía que gana o pierde cada culombio entre dos puntos (voltios, V). La **resistencia** $R$ (ohmios, $\Omega$) es la oposición al paso de la corriente.
# 
# Un cable también tiene resistencia, y depende de su forma: $R=\rho\,\dfrac{L}{S}$. Con $\rho_{\text{cobre}}\approx 0{,}0172\ \Omega\!\cdot\!\text{mm}^2/\text{m}$, 50 m de cable de $2{,}5\ \text{mm}^2$ tienen $R=0{,}0172\cdot50/2{,}5=0{,}344\ \Omega$.
# 
# ```python
# rho = 0.0172
# print(rho * 50 / 2.5)      # 0.344 Ω
# ```
# 
# **Error típico:** confundir tensión con corriente. La tensión *existe* aunque no circule nada (una pila sin conectar tiene voltaje); la corriente solo aparece si hay un camino cerrado.
# 
# **Cuidado.** Ni la tensión ni la corriente se ven. Un conductor que parece apagado puede estar energizado.
# 
# ### Sintaxis clave
# 
# ```
# I = Q/t
# V = W/Q
# R = ρ·L/S
# 1 A = 1 C/s
# 1 V = 1 J/C
# ```
# 


rho = 0.0172      # Ω·mm²/m, cobre
L, S = 50, 2.5    # 50 m de cable de 2,5 mm²
R = rho*L/S
print("Resistencia del cable:", round(R,3), "Ω")
Q, t = 12, 4
print("Corriente si pasan 12 C en 4 s:", Q/t, "A")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Resistencia del cable: 0.344 Ω
# Corriente si pasan 12 C en 4 s: 3.0 A
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿En qué unidad se mide la tensión?
# 2. ¿Qué magnitud se mide en ohmios?
# 3. ¿Un aislante conduce bien?
# 4. Si pasan 30 C en 10 s, ¿cuántos amperios son?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Voltio
# 2. Resistencia
# 3. No
# 4. 3 A
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué mide el amperio?
# - A) La oposición al paso
# - B) La corriente: cargas por segundo
# - C) La potencia
# - D) La energía por carga
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1 A es 1 culombio por segundo.
# 
# </details>

# ## EL1.2 · Ley de Ohm, potencia y energía
# 
# ### Explicado fácil
# Si empujas más fuerte (más voltaje), pasa más corriente; si hay más estorbo (más resistencia), pasa menos. Y lo que consumes se cobra en kWh.
# 
# ### Desarrollo
# **Ley de Ohm.** $V=I\,R$. Despejando: $I=V/R$ y $R=V/I$. Si $V=12\ \text{V}$ y $R=4\ \Omega$, entonces $I=3\ \text{A}$.
# 
# **Potencia y energía.** $P=V\,I=I^2R=\dfrac{V^2}{R}$ (vatios). La energía es $E=P\,t$. En la factura se paga en **kWh**: una plancha de 1200 W encendida 2 horas consume $1{,}2\ \text{kW}\cdot2\ \text{h}=2{,}4\ \text{kWh}$.
# 
# | Dato | Fórmula útil |
# |---|---|
# | Conozco $V$ e $I$ | $P=VI$ |
# | Conozco $I$ y $R$ | $P=I^2R$ |
# | Conozco $V$ y $R$ | $P=V^2/R$ |
# 
# **Ejemplo resuelto.** Una ducha de 4400 W a 240 V: $I=4400/240=18{,}3\ \text{A}$. Es una corriente alta; por eso necesita un circuito propio y un cable de sección suficiente.
# 
# **Error típico:** olvidar que la potencia crece con el *cuadrado* de la corriente: el doble de corriente en un cable da cuatro veces más calor en él.
# 
# ### Sintaxis clave
# 
# ```
# V = I·R
# P = V·I = I²R = V²/R
# E = P·t
# 1 kWh = 3,6 MJ
# ```
# 


V, R = 120, 24
I = V/R
P = V*I
print("Corriente:", I, "A  Potencia:", P, "W")
horas_mes = 5*30
kwh = P/1000*horas_mes
tarifa = 0.10   # USD/kWh (ejemplo)
print("Consumo mensual:", round(kwh,1), "kWh  Costo ≈", round(kwh*tarifa,2), "USD")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Corriente: 5.0 A  Potencia: 600.0 W
# Consumo mensual: 90.0 kWh  Costo ≈ 9.0 USD
# ```
# 
# </details>

# ### Ejercicios
# 1. Si V = 12 V y R = 4 Ω, ¿cuánta corriente?
# 2. ¿Cuánta potencia disipa 2 A en 10 Ω?
# 3. ¿Cuántos kWh consume 2000 W durante 3 h?
# 4. ¿Cómo se llama el calentamiento de un conductor por la corriente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3 A
# 2. 40 W
# 3. 6 kWh
# 4. Efecto Joule
# 
# </details>
# 
# ### Pregunta de práctica
# Una plancha de 1200 W a 120 V consume aproximadamente…
# - A) 0,1 A
# - B) 1 A
# - C) 10 A
# - D) 100 A
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. I = P/V = 1200/120 = 10 A.
# 
# </details>

# ## EL1.3 · Circuitos serie y paralelo
# 
# ### Explicado fácil
# En serie, todo está en una sola fila: si se corta uno, se apaga todo (como las luces viejas de Navidad). En paralelo, cada aparato tiene su propio camino: la casa funciona así.
# 
# ### Desarrollo
# **Serie y paralelo.** En **serie** hay un solo camino: la corriente es la misma y las tensiones se suman, $R_t=R_1+R_2+\dots$. En **paralelo** cada rama tiene su propio camino: la tensión es la misma y las corrientes se suman, $\dfrac1{R_t}=\dfrac1{R_1}+\dfrac1{R_2}+\dots$
# 
# Con $10\ \Omega$ y $20\ \Omega$: en serie $30\ \Omega$; en paralelo $\dfrac{10\cdot20}{10+20}=6{,}67\ \Omega$ (menor que la menor rama).
# 
# ```python
# r = [10, 20, 30]
# print(sum(r), 1 / sum(1 / x for x in r))   # 60  5.4545...
# ```
# 
# **Por qué la casa es en paralelo:** cada aparato recibe la misma tensión (120 V) y si uno se apaga, los demás siguen. Un fusible va **en serie** con lo que protege, porque debe ser atravesado por *toda* esa corriente.
# 
# **Error típico:** sumar resistencias en paralelo como si fueran en serie.
# 
# ### Sintaxis clave
# 
# ```
# Serie: Rt = ΣR, I igual
# Paralelo: 1/Rt = Σ(1/R), V igual
# ```
# 


R1, R2, R3 = 10, 20, 30
print("Serie:", R1+R2+R3, "Ω")
rp = 1/(1/R1+1/R2+1/R3)
print("Paralelo:", round(rp,3), "Ω")
V = 12
print("Corriente total en paralelo:", round(V/rp,2), "A")
print("Corriente en serie:", round(V/(R1+R2+R3),2), "A")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Serie: 60 Ω
# Paralelo: 5.455 Ω
# Corriente total en paralelo: 2.2 A
# Corriente en serie: 0.2 A
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo se conectan los tomacorrientes de una casa?
# 2. ¿Cuánto es 100 Ω + 220 Ω en serie?
# 3. ¿Cuánto es 6 Ω y 3 Ω en paralelo?
# 4. En serie, ¿qué magnitud es igual en todos los elementos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En paralelo
# 2. 320 Ω
# 3. 2 Ω
# 4. La corriente
# 
# </details>
# 
# ### Pregunta de práctica
# Dos resistencias de 10 Ω en paralelo equivalen a…
# - A) 20 Ω
# - B) 10 Ω
# - C) 0 Ω
# - D) 5 Ω
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. 10·10/(10+10) = 5 Ω.
# 
# </details>

# ## EL1.4 · Leyes de Kirchhoff y divisor de tensión
# 
# ### Explicado fácil
# La corriente que entra a un cruce es la que sale; y al dar la vuelta a un circuito, las subidas y las bajadas de voltaje se compensan.
# 
# ### Desarrollo
# **Kirchhoff.** Ley de corrientes: en un nodo, $\sum I_{\text{entran}}=\sum I_{\text{salen}}$. Ley de tensiones: en una malla, $\sum V=0$.
# 
# **Divisor de tensión.** Dos resistencias en serie reparten la tensión en proporción a su valor: $V_2=V\,\dfrac{R_2}{R_1+R_2}$. Con 12 V, $1\ \text{k}\Omega$ y $2\ \text{k}\Omega$: $V_2=12\cdot\dfrac{2}{3}=8\ \text{V}$.
# 
# **Divisor de corriente.** En paralelo la corriente se reparte al revés: la rama de menor resistencia lleva más: $I_1=I\,\dfrac{R_2}{R_1+R_2}$.
# 
# **Ejemplo.** 9 A entran a dos ramas de $6\ \Omega$ y $3\ \Omega$: la de $6\ \Omega$ lleva $9\cdot3/9=3\ \text{A}$ y la de $3\ \Omega$, $6\ \text{A}$; juntas suman los 9 A.
# 
# #### 💬 Conversación de estudio: «¿Por qué se apagó todo?»
# 
# **Marta** (aprendiz): Maestro, en la tienda cambié un foco y se fue la luz de todo el local. ¿Por qué?
# 
# **Don Raúl** (electricista): ¿Qué había en el circuito, Marta? ¿Los focos estaban en serie o en paralelo?
# 
# **Marta:** En paralelo, creo. Cada foco tiene su portalámparas con dos cables.
# 
# **Don Raúl:** Bien. Si fuera en serie, quitar un foco abriría el circuito y se apagarían todos. En paralelo solo debería apagarse el que sacaste. Entonces, ¿qué pasó?
# 
# **Marta:** Quizá… ¿se disparó el breaker?
# 
# **Don Raúl:** Muy probable. Piensa en la ley de corrientes: en el nodo del tablero entra la suma de lo que piden todas las ramas. Un cortocircuito al enroscar el foco pide una corriente enorme y el disyuntor corta.
# 
# **Marta:** Entonces, si un foco consume $60\ \text{W}$ a $120\ \text{V}$, ¿cuánta corriente pide?
# 
# **Don Raúl:** $I=P/V=60/120=0{,}5\ \text{A}$. Con veinte focos serían 10 A, ¿lo ves?
# 
# **Marta:** Sí, las corrientes de las ramas se suman. Y un cortocircuito sería una rama de casi cero ohmios: $I=V/R$ se dispara.
# 
# **Don Raúl:** Exacto. Siempre desconecta antes de cambiar un foco. Y no sustituyas el breaker por uno mayor: es la protección del cable.
# 
# ### Sintaxis clave
# 
# ```
# ΣI(entran) = ΣI(salen)
# ΣV(malla) = 0
# V2 = V·R2/(R1+R2)
# I1 = I·R2/(R1+R2)
# ```
# 


V, R1, R2 = 12, 1000, 2000
V2 = V*R2/(R1+R2)
print("Divisor de tensión V2 =", V2, "V")
I = 9
R1, R2 = 6, 3
I1 = I*R2/(R1+R2)
I2 = I-I1
print("Divisor de corriente: I1 =", I1, "A, I2 =", I2, "A")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Divisor de tensión V2 = 8.0 V
# Divisor de corriente: I1 = 3.0 A, I2 = 6.0 A
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué dice la ley de corrientes de Kirchhoff?
# 2. ¿Cuánto vale la suma de tensiones en una malla cerrada?
# 3. 12 V sobre 1 kΩ y 3 kΩ en serie, ¿cuánto cae en la de 3 kΩ?
# 4. ¿Para qué sirve un divisor de tensión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La suma de corrientes que entran a un nodo es igual a la que sale
# 2. Cero
# 3. 9 V
# 4. Para obtener una tensión menor
# 
# </details>
# 
# ### Pregunta de práctica
# Si a un nodo llegan 5 A y 3 A y sale otra rama, esa rama lleva…
# - A) 0 A
# - B) 2 A
# - C) 8 A
# - D) 15 A
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Lo que entra es lo que sale: 5 + 3 = 8 A.
# 
# </details>

# # Bloque EL2

# ## EL2.1 · Seguridad eléctrica: riesgos, protección y bloqueo
# 
# ### Explicado fácil
# La electricidad no se ve ni huele. Trabajar seguro es una rutina: cortar, bloquear, comprobar que no hay tensión y recién entonces tocar.
# 
# ### Desarrollo
# **Por qué es peligrosa.** El daño depende de la **corriente** que atraviesa el cuerpo, del **camino** y del **tiempo**. Orden de magnitud: unos 1 mA se siente; cerca de 10 mA ya no puedes soltar el conductor; decenas de mA pueden causar fibrilación del corazón. La piel mojada conduce mucho mejor.
# 
# **Cinco pasos antes de tocar:**
# 1. Desconectar todas las fuentes.
# 2. **Bloquear y etiquetar** (LOTO): tu candado, tu tarjeta.
# 3. **Verificar ausencia de tensión**: probar el detector en una fuente conocida, medir, volver a probar el detector.
# 4. Descargar condensadores y poner a tierra si corresponde.
# 5. Delimitar la zona.
# 
# **EPP:** casco, gafas, guantes dieléctricos con su fecha de prueba, calzado aislante y ropa no inflamable (el **arco eléctrico** quema y proyecta metal fundido). Nunca trabajes solo, mojado ni con joyas metálicas.
# 
# **Si alguien recibe una descarga:** corta la energía *antes* de tocarlo (o sepárlo con un material aislante seco) y llama a emergencias (911 en Ecuador).
# 
# **Error típico:** «ya lo apagué en el interruptor de la pared»: sin verificar con instrumento, no es seguro.
# 
# ### Fórmulas y reglas
# 
# ```
# Cortar
# Bloquear y etiquetar (LOTO)
# Verificar ausencia de tensión
# Poner a tierra
# Trabajar con EPP
# ```
# 

# ### Otro ejemplo
# 
# ```
# Procedimiento mínimo de trabajo sin tensión (5 pasos):
# 1) Desconectar la alimentación en todas las fuentes.
# 2) Bloquear el dispositivo de corte y colgar tarjeta con tu nombre.
# 3) Verificar que no hay tensión: probar el detector en una fuente conocida, medir, volver a probar el detector.
# 4) Descargar condensadores y poner a tierra si corresponde.
# 5) Delimitar la zona y trabajar.
# Al terminar: retirar herramientas, tapas y personas, quitar tu candado, reenergizar.
# ```

# ### Ejercicios
# 1. ¿Qué significa LOTO?
# 2. ¿Por qué es más peligroso el paso de corriente de mano a mano?
# 3. ¿Hay que verificar la ausencia de tensión antes de tocar?
# 4. ¿Se puede puentear un fusible para que no salte?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Bloqueo y etiquetado
# 2. Porque pasa cerca del corazón
# 3. Sí
# 4. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es el primer paso antes de intervenir un circuito?
# - A) Tocarlo con el dorso de la mano
# - B) Usar guantes de tela
# - C) Probar con un destornillador
# - D) Desenergizarlo y bloquearlo
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Sin energía y bloqueado, nadie lo puede conectar por error.
# 
# </details>

# ## EL2.2 · El multímetro: medir tensión, corriente, resistencia y continuidad
# 
# ### Explicado fácil
# El multímetro es el termómetro del electricista: te dice qué le pasa al circuito sin adivinar.
# 
# ### Desarrollo
# **El multímetro.** Mide tensión, corriente, resistencia y continuidad. Elige CC (⎓) o CA (~) y un rango superior al valor esperado.
# 
# | Magnitud | Cómo se conecta |
# |---|---|
# | Tensión | En **paralelo** con el elemento |
# | Corriente | En **serie** (abriendo el circuito) |
# | Resistencia | Sin energía, componente aislado |
# | Continuidad | Sin energía; pitido si hay camino |
# 
# La **pinza amperimétrica** mide la corriente abrazando *un solo* conductor, sin abrir el circuito. En tableros usa instrumentos de categoría **CAT III** o superior, y revisa que las puntas no estén dañadas.
# 
# **Error grave:** poner el multímetro en modo corriente y conectar las puntas en paralelo con una fuente. Es un cortocircuito (puede volar el fusible interno y herirte).
# 
# **Diagnóstico rápido en un tomacorriente de 120 V:** fase–neutro $\approx120\ \text{V}$; neutro–tierra $\approx0\ \text{V}$. Si neutro–tierra marca varias decenas de voltios, hay una falla en el neutro o en la tierra.
# 
# #### 💬 Conversación de estudio: «Medir antes de tocar»
# 
# **Iván** (estudiante): Mi hermano dice que para saber si hay luz basta tocar el cable con un dedo.
# 
# **Prof. Elena:** Eso es jugar a la ruleta. ¿Qué haríamos nosotros?
# 
# **Iván:** Cortar el breaker, ponerle mi candado y medir con el multímetro.
# 
# **Prof. Elena:** Medir *qué*, Iván. ¿Y cómo?
# 
# **Iván:** Tensión, en paralelo, entre fase y neutro, en CA.
# 
# **Prof. Elena:** Y antes de confiar en un «cero»…
# 
# **Iván:** Pruebo el multímetro en una fuente que sí tenga tensión, para saber que funciona. Luego mido, y vuelvo a probarlo.
# 
# **Prof. Elena:** Perfecto. Y si quiero saber cuánta corriente toma un motor sin abrir el circuito, ¿qué uso?
# 
# **Iván:** La pinza amperimétrica, abrazando un solo conductor.
# 
# **Prof. Elena:** Si abrazas fase y neutro juntos, la pinza lee casi cero, porque los campos se cancelan. Recuérdalo en tu práctica.
# 
# ### Fórmulas y reglas
# 
# ```
# Tensión: en paralelo
# Corriente: en serie
# Resistencia: sin energía
# Continuidad: sin energía
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lectura típica de un tomacorriente residencial de 120 V:
#   fase–neutro:  ≈ 120 V CA
#   neutro–tierra: ≈ 0 V (unos pocos voltios como máximo)
#   fase–tierra:  ≈ 120 V CA
# Si neutro–tierra marca decenas de voltios, hay una falla en el neutro o en la puesta a tierra.
# ```

# ### Ejercicios
# 1. ¿Cómo se mide la tensión?
# 2. ¿Se mide resistencia con el circuito energizado?
# 3. ¿Qué herramienta mide corriente sin abrir el circuito?
# 4. ¿Para qué sirve el modo continuidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En paralelo
# 2. No
# 3. Pinza amperimétrica
# 4. Para comprobar si hay un camino conductor
# 
# </details>
# 
# ### Pregunta de práctica
# Para medir la corriente de un circuito con un multímetro común, se conecta…
# - A) En serie con la carga
# - B) En paralelo con la fuente
# - C) Sin cables
# - D) Solo con la resistencia midiendo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El amperímetro debe ser atravesado por la corriente: en serie.
# 
# </details>

# # Bloque EL3

# ## EL3.1 · Corriente alterna: frecuencia, valor eficaz y fase
# 
# ### Explicado fácil
# La corriente alterna va y viene como un péndulo, 60 veces por segundo en Ecuador. El valor 'efectivo' dice cuánto trabajo hace, igual que una continua.
# 
# ### Desarrollo
# **Señal senoidal.** $v(t)=V_{\max}\,\text{sen}(2\pi f\,t+\varphi)$. La **frecuencia** $f$ es el número de ciclos por segundo (Hz) y el **periodo** $T=1/f$. En Ecuador la red es de **60 Hz**: un ciclo dura $16{,}7\ \text{ms}$.
# 
# **Valor eficaz (RMS).** Es el valor de una tensión continua que produciría el mismo calor en una resistencia. Para una senoide: $V_{rms}=\dfrac{V_{\max}}{\sqrt2}\approx0{,}707\,V_{\max}$. Los 120 V de un tomacorriente son RMS; el pico es $120\sqrt2\approx170\ \text{V}$. Los 220 V RMS llegan a $311\ \text{V}$ de pico.
# 
# **Fase.** Una **bobina** (motor, transformador) retrasa la corriente respecto a la tensión; un **condensador** la adelanta. Ese desfase $\varphi$ es el origen del factor de potencia.
# 
# **Error típico:** creer que el multímetro mide el pico; en general mide el valor RMS de una senoide.
# 
# ### Sintaxis clave
# 
# ```
# v = Vmáx·sen(2πft+φ)
# T = 1/f
# Vrms = Vmáx/√2
# Vmáx = √2·Vrms
# ```
# 


import math
Vrms, f = 120, 60
Vmax = math.sqrt(2)*Vrms
print("Pico de 120 V RMS:", round(Vmax,1), "V")
print("Periodo a 60 Hz:", round(1000/f,2), "ms")
for ms in (0, 2.08, 4.17, 8.33):
    v = Vmax*math.sin(2*math.pi*f*ms/1000)
    print(f"t = {ms:5.2f} ms → v = {v:7.1f} V")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Pico de 120 V RMS: 169.7 V
# Periodo a 60 Hz: 16.67 ms
# t =  0.00 ms → v =     0.0 V
# t =  2.08 ms → v =   119.8 V
# t =  4.17 ms → v =   169.7 V
# t =  8.33 ms → v =     0.2 V
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuál es la frecuencia de la red en Ecuador?
# 2. ¿Cuánto dura un ciclo de 60 Hz?
# 3. ¿Qué es el valor RMS?
# 4. ¿Cuánto es el pico de una tensión de 220 V RMS?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 60 Hz
# 2. 16,7 ms
# 3. El valor continuo equivalente en calentamiento
# 4. 311 V
# 
# </details>
# 
# ### Pregunta de práctica
# Una red de 120 V RMS alcanza un pico de aproximadamente…
# - A) 120 V
# - B) 85 V
# - C) 240 V
# - D) 170 V
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. 120·√2 ≈ 170 V.
# 
# </details>

# ## EL3.2 · Potencia en corriente alterna y factor de potencia
# 
# ### Explicado fácil
# No toda la corriente que pide una máquina hace trabajo útil: parte solo va y viene para magnetizar. El factor de potencia mide qué tan bien se aprovecha.
# 
# ### Desarrollo
# **Tres potencias.** Con $\varphi$ el ángulo entre tensión y corriente:
# 
# $$\begin{gathered}P=VI\cos\varphi\ (\text{W}),\qquad Q=VI\,\text{sen}\varphi\ (\text{var}) \\ S=VI\ (\text{VA}),\qquad S^2=P^2+Q^2.\end{gathered}$$
# 
# El **factor de potencia** es $fp=\cos\varphi=P/S$. Un motor de 10 A a 120 V con $fp=0{,}8$: $S=1200\ \text{VA}$, $P=960\ \text{W}$, $Q=720\ \text{var}$.
# 
# **¿Por qué importa?** Con $fp$ bajo la red entrega más corriente para la misma potencia útil: cables más gruesos, más pérdidas y, en industrias, recargos en la factura.
# 
# | $fp$ | Corriente para 960 W a 120 V |
# |---|---|
# | 1,0 | 8 A |
# | 0,8 | 10 A |
# | 0,5 | 16 A |
# 
# **Error típico:** dimensionar un cable por los vatios sin considerar $fp$; hay que usar la corriente real $I=P/(V\cos\varphi)$.
# 
# ### Sintaxis clave
# 
# ```
# S = V·I
# P = S·cosφ
# Q = S·senφ
# S² = P² + Q²
# fp = P/S
# ```
# 


import math
V, I, fp = 120, 10, 0.8
S = V*I
P = S*fp
Q = math.sqrt(S**2-P**2)
print("S =", S, "VA  P =", P, "W  Q =", round(Q,1), "var")
print("Ángulo φ =", round(math.degrees(math.acos(fp)),1), "°")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# S = 1200 VA  P = 960.0 W  Q = 720.0 var
# Ángulo φ = 36.9 °
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide el factor de potencia?
# 2. ¿En qué unidad se mide la potencia aparente?
# 3. Si S = 1000 VA y fp = 0,9, ¿cuánto es P?
# 4. ¿Qué tipo de carga tiene fp menor a 1 y corriente retrasada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La relación entre potencia activa y aparente
# 2. VA
# 3. 900 W
# 4. Inductiva
# 
# </details>
# 
# ### Pregunta de práctica
# Un motor consume 10 A a 120 V con fp = 0,8. Su potencia activa es…
# - A) 1500 W
# - B) 960 W
# - C) 750 W
# - D) 1200 W
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. P = 120·10·0,8 = 960 W.
# 
# </details>

# ## EL3.3 · Instalación residencial: circuitos, conductores y protecciones
# 
# ### Explicado fácil
# Una casa se divide en circuitos, cada uno con su cable del grosor justo y su disyuntor: el disyuntor protege al cable, no al aparato.
# 
# ### Desarrollo
# **La casa por dentro.** Acometida → medidor → tablero con interruptor general → disyuntores → circuitos ramales (iluminación, tomacorrientes, cargas especiales como ducha, cocina, aire acondicionado).
# 
# **Elección del conductor.** Debe cumplir dos cosas: que su **ampacidad** (corriente máxima permanente) supere la corriente de diseño, y que la **caída de tensión** sea aceptable. Referencia de cobre de 75 °C (NEC, tabla 310.16): 14 AWG ≈ 20 A, 12 AWG ≈ 25 A, 10 AWG ≈ 35 A, 8 AWG ≈ 50 A, 6 AWG ≈ 65 A. En vivienda se limitan 14 AWG a 15 A, 12 AWG a 20 A y 10 AWG a 30 A.
# 
# La regla de oro: $I_{\text{diseño}}\le I_{\text{disyuntor}}\le I_{\text{cable}}$. El disyuntor protege **al cable**, no al aparato.
# 
# **Ejemplo.** Un circuito de tomacorrientes con 1800 W a 120 V pide $15\ \text{A}$; con 12 AWG y breaker de 20 A hay margen.
# 
# **Aviso.** La norma local (en Ecuador, la NEC y las normas de la empresa distribuidora) manda sobre estas referencias. Este material es para aprender; una instalación nueva la proyecta y firma un profesional autorizado.
# 
# ### Sintaxis clave
# 
# ```
# I = P/V
# I(diseño) ≤ I(disyuntor) ≤ ampacidad del cable
# 12 AWG → 20 A
# 14 AWG → 15 A
# ```
# 


cargas = {"iluminación": 600, "tomas sala": 1500, "ducha": 4400}   # W
V = 120
for n, P in cargas.items():
    I = P/V
    print(f"{n:12s}: {I:5.1f} A")
print("Ducha de 4400 W a 240 V:", round(4400/240,1), "A → circuito propio, con conductor y disyuntor dimensionados con margen según la norma")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# iluminación :   5.0 A
# tomas sala  :  12.5 A
# ducha       :  36.7 A
# Ducha de 4400 W a 240 V: 18.3 A → circuito propio, con conductor y disyuntor dimensionados con margen según la norma
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuántos amperios consume una carga de 1800 W a 120 V?
# 2. ¿Qué cable se usa comúnmente con un breaker de 20 A?
# 3. ¿Qué color se usa para la tierra?
# 4. ¿Dónde se conectan los tomacorrientes: en serie o paralelo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 15 A
# 2. 12 AWG
# 3. Verde o desnudo
# 4. En paralelo
# 
# </details>
# 
# ### Pregunta de práctica
# El disyuntor de un circuito protege principalmente…
# - A) El aparato conectado
# - B) Solo contra rayos
# - C) Al medidor
# - D) El conductor contra sobrecarga y cortocircuito
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Su función es evitar que el cable se sobrecaliente.
# 
# </details>

# ## EL3.4 · Puesta a tierra y protección diferencial
# 
# ### Explicado fácil
# La tierra da a la corriente de falla un camino fácil para que el disyuntor dispare y la carcasa de un aparato nunca quede viva.
# 
# ### Desarrollo
# **Puesta a tierra.** Une las carcasas metálicas a un electrodo enterrado para dos fines: limitar la tensión de contacto y dar a la corriente de falla un camino fácil, de modo que el disyuntor dispare. Se mide con **telurómetro**.
# 
# **Diferencial (GFCI/RCD).** Compara la corriente de ida (fase) con la de vuelta (neutro). Si la diferencia pasa de unos **30 mA**, desconecta en milisegundos: así protege a las personas de una fuga a través del cuerpo.
# 
# | Protección | Protege contra |
# |---|---|
# | Disyuntor | Sobrecarga y cortocircuito (al cable) |
# | Diferencial | Fugas a tierra (personas) |
# | Puesta a tierra | Tensiones peligrosas en carcasas |
# 
# Se complementan: el diferencial **no sustituye** a la tierra. Se instala en baños, cocinas y exteriores.
# 
# **Prueba.** Los diferenciales tienen botón *Test*; púlsalo periódicamente. Si no dispara, hay que reemplazarlo.
# 
# #### 💬 Conversación de estudio: «El breaker de la ducha»
# 
# **Cliente (Sr. Paredes):** Mi ducha eléctrica hace saltar el breaker de la casa cada vez que la prendo.
# 
# **Técnica Lucía:** ¿De cuántos vatios es y a qué tensión?
# 
# **Sr. Paredes:** Dice 4400 W y está conectada con el tomacorriente de la cocina.
# 
# **Técnica Lucía:** A 240 V serían $I=4400/240\approx18\ \text{A}$; a 120 V serían 37 A. En ambos casos es mucha corriente para un circuito de tomas. ¿Qué cable hay?
# 
# **Sr. Paredes:** Uno delgado. No sé cuál.
# 
# **Técnica Lucía:** Entonces el breaker está haciendo bien su trabajo: protege al cable. Lo correcto es un circuito propio desde el tablero, con conductor y disyuntor dimensionados con margen según la norma, tierra conectada y un diferencial de 30 mA.
# 
# **Sr. Paredes:** ¿Y si pongo un breaker más grande para que no salte?
# 
# **Técnica Lucía:** Eso es lo peor: el cable se calentaría sin que nada lo corte y puede iniciar un incendio. Se cambia la instalación, no la protección.
# 
# ### Sintaxis clave
# 
# ```
# Diferencial: |I fase − I neutro| ≥ 30 mA → disparo
# tierra + diferencial + disyuntor
# ```
# 


I_fase = 5.00
for I_neutro in (4.99, 4.95):
    fuga = abs(I_fase - I_neutro)*1000
    print(f"fuga = {fuga:.0f} mA → dispara un diferencial de 30 mA: {fuga >= 30}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# fuga = 10 mA → dispara un diferencial de 30 mA: False
# fuga = 50 mA → dispara un diferencial de 30 mA: True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide un telurómetro?
# 2. ¿Cuál es la sensibilidad típica de un diferencial para personas?
# 3. ¿El diferencial reemplaza a la tierra?
# 4. ¿Para qué sirve la puesta a tierra?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La resistencia de la puesta a tierra
# 2. 30 mA
# 3. No
# 4. Para dar camino a la corriente de falla y limitar tensiones peligrosas
# 
# </details>
# 
# ### Pregunta de práctica
# Un interruptor diferencial de 30 mA protege a las personas porque…
# - A) Aumenta la corriente
# - B) Corta si detecta una fuga a tierra
# - C) Reemplaza al cable
# - D) Reduce la tensión
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Detecta la diferencia entre la corriente de ida y de vuelta.
# 
# </details>

# # Bloque EL4

# ## EL4.1 · Sistemas trifásicos
# 
# ### Explicado fácil
# Tres tensiones iguales desfasadas un tercio de ciclo: con ellas se mueve un motor grande con suavidad y se transporta más potencia con menos cobre.
# 
# ### Desarrollo
# **Tres fases.** Tres tensiones iguales desfasadas $120^\circ$. En **estrella (Y)** la tensión de línea es $V_L=\sqrt3\,V_f$ (por ejemplo, 208 V entre fases y 120 V fase–neutro); en **triángulo ($\Delta$)** $V_L=V_f$.
# 
# $$P=\sqrt3\,V_L\,I_L\cos\varphi,\qquad S=\sqrt3\,V_L\,I_L.$$
# 
# Con $V_L=220\ \text{V}$, $I_L=12\ \text{A}$ y $fp=0{,}85$: $S\approx4573\ \text{VA}$ y $P\approx3887\ \text{W}$.
# 
# **Ventajas:** la potencia instantánea es constante (motores suaves) y para la misma potencia se necesita menos cobre que en monofásico.
# 
# **Error típico:** olvidar el $\sqrt3$ al pasar de fase a línea. Otro: medir entre fase y neutro y creer que es la tensión de línea.
# 
# ### Sintaxis clave
# 
# ```
# VL = √3·Vf (Y)
# P = √3·VL·IL·cosφ
# S = √3·VL·IL
# ```
# 


import math
VL, IL, fp = 220, 12, 0.85
S = math.sqrt(3)*VL*IL
P = S*fp
print("S =", round(S), "VA   P =", round(P), "W")
print("Tensión de fase en estrella de 208 V de línea:", round(208/math.sqrt(3),1), "V")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# S = 4573 VA   P = 3887 W
# Tensión de fase en estrella de 208 V de línea: 120.1 V
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuántos grados de desfase hay entre fases?
# 2. En triángulo, ¿cómo es la tensión de línea respecto a la de fase?
# 3. ¿Cuánto es √3 aproximadamente?
# 4. ¿Qué potencia tiene un sistema equilibrado con VL = 208 V, IL = 10 A y fp = 1?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 120°
# 2. Igual
# 3. 1,73
# 4. 3,6 kW
# 
# </details>
# 
# ### Pregunta de práctica
# En estrella, la tensión de línea es…
# - A) Igual a la de fase
# - B) La mitad de la de fase
# - C) 3 veces la de fase
# - D) √3 veces la de fase
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. VL = √3·Vf.
# 
# </details>

# ## EL4.2 · Transformadores
# 
# ### Explicado fácil
# Un transformador cambia el voltaje sin cambiar casi la potencia: sube la tensión y baja la corriente para transportar, o baja la tensión para usar.
# 
# ### Desarrollo
# **Transformador.** Dos bobinas sobre un núcleo de hierro. Idealmente $\dfrac{V_p}{V_s}=\dfrac{N_p}{N_s}=\dfrac{I_s}{I_p}$ y $V_pI_p\approx V_sI_s$: si baja la tensión, sube la corriente. Solo funciona con **corriente alterna**; con continua se quema.
# 
# **Pérdidas:** en el cobre ($I^2R$) y en el hierro (histéresis y corrientes parásitas). Se especifica en **kVA**.
# 
# **Ejemplo.** Un transformador trifásico de 75 kVA con secundario de 220 V entrega $I=\dfrac{75000}{\sqrt3\cdot220}\approx197\ \text{A}$.
# 
# **Práctica.** Un transformador de distribución baja de media tensión (por ejemplo 13,8 kV) a 220/127 V. Los secundarios no se tocan: aunque bajen la tensión, pueden entregar corrientes enormes.
# 
# ### Sintaxis clave
# 
# ```
# Vp/Vs = Np/Ns = Is/Ip
# Vp·Ip ≈ Vs·Is
# S(kVA) = √3·VL·IL/1000
# ```
# 


Vp, Vs = 13800, 220
print("Relación de transformación:", round(Vp/Vs,1))
S = 75*1000       # transformador trifásico de 75 kVA
Is = S/(3**0.5*Vs)
print("Corriente nominal del secundario:", round(Is,1), "A")
Np, Ns = 1000, 100
print("Si Vp = 120 V → Vs =", 120*Ns/Np, "V")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Relación de transformación: 62.7
# Corriente nominal del secundario: 196.8 A
# Si Vp = 120 V → Vs = 12.0 V
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Puede funcionar un transformador con corriente continua?
# 2. Si Np = 500 y Ns = 100, ¿cuál es la relación Vp/Vs?
# 3. ¿En qué se miden la potencia de los transformadores?
# 4. ¿Qué pérdidas aparecen en el núcleo de hierro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. 5
# 3. kVA
# 4. Histéresis y corrientes parásitas
# 
# </details>
# 
# ### Pregunta de práctica
# Si un transformador reduce la tensión a la mitad, la corriente del secundario es, aproximadamente…
# - A) El doble
# - B) La mitad
# - C) La misma
# - D) Cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La potencia se conserva: V baja, I sube.
# 
# </details>

# ## EL4.3 · Motores de inducción y arranque
# 
# ### Explicado fácil
# El campo magnético giratorio arrastra al rotor como un imán arrastra un clip; el rotor siempre gira un poco más lento que el campo.
# 
# ### Desarrollo
# **Motor de inducción.** El estator trifásico crea un campo giratorio a $n_s=\dfrac{120\,f}{p}$ rpm. El rotor gira un poco más lento; el **deslizamiento** es $s=\dfrac{n_s-n}{n_s}$. A 60 Hz: 2 polos → 3600 rpm, 4 polos → 1800 rpm, 6 polos → 1200 rpm.
# 
# **Arranque.** Toma de 5 a 8 veces la corriente nominal. Métodos: directo, **estrella-triángulo** (un tercio de la corriente), arrancador suave y **variador de frecuencia**.
# 
# **Ejemplo.** Un motor de 4 polos a 60 Hz con $n=1750\ \text{rpm}$: $n_s=1800$, $s=2{,}8\ \%$. Con 25 A nominales, el arranque directo pide cerca de 150 A y en Y-$\Delta$ unos 50 A.
# 
# **Placa del motor:** potencia, tensión, corriente, $fp$, rpm y factor de servicio. Se protege con **relé térmico** o guardamotor.
# 
# ### Sintaxis clave
# 
# ```
# ns = 120f/p
# s = (ns − n)/ns
# P = √3·V·I·fp·η
# arranque Y-Δ: I = ⅓·I(directo)
# ```
# 


f, p = 60, 4
ns = 120*f/p
n = 1750
s = (ns-n)/ns
print("Velocidad síncrona:", ns, "rpm   deslizamiento:", round(s*100,2), "%")
V, I, fp, eta = 220, 25, 0.85, 0.9
import math
Peje = math.sqrt(3)*V*I*fp*eta
print("Potencia en el eje ≈", round(Peje/745.7,1), "HP")
print("Corriente de arranque directo (6×):", 6*I, "A  → en Y-Δ:", 6*I/3, "A")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Velocidad síncrona: 1800.0 rpm   deslizamiento: 2.78 %
# Potencia en el eje ≈ 9.8 HP
# Corriente de arranque directo (6×): 150 A  → en Y-Δ: 50.0 A
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el deslizamiento?
# 2. ¿Cuántas rpm tiene un motor de 2 polos a 60 Hz?
# 3. ¿Qué método reduce la corriente de arranque a un tercio?
# 4. ¿Qué equipo permite variar la velocidad de un motor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La diferencia relativa entre velocidad del campo y del rotor
# 2. 3600
# 3. Estrella-triángulo
# 4. Variador de frecuencia
# 
# </details>
# 
# ### Pregunta de práctica
# La velocidad síncrona de un motor de 4 polos a 60 Hz es…
# - A) 900 rpm
# - B) 3600 rpm
# - C) 1800 rpm
# - D) 1200 rpm
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 120·60/4 = 1800 rpm.
# 
# </details>

# ## EL4.4 · Circuitos de mando: contactores, relés y arranque directo
# 
# ### Explicado fácil
# Un contactor es un interruptor grande que se maneja con una señal pequeña: así un botón de 24 V comanda un motor de 20 HP.
# 
# ### Desarrollo
# **Potencia y mando.** El circuito de **potencia** lleva la energía al motor: breaker → contactor → relé térmico → motor. El circuito de **mando** (baja corriente) decide cuándo cierra el contactor.
# 
# Arranque con **sello**: el pulsador de **parada** es normalmente cerrado (NC) y va en serie; el de **marcha** es normalmente abierto (NO) y tiene en paralelo un contacto auxiliar NO del propio contactor. Al pulsar marcha, la bobina se energiza, el contactor cierra y su auxiliar mantiene la bobina aunque sueltes el botón. Si el térmico abre su contacto NC, todo se desenergiza.
# 
# El **enclavamiento** (interlock) evita cerrar dos contactores a la vez, por ejemplo en la inversión de giro: de lo contrario se produciría un cortocircuito entre fases.
# 
# #### 💬 Conversación de estudio: «El motor que zumba»
# 
# **Operario Tomás:** El motor de la bomba zumba pero no gira.
# 
# **Ing. Camila:** Apágalo ya. Un motor trifásico que zumba y no gira suele estar trabajando con una sola fase. ¿Qué viste en el tablero?
# 
# **Tomás:** El térmico saltó una vez y lo rearmé.
# 
# **Ing. Camila:** Cuidado, rearmar sin revisar es arriesgado. Con una fase abierta, los otros dos conductores toman más corriente y calientan el bobinado. Antes de medir, ¿qué hacemos?
# 
# **Tomás:** Bloqueo y etiqueto, y verifico que no haya tensión.
# 
# **Ing. Camila:** Bien. Luego medimos la tensión entre las tres fases con el motor desconectado, y revisamos fusibles y contactos del contactor.
# 
# **Tomás:** Encontré un fusible abierto en $L2$.
# 
# **Ing. Camila:** Esa era la causa. Cambia el fusible por otro **del mismo valor** y revisa el aislamiento del motor con el megóhmetro antes de volver a energizar. Si lo hubiera puenteado, la próxima vez quemaríamos el motor.
# 
# ### Fórmulas y reglas
# 
# ```
# Marcha (NO) ∥ sello (NO del contactor) en serie con Parada (NC) y térmico (NC) → bobina
# ```
# 

# ### Otro ejemplo
# 
# ```
# Esquema de mando (arranque con sello):
# 
#   L1 ──[Parada NC]──[Térmico NC]──┬──[Marcha NO]──┬──( Bobina K1 )── N
#                                   └──[K1 NO]──────┘
# 
# Potencia: L1,L2,L3 → Q1 (breaker) → K1 (contactor) → F1 (térmico) → M (motor)
# ```

# ### Ejercicios
# 1. ¿Qué tipo de contacto tiene el botón de parada?
# 2. ¿Qué protege al motor de sobrecarga?
# 3. ¿Cómo se llama el diagrama que dibuja el mando en filas?
# 4. ¿Para qué sirve el enclavamiento entre dos contactores?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Normalmente cerrado
# 2. Relé térmico
# 3. Diagrama de escalera
# 4. Para evitar que se cierren a la vez
# 
# </details>
# 
# ### Pregunta de práctica
# El contacto que mantiene energizada la bobina después de soltar 'Marcha' se llama…
# - A) Contacto de sello o enclavamiento
# - B) Contacto de parada
# - C) Fusible
# - D) Neutro
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es un contacto auxiliar NO del contactor en paralelo con Marcha.
# 
# </details>

# # Bloque EL5

# ## EL5.1 · Cálculo de cargas, sección de conductores y caída de tensión
# 
# ### Explicado fácil
# Para elegir un cable no basta con que aguante la corriente: también debe llegar casi la misma tensión al final.
# 
# ### Desarrollo
# **Método de cálculo.** (1) Sumar cargas con factores de demanda; (2) corriente de diseño; (3) conductor por ampacidad **y** por caída de tensión; (4) protección.
# 
# **Caída de tensión monofásica:** $\Delta V=\dfrac{2\,\rho\,L\,I}{S}$ (con $L$ la longitud de ida en metros). Trifásica: $\Delta V=\dfrac{\sqrt3\,\rho\,L\,I\cos\varphi}{S}$. Referencia habitual: hasta 3 % en un ramal y 5 % en total.
# 
# **Ejemplo.** 40 m, 16 A, 120 V, cobre $\rho=0{,}0175$:
# 
# | $S$ (mm²) | $\Delta V$ (V) | % |
# |---|---|---|
# | 2,5 | 8,96 | 7,5 |
# | 4 | 5,60 | 4,7 |
# | 6 | 3,73 | 3,1 |
# 
# Hay que subir a unos $10\ \text{mm}^2$ para bajar de 3 %. El cable de 4 mm² aguantaría la corriente, pero la caída lo descarta.
# 
# ### Sintaxis clave
# 
# ```
# ΔV = 2ρLI/S (1φ)
# ΔV = √3ρLIcosφ/S (3φ)
# %ΔV = ΔV/V·100
# ```
# 


rho = 0.0175
L, I, V = 40, 16, 120
for S in (2.5, 4, 6):
    dV = 2*rho*L*I/S
    print(f"S = {S} mm²: caída = {dV:.2f} V ({dV/V*100:.1f} %)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# S = 2.5 mm²: caída = 8.96 V (7.5 %)
# S = 4 mm²: caída = 5.60 V (4.7 %)
# S = 6 mm²: caída = 3.73 V (3.1 %)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuál es la fórmula de la caída de tensión monofásica?
# 2. ¿Qué porcentaje de caída es la referencia en un ramal?
# 3. ¿Qué material tiene ρ ≈ 0,0175 Ω·mm²/m?
# 4. Si un cable largo tiene demasiada caída, ¿qué haces?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2ρLI/S
# 2. 3 %
# 3. Cobre
# 4. Aumentar la sección
# 
# </details>
# 
# ### Pregunta de práctica
# Para reducir la caída de tensión en un cable largo conviene…
# - A) Disminuir la sección
# - B) Quitar la tierra
# - C) Usar un fusible mayor
# - D) Aumentar la sección del conductor
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Más sección, menos resistencia, menos caída.
# 
# </details>

# ## EL5.2 · Corrección del factor de potencia y calidad de energía
# 
# ### Explicado fácil
# Un banco de condensadores 'devuelve' la energía reactiva que pide el motor, y la red se descarga.
# 
# ### Desarrollo
# **Corrección.** Para pasar de $fp_1$ a $fp_2$ con carga $P$: $Q_c=P\,(\tan\varphi_1-\tan\varphi_2)$. En monofásico, $C=\dfrac{Q_c}{2\pi f\,V^2}$.
# 
# **Ejemplo.** 50 kW, de 0,80 a 0,95: $Q_c\approx21{,}1\ \text{kvar}$. A 440 V trifásicos, la corriente pasa de 82 A a 69 A.
# 
# **Riesgos.** Una sobrecompensación puede provocar sobretensiones; las **armónicas** de variadores, fuentes conmutadas y LEDs sobrecalientan los condensadores y pueden causar resonancias. Se usan reactores de protección y filtros.
# 
# **Calidad de energía:** también se vigilan huecos y sobretensiones, el desequilibrio entre fases y la distorsión armónica total (THD).
# 
# ### Sintaxis clave
# 
# ```
# Qc = P(tanφ1 − tanφ2)
# C = Qc/(2π·f·V²)
# ```
# 


import math
P, fp1, fp2 = 50e3, 0.80, 0.95
Qc = P*(math.tan(math.acos(fp1))-math.tan(math.acos(fp2)))
print("Qc necesario:", round(Qc/1000,1), "kvar")
I1 = P/(math.sqrt(3)*440*fp1)
I2 = P/(math.sqrt(3)*440*fp2)
print("Corriente antes:", round(I1,1), "A  después:", round(I2,1), "A")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Qc necesario: 21.1 kvar
# Corriente antes: 82.0 A  después: 69.1 A
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Con qué se corrige un factor de potencia inductivo?
# 2. ¿Qué fórmula da la potencia reactiva necesaria?
# 3. ¿Qué equipos generan armónicos?
# 4. ¿Qué penalización puede cobrar la empresa eléctrica por bajo fp?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con condensadores
# 2. Qc = P(tanφ1 − tanφ2)
# 3. Variadores y fuentes conmutadas
# 4. Un recargo en la factura
# 
# </details>
# 
# ### Pregunta de práctica
# Corregir el factor de potencia con condensadores permite…
# - A) Reducir la corriente que toma la instalación
# - B) Aumentar la potencia activa del motor
# - C) Cambiar la frecuencia
# - D) Eliminar la tierra
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Disminuye la corriente reactiva.
# 
# </details>

# ## EL5.3 · Energía solar fotovoltaica: dimensionamiento básico
# 
# ### Explicado fácil
# Un panel convierte la luz en electricidad; cuántos necesitas depende de lo que consumes y de las horas de buen sol de tu zona.
# 
# ### Desarrollo
# **Estimación.** Energía diaria de un panel: $E=\dfrac{W_p}{1000}\cdot HSP\cdot PR$. Con panel de 550 Wp, $HSP=4{,}5$ y $PR=0{,}78$: $1{,}93\ \text{kWh/día}$. Para 8 kWh/día se necesitan unos 4,1 paneles, es decir, 5.
# 
# **Tipos:** conectado a red (inversor), aislado (baterías, controlador de carga, inversor) e híbrido. En **serie** los paneles suman tensión; en **paralelo**, corriente.
# 
# **Seguridad:** el lado de CC está energizado mientras haya luz y no se apaga con el interruptor de la casa. Hacen falta seccionadores, protección contra sobrecorriente y sobretensión, y tierra. La conexión a la red y el diseño final los realiza personal calificado y autorizado.
# 
# ### Sintaxis clave
# 
# ```
# E(kWh/día) ≈ Wp/1000 × HSP × PR
# N paneles = E_consumo/(E por panel)
# ```
# 


consumo = 8.0     # kWh/día
HSP, PR = 4.5, 0.78
Wp_panel = 550
E_panel = Wp_panel/1000*HSP*PR
n = consumo/E_panel
print("Energía por panel:", round(E_panel,2), "kWh/día")
print("Paneles necesarios:", round(n,1), "→", int(n)+1)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Energía por panel: 1.93 kWh/día
# Paneles necesarios: 4.1 → 5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significan las siglas HSP?
# 2. ¿Qué suman los paneles conectados en serie?
# 3. ¿Qué componente protege la batería de sobrecarga en un sistema aislado?
# 4. ¿Quién debe hacer la conexión a la red?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Horas de sol pico
# 2. La tensión
# 3. El controlador de carga
# 4. Personal calificado y autorizado
# 
# </details>
# 
# ### Pregunta de práctica
# El inversor de un sistema fotovoltaico…
# - A) Almacena energía
# - B) Convierte la corriente continua en alterna
# - C) Mide el sol
# - D) Fabrica las celdas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Pasa de CC (paneles) a CA (red/cargas).
# 
# </details>

# ## EL5.4 · Diagnóstico de fallas y mantenimiento eléctrico
# 
# ### Explicado fácil
# Diagnosticar es ir de lo simple a lo complejo: ¿hay tensión? ¿hay continuidad? ¿qué cambió justo antes de la falla?
# 
# ### Desarrollo
# **Método.** Síntomas → inspección → medición → aislar → reparar → probar → registrar.
# 
# | Síntoma | Causa probable |
# |---|---|
# | Breaker salta al instante | Cortocircuito o falla franca a tierra |
# | Breaker salta tras minutos | Sobrecarga o contacto flojo que calienta |
# | Salta el diferencial | Fuga a tierra en un aparato |
# | Motor zumba y no gira | Falta una fase |
# | Luces que varían de brillo | Neutro flojo o cable insuficiente |
# 
# **Instrumentos:** multímetro, pinza, **megóhmetro** (aislamiento, con el circuito sin energía), telurómetro y cámara termográfica (bornes calientes).
# 
# **Mantenimiento preventivo:** reapriete de bornes, limpieza, termografía anual en tableros y medición de la tierra.
# 
# #### 💬 Conversación de estudio: «Un taller con poca potencia»
# 
# **Gerente Andrés:** Mi taller tiene un motor de 50 kW y la eléctrica me recarga la factura por bajo factor de potencia.
# 
# **Ing. Paola:** ¿Cuánto mide el factor de potencia?
# 
# **Andrés:** 0,8.
# 
# **Ing. Paola:** Con ese valor el motor pide 82 A a 440 V. Si lo subimos a 0,95 pediría unos 69 A, y necesitamos unos 21 kvar de condensadores. ¿Qué te preocupa?
# 
# **Andrés:** Que tengo dos variadores de frecuencia nuevos.
# 
# **Ing. Paola:** Buena observación. Los variadores generan armónicas; si ponemos condensadores sin cuidado pueden resonar. Hay que medir la distorsión y usar un banco con reactores de protección.
# 
# **Andrés:** ¿Y quién conecta todo eso?
# 
# **Ing. Paola:** Personal calificado. Yo hago el estudio y el diseño; la instalación se hace con permiso y siguiendo la norma. Después medimos de nuevo para confirmar que el factor de potencia quedó donde queríamos.
# 
# ### Fórmulas y reglas
# 
# ```
# Síntomas → inspección → medición → aislar → reparar → probar → registrar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ejemplos de lectura:
# • Breaker salta al instante al cerrar → cortocircuito o falla franca a tierra.
# • Breaker salta tras minutos con carga → sobrecarga o contacto flojo que calienta.
# • Diferencial salta al conectar un aparato → fuga a tierra en ese aparato.
# • Motor trifásico zumba y no gira → una fase falta (fusible o contacto abierto).
# • Luces que varían de brillo al encender otro aparato → neutro flojo o conductor insuficiente.
# ```

# ### Ejercicios
# 1. ¿Qué instrumento mide el aislamiento?
# 2. ¿Qué causa un breaker que salta tras unos minutos de carga?
# 3. ¿Qué se revisa primero en un diagnóstico?
# 4. ¿Qué cámara detecta bornes calientes?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Megóhmetro
# 2. Sobrecarga o contacto flojo
# 3. Síntomas e inspección visual
# 4. Cámara termográfica
# 
# </details>
# 
# ### Pregunta de práctica
# Si un breaker salta de inmediato al cerrarlo, lo más probable es…
# - A) Un cortocircuito
# - B) Una pequeña sobrecarga
# - C) Que el cable es nuevo
# - D) Que hay poca carga
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El disparo instantáneo indica una falla franca.
# 
# </details>
