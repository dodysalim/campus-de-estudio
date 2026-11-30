#!/usr/bin/env python
# coding: utf-8

# # Soldadura
# 
# De la seguridad y el arco eléctrico a los procesos SMAW, MIG/MAG, TIG, alambre tubular, oxicorte y plasma, uniones y posiciones, aporte de calor, defectos, inspección, WPS y calificación, y costos.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **SO1**: 1. Seguridad y equipo de protección personal; 2. El circuito de soldadura y la potencia del arco; 3. Metales que se sueldan y soldabilidad
# - **SO2**: 1. Electrodo revestido (SMAW); 2. MIG/MAG y TIG; 3. Alambre tubular, oxicorte y plasma
# - **SO3**: 1. Tipos de unión y preparación de bordes; 2. Posiciones de soldadura: 1G a 6G; 3. Resistencia de una soldadura de filete
# - **SO4**: 1. Aporte de calor; 2. Defectos de soldadura: causas y remedios; 3. Carbono equivalente, precalentamiento y distorsión
# - **SO5**: 1. Inspección y ensayos; 2. WPS, PQR y calificación del soldador; 3. Costos y productividad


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


# # Bloque SO1

# ## SO1.1 · Seguridad y equipo de protección personal
# 
# ### Explicado fácil
# Soldar es fácil de empezar y fácil de hacerse daño: quemaduras, luz del arco, humos y descargas. La seguridad va antes que la técnica.
# 
# ### Desarrollo
# **Antes de encender la máquina.** El arco llega a miles de grados y emite luz ultravioleta e infrarroja. Sin protección, la luz quema la córnea en horas («arco de ojo») y la piel como una quemadura solar fuerte.
# 
# **Riesgos principales**
# 
# | Riesgo | De dónde viene | Cómo se controla |
# |---|---|---|
# | Radiación | Arco | Careta con filtro (sombra 10–13 según la corriente), ropa que cubra todo |
# | Quemaduras | Chispas, metal caliente | Cuero, guantes secos, calzado cerrado |
# | Humos y gases | Metal, fundente, galvanizado, pintura | Extracción local, ventilación, respirador si hace falta |
# | Descarga eléctrica | Cables dañados, humedad | Aislar, no soldar mojado, masa firme |
# | Incendio / explosión | Combustibles, recipientes cerrados | Permiso de trabajo en caliente, extintor, limpiar y ventilar |
# 
# **Regla de oro:** nunca sueldes un tanque, tambor o tubo cerrado que contuvo combustible sin un procedimiento de limpieza y autorización: puede explotar.
# 
# Los cilindros se transportan con capuchón y se amarran de pie; el oxígeno **nunca** se toca con grasa o aceite.
# 
# *Este material es de estudio. La práctica real se hace con un instructor y con los permisos de tu lugar de trabajo.*
# 
# ### Fórmulas y reglas
# 
# ```
# Careta con filtro
# guantes
# ropa de cuero
# ventilación
# extintor
# permiso de trabajo en caliente
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista antes de soldar:
# □ Careta y filtro correctos; gafas puestas
# □ Guantes y ropa sin aceite, secos y sin agujeros
# □ Zona despejada de combustibles (radio de varios metros) y extintor a mano
# □ Ventilación o extracción de humos
# □ Cable de masa firme y cables sin cortes
# □ Cilindros sujetos y mangueras sin fugas
# □ Nunca soldar recipientes cerrados o que contuvieron combustibles
# ```

# ### Ejercicios
# 1. ¿Qué daño causa mirar el arco sin protección?
# 2. ¿Por qué es peligroso el galvanizado?
# 3. ¿Se puede soldar un tanque que contuvo combustible sin limpiarlo?
# 4. ¿Cómo se transportan los cilindros?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Quemadura en la córnea (arco de ojo)
# 2. Libera humo de óxido de zinc
# 3. No
# 4. Asegurados y con el capuchón puesto
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de soldar cerca de materiales combustibles hay que…
# - A) Soldar rápido
# - B) Mojar la careta
# - C) Quitarse los guantes
# - D) Retirarlos o protegerlos y tener un extintor
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Las chispas y el metal caliente viajan varios metros.
# 
# </details>

# ## SO1.2 · El circuito de soldadura y la potencia del arco
# 
# ### Explicado fácil
# La máquina entrega corriente por un circuito cerrado: electrodo, arco, pieza y cable de masa. El arco concentra tanta energía que funde el metal.
# 
# ### Desarrollo
# **El circuito.** Máquina → cable del electrodo → arco → pieza → cable de masa → máquina. Si algo se interrumpe (mala masa, cable roto), el arco falla o se calienta el cable.
# 
# **Potencia del arco:** $P=V\cdot I$. Con 24 V y 180 A, $P=4320\ \text{W}=4{,}32\ \text{kW}$.
# 
# - La **corriente** controla la cantidad de energía y la **penetración**.
# - La **tensión** depende sobre todo de la **longitud del arco**: arco largo, más tensión, cordón más ancho y plano, más salpicaduras.
# 
# **Fuentes**
# 
# - *Corriente constante* (SMAW, TIG): la corriente casi no cambia aunque cambie el arco.
# - *Tensión constante* (MIG/MAG, FCAW): el alambre se alimenta solo y la máquina ajusta la corriente.
# 
# **Polaridad.** DCEP (electrodo positivo): más penetración con muchos electrodos y en MIG. DCEN (electrodo negativo): más calor en la pieza y menos en el electrodo, común en TIG. CA: aluminio en TIG.
# 
# **Ciclo de trabajo.** Una máquina «200 A al 60 %» puede soldar 6 minutos de cada 10 a 200 A; si la pasas, el protector térmico la detiene.
# 
# ### Sintaxis clave
# 
# ```
# P = V·I
# ciclo de trabajo = minutos de soldadura / 10 min
# ```
# 


V, I = 24, 180
P = V*I
print("Potencia del arco:", P, "W =", P/1000, "kW")
ciclo = 0.60
print("Con ciclo del", int(ciclo*100), "%:", ciclo*10, "min soldando y", (1-ciclo)*10, "min de descanso cada 10 min")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Potencia del arco: 4320 W = 4.32 kW
# Con ciclo del 60 %: 6.0 min soldando y 4.0 min de descanso cada 10 min
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo se calcula la potencia del arco?
# 2. ¿Qué es el ciclo de trabajo?
# 3. ¿Qué polaridad da más penetración con muchos electrodos?
# 4. ¿Qué causa una mala conexión de masa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Tensión por corriente
# 2. El porcentaje de 10 minutos que la máquina puede trabajar a su corriente nominal
# 3. Electrodo positivo (DCEP)
# 4. Arco inestable y calentamiento
# 
# </details>
# 
# ### Pregunta de práctica
# En un circuito de soldadura, la corriente regula principalmente…
# - A) El color del arco
# - B) El tipo de gas
# - C) El ruido
# - D) La penetración
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. A mayor corriente, más energía y más penetración.
# 
# </details>

# ## SO1.3 · Metales que se sueldan y soldabilidad
# 
# ### Explicado fácil
# No todos los metales se sueldan igual. Conocer el material evita fisuras, poros y uniones frágiles.
# 
# ### Desarrollo
# **Cada metal se porta distinto.** Piensa en tres preguntas: ¿cuánto carbono tiene?, ¿conduce mucho el calor?, ¿forma un óxido difícil?
# 
# **Acero dulce:** el más amable; ideal para aprender.
# 
# **Acero de alto carbono o aleado:** se endurece al enfriarse rápido y se fisura. Se precalienta y se usa bajo hidrógeno.
# 
# **Inoxidable:** conduce poco el calor, por lo que se concentra y se deforma más. No lo toques con cepillos ni discos usados en acero al carbono: se contamina y se oxida.
# 
# **Aluminio:** conduce muy bien el calor y su óxido funde a unos 2000 °C mientras el metal base funde a unos 660 °C; se limpia justo antes de soldar y se usa TIG con CA o MIG con argón.
# 
# **Fundición:** frágil; precalentar y enfriar muy despacio.
# 
# **Carbono equivalente:** $CE=C+\dfrac{Mn}{6}+\dfrac{Cr+Mo+V}{5}+\dfrac{Ni+Cu}{15}$. Mientras más alto, más riesgo de fisura en frío.
# 
# **Limpieza:** la mitad de la soldadura. Óxido, pintura, aceite y humedad producen poros.
# 
# #### 💬 Conversación de estudio: «Mi primer día en el taller»
# 
# **Instructor Mauricio:** Antes de tocar la máquina, cuéntame qué ves en esta mesa.
# 
# **Aprendiz Andrés:** Una careta, guantes, un mandil de cuero… y un tanque de metal en la esquina.
# 
# **Mauricio:** ¿Qué haces con ese tanque?
# 
# **Andrés:** Es chatarra, lo puedo cortar para hacer una parrilla.
# 
# **Mauricio:** No. No sabemos qué contuvo. Si tuvo combustible, el vapor residual puede explotar con una chispa. Primero se limpia con un procedimiento, se ventila y alguien autoriza.
# 
# **Andrés:** Entiendo. ¿Y el mandil de cuero por qué?
# 
# **Mauricio:** Las chispas y el calor atraviesan el algodón sintético y la ropa de nailon se derrite sobre la piel. Y el filtro de la careta: ¿puedes mirar el arco con gafas de sol?
# 
# **Andrés:** No, ¿verdad?
# 
# **Mauricio:** No. Un filtro de soldar es otra cosa. Con gafas normales te sale arco de ojo y por la noche sientes arena en los ojos.
# 
# ### Fórmulas y reglas
# 
# ```
# CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15
# limpiar antes de soldar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Metal            Dificultad  Notas
# ---------------  ----------  -----------------------------------------
# Acero dulce      Baja        El más tolerante; buen punto de partida
# Acero aleado     Media-alta  Precalentar, bajo hidrógeno
# Inoxidable       Media       Controlar calor, evitar contaminación
# Aluminio         Media-alta  Quitar óxido, TIG CA o MIG con argón
# Fundición        Alta        Precalentar y enfriar despacio
# Cobre            Alta        Mucho calor por su conductividad
# ```

# ### Ejercicios
# 1. ¿Qué metal forma una capa de óxido difícil de fundir?
# 2. ¿Qué debe hacerse antes de soldar?
# 3. ¿Qué material suele necesitar precalentamiento y enfriamiento lento?
# 4. ¿Con qué se evita contaminar el inoxidable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El aluminio
# 2. Limpiar óxido, pintura, aceite y humedad
# 3. La fundición
# 4. No usando herramientas de acero al carbono
# 
# </details>
# 
# ### Pregunta de práctica
# La soldabilidad de un acero al carbono se estima con…
# - A) El peso
# - B) El carbono equivalente
# - C) El precio
# - D) El color
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. A mayor CE, más riesgo de fisuras en frío.
# 
# </details>

# # Bloque SO2

# ## SO2.1 · Electrodo revestido (SMAW)
# 
# ### Explicado fácil
# El proceso más simple y portátil: una varilla con revestimiento que genera el arco, el gas protector y la escoria.
# 
# ### Desarrollo
# **Electrodo revestido (SMAW).** Una varilla de acero con un revestimiento. Al saltar el arco, el núcleo funde y el revestimiento hace tres cosas: **gas protector, escoria** y estabilidad del arco.
# 
# **Leer un código: E7018**
# 
# - **E**: electrodo.
# - **70**: resistencia a la tracción mínima en ksi (70 000 psi ≈ 482 MPa).
# - **1**: posiciones (1 = todas).
# - **8**: tipo de revestimiento y corriente (bajo hidrógeno).
# 
# **Los de siempre**
# 
# | Electrodo | Carácter | Uso |
# |---|---|---|
# | E6010 / E6011 | Muy penetrante, tolera óxido y suciedad | Raíces, reparaciones |
# | E6013 | Suave, fácil de encender | Láminas, trabajos generales |
# | E7018 | Bajo hidrógeno, cordón de alta calidad | Estructuras, aceros más exigentes |
# 
# **Corriente de partida:** unos 30 a 40 A por milímetro de diámetro (un electrodo de 3,2 mm: 96–128 A), ajustada con la tabla del fabricante.
# 
# **Técnica:** arco corto (aprox. el diámetro del alambre), ángulo de avance de 10° a 20°, velocidad que mantenga el baño con un ancho de 2 a 3 veces el diámetro. Retira la escoria entre pasadas.
# 
# **E7018:** se guarda seco (horno de conservación). Si se humedece, el hidrógeno causa porosidad y fisuras.
# 
# ### Sintaxis clave
# 
# ```
# E7018: 70 ksi, todas las posiciones, bajo hidrógeno
# I ≈ 30–40 A por mm de diámetro
# ```
# 


d = 3.2   # mm, diámetro del electrodo
print("Rango aproximado para", d, "mm:", int(30*d), "a", int(40*d), "A (verifica la tabla del fabricante)")
ksi = 70
print("E7018 → resistencia mínima:", ksi, "ksi =", round(ksi*6.89476), "MPa")
print("Código E6011: resistencia", 60, "ksi =", round(60*6.89476), "MPa")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Rango aproximado para 3.2 mm: 96 a 128 A (verifica la tabla del fabricante)
# E7018 → resistencia mínima: 70 ksi = 483 MPa
# Código E6011: resistencia 60 ksi = 414 MPa
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué indica el 70 en E7018?
# 2. ¿Qué electrodo penetra más y tolera suciedad?
# 3. ¿Para qué sirve la escoria?
# 4. ¿Cómo se guarda el E7018?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La resistencia mínima de 70 ksi
# 2. El E6010 o E6011
# 3. Protege y enfría despacio el cordón
# 4. Seco, en horno de conservación
# 
# </details>
# 
# ### Pregunta de práctica
# Un electrodo E7018 es de tipo…
# - A) Bajo hidrógeno
# - B) Celulósico
# - C) Inoxidable
# - D) Para aluminio
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es el electrodo de alta calidad, que debe guardarse seco.
# 
# </details>

# ## SO2.2 · MIG/MAG y TIG
# 
# ### Explicado fácil
# MIG/MAG usa un alambre continuo y gas: es rápido. TIG usa un electrodo de tungsteno que no se consume: es lento, limpio y preciso.
# 
# ### Desarrollo
# **MIG/MAG.** Un alambre continuo sale de la pistola con el gas. Es rápido y fácil de aprender.
# 
# - *MIG* (gas inerte, argón): aluminio y no ferrosos.
# - *MAG* (gas activo, CO₂ o mezclas con argón): acero.
# 
# **Ajustes**
# 
# - **Velocidad de alambre** → define la corriente.
# - **Tensión** → define el arco y el ancho del cordón.
# - **Gas:** unos 12–20 L/min según corriente y viento.
# - **Extensión del alambre** (stick-out): 10–15 mm.
# 
# **Transferencias:** cortocircuito (láminas y fuera de posición), spray (posición plana, corriente alta), globular y pulsada.
# 
# **TIG.** Un electrodo de **tungsteno** no se funde; el arco calienta, tú añades la varilla con la otra mano y el gas es argón puro. Con pedal regulas la corriente.
# 
# - Calidad excelente en **inoxidable, aluminio y raíces de tubería**.
# - Más lento y exige más destreza y limpieza.
# 
# | Proceso | Velocidad | Destreza | Uso |
# |---|---|---|---|
# | SMAW | Media | Media | Obra y reparación |
# | MIG/MAG | Alta | Baja–media | Producción |
# | TIG | Baja | Alta | Calidad fina |
# 
# ### Fórmulas y reglas
# 
# ```
# MIG/MAG: alambre continuo + gas
# TIG: tungsteno + argón + varilla
# ```
# 

# ### Otro ejemplo
# 
# ```
# Proceso   Velocidad  Calidad  Dificultad  Uso típico
# --------  ---------  -------  ----------  ---------------------------------
# SMAW      Media      Buena    Media       Obra, campo, reparación
# MIG/MAG   Alta       Buena    Baja-media  Producción, carrocería, estructuras
# TIG       Baja       Muy alta Alta        Inoxidable, aluminio, tubería, raíces
# FCAW      Alta       Buena    Media       Estructuras gruesas, exterior
# ```

# ### Ejercicios
# 1. ¿Qué gas se usa en TIG?
# 2. ¿Qué proceso usa alambre continuo?
# 3. ¿Cuál controla mejor la calidad en espesores finos?
# 4. ¿Qué variable define la corriente en MIG?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Argón
# 2. MIG/MAG
# 3. TIG
# 4. La velocidad de alambre
# 
# </details>
# 
# ### Pregunta de práctica
# El proceso con electrodo de tungsteno no consumible es…
# - A) MIG
# - B) SMAW
# - C) Oxicorte
# - D) TIG
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. TIG usa tungsteno que no se funde.
# 
# </details>

# ## SO2.3 · Alambre tubular, oxicorte y plasma
# 
# ### Explicado fácil
# Hay otros procesos que completan el taller: el alambre tubular para estructuras, y el oxicorte y el plasma para cortar.
# 
# ### Desarrollo
# **Alambre tubular (FCAW).** Un alambre hueco relleno de fundente. Deposita mucho y funciona al aire libre cuando es autoprotegido. Deja escoria y más humo.
# 
# **Oxicorte.** La llama precalienta el acero hasta unos 900 °C y un chorro de oxígeno puro lo quema y expulsa. Corta **acero al carbono**; no sirve para inoxidable ni aluminio.
# 
# **Plasma.** Un gas ionizado a más de 10 000 °C corta cualquier metal conductor, rápido y limpio.
# 
# **Seguridad en oxicorte**
# 
# 1. Reguladores correctos y **válvulas antirretorno** en la antorcha.
# 2. Mangueras sin fugas; verificar con agua jabonosa.
# 3. Nada de aceite ni grasa en el oxígeno.
# 4. Cilindros amarrados y lejos del calor.
# 5. Después de usar: cerrar los cilindros y despresurizar mangueras.
# 
# #### 💬 Conversación de estudio: «¿Qué proceso uso?»
# 
# **Cliente Fernando:** Necesito soldar una reja de tubo cuadrado de acero y, aparte, reparar una olla de aluminio. ¿Una sola máquina sirve?
# 
# **Soldadora Carla:** Para la reja, MIG con mezcla de argón y CO₂ o incluso electrodo 6013 funciona bien. Para el aluminio, TIG con CA y argón o MIG de aluminio con pistola especial.
# 
# **Fernando:** ¿Y por qué no soldar el aluminio con electrodo normal?
# 
# **Carla:** Porque el aluminio forma un óxido que funde a mucha más temperatura que el metal, conduce muy bien el calor y no hay electrodo de acero que sirva. Hay que limpiar justo antes y usar el proceso y gas correctos.
# 
# **Fernando:** ¿Y cortar los tubos?
# 
# **Carla:** Sierra o disco. Oxicorte para tubo cuadrado no es lo más limpio ni lo más seguro en un taller pequeño.
# 
# **Fernando:** Entonces cada trabajo, su proceso.
# 
# **Carla:** Exacto. Primero material y espesor, luego el proceso.
# 
# ### Fórmulas y reglas
# 
# ```
# FCAW: alambre con fundente
# oxicorte: solo acero al carbono
# plasma: cualquier metal conductor
# ```
# 

# ### Otro ejemplo
# 
# ```
# Corte    Metales                     Ventaja                  Cuidado
# -------  --------------------------  -----------------------  ----------------------------
# Oxicorte Acero al carbono            Espesores grandes        Gases inflamables y oxígeno
# Plasma   Acero, inox, aluminio       Rápido y limpio          Humos, aire comprimido seco
# Sierra   Todos (según disco)         Sin calor                Chispas, discos, ruido
# ```

# ### Ejercicios
# 1. ¿Qué corta mejor inoxidable y aluminio?
# 2. ¿Qué es el FCAW?
# 3. ¿Qué no debe haber en las conexiones de oxígeno?
# 4. ¿Qué dispositivo evita el retroceso de llama?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El plasma
# 2. Soldadura con alambre tubular con fundente
# 3. Aceite ni grasa
# 4. La válvula antirretorno
# 
# </details>
# 
# ### Pregunta de práctica
# El oxicorte funciona en…
# - A) Cobre puro
# - B) Aluminio
# - C) Acero al carbono
# - D) Vidrio
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El acero se oxida con el chorro de oxígeno y se expulsa.
# 
# </details>

# # Bloque SO3

# ## SO3.1 · Tipos de unión y preparación de bordes
# 
# ### Explicado fácil
# Para unir dos piezas se eligen la junta y el bisel según el espesor y la resistencia que se necesite.
# 
# ### Desarrollo
# **Las cinco juntas.** A **tope**, en **T**, en **esquina**, a **traslape** y de **borde**.
# 
# **Tipos de soldadura**
# 
# - **De ranura:** se rellena un bisel entre dos piezas.
# - **De filete:** triángulo en la esquina de dos piezas.
# - **De tapón / ranura:** unen una pieza sobre otra por un agujero.
# 
# **Preparar bordes.** Para espesores mayores de unos 6 mm se hace un bisel (V de unos 60° incluidos) para que el arco llegue a la raíz. Elementos: **cara de raíz (talón)**, **abertura de raíz** y **ángulo del bisel**.
# 
# **Pasadas.** *Raíz* (primera, la más delicada), *relleno* y *acabado*. Limpia la escoria entre pasadas.
# 
# **Puntos de fijación (punteado).** Pequeñas soldaduras que mantienen la separación y reducen la distorsión.
# 
# **Penetración.** *Completa* (CJP) cuando el metal llega al otro lado; *parcial* (PJP) cuando no. Se elige según la carga.
# 
# ### Fórmulas y reglas
# 
# ```
# Junta: tope
# T
# esquina
# traslape
# borde
# bisel V ≈ 60°
# pasada de raíz, relleno, acabado
# ```
# 

# ### Otro ejemplo
# 
# ```
# Espesor        Preparación habitual
# -------------  ---------------------------------------------
# Hasta ~3 mm    Sin bisel; abertura pequeña
# 6 a 20 mm      Bisel en V (≈60° incluido), cara de raíz y abertura
# Más de ~20 mm  Doble V o U para reducir metal depositado
# ```

# ### Ejercicios
# 1. ¿Para qué sirve el bisel?
# 2. ¿Qué es la pasada de raíz?
# 3. ¿Para qué se puntea?
# 4. ¿Cuál es el ángulo habitual de un bisel en V?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para lograr penetración en espesores grandes
# 2. La primera pasada, en el fondo de la junta
# 3. Para fijar las piezas y controlar la distorsión
# 4. Unos 60° incluidos
# 
# </details>
# 
# ### Pregunta de práctica
# Una junta donde dos piezas quedan formando una letra T se llama…
# - A) Junta de borde
# - B) Junta en T
# - C) Junta de traslape
# - D) Junta a tope
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Una pieza va perpendicular a la otra.
# 
# </details>

# ## SO3.2 · Posiciones de soldadura: 1G a 6G
# 
# ### Explicado fácil
# No es lo mismo soldar mirando hacia abajo que sobre tu cabeza. Cada posición exige ajustar corriente y técnica.
# 
# ### Desarrollo
# **Posiciones.**
# 
# | Código | Placa | Tubo |
# |---|---|---|
# | 1G / 1F | Plana | Tubo girando |
# | 2G / 2F | Horizontal | Tubo vertical |
# | 3G / 3F | Vertical | — |
# | 4G / 4F | Sobrecabeza | — |
# | 5G | — | Tubo horizontal fijo |
# | 6G | — | Tubo a 45° fijo (la más exigente) |
# 
# **Qué cambia**
# 
# - **Vertical y sobrecabeza:** baja la corriente y usa movimientos controlados; si el baño es grande, la gravedad lo tira.
# - **Vertical ascendente** (de abajo hacia arriba) da más penetración; **descendente** es más rápido pero poco penetrante: no es para espesores gruesos ni cargas altas.
# - **Tubo 6G:** es la posición típica de las pruebas de calificación porque obliga a soldar en todas las posiciones en una sola junta.
# 
# ### Fórmulas y reglas
# 
# ```
# 1G plana
# 2G horizontal
# 3G vertical
# 4G sobrecabeza
# 6G tubo a 45°
# ```
# 

# ### Otro ejemplo
# 
# ```
# Posición  Placa/tubo     Dificultad
# --------  --------------  ----------
# 1G        Plana           Baja
# 2G        Horizontal      Media
# 3G        Vertical        Media-alta
# 4G        Sobrecabeza     Alta
# 5G        Tubo fijo horiz Alta
# 6G        Tubo a 45° fijo Muy alta
# ```

# ### Ejercicios
# 1. ¿Qué posición es plana?
# 2. ¿Qué posición de tubo suele pedirse en calificaciones exigentes?
# 3. ¿Qué se hace con la corriente en vertical o sobrecabeza?
# 4. ¿Por qué se baja la corriente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1G
# 2. La 6G
# 3. Se baja
# 4. Para que el baño no gotee por gravedad
# 
# </details>
# 
# ### Pregunta de práctica
# La posición 4G corresponde a soldar…
# - A) En vertical
# - B) Sobre cabeza
# - C) En tubo inclinado
# - D) En plano
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El soldador trabaja por debajo de la pieza.
# 
# </details>

# ## SO3.3 · Resistencia de una soldadura de filete
# 
# ### Explicado fácil
# Un filete trabaja por su garganta, que es más pequeña que el cateto. Por eso hace falta calcular, no adivinar.
# 
# ### Desarrollo
# **El filete trabaja por la garganta.** Si el cateto mide $w$, la garganta efectiva de un filete de lados iguales es $a=0{,}707\,w$.
# 
# **Resistencia (método AISC, ilustrativo):** $\phi R_n=0{,}75\cdot0{,}60\cdot F_{EXX}\cdot a$ por unidad de longitud.
# 
# Con $w=6\ \text{mm}$ y E70 ($F_{EXX}=482\ \text{MPa}$): $a=4{,}24\ \text{mm}$ → $\phi R_n\approx920\ \text{N/mm}$. Cien milímetros de cordón: unos $92\ \text{kN}$.
# 
# **Lecciones:** duplicar el cateto duplica la resistencia, pero **cuadruplica** el material depositado (el área del triángulo crece con $w^2$). Por eso a veces es mejor un cordón más largo que uno más grueso.
# 
# **Aviso:** esto es un ejercicio de estudio. Las uniones que sostienen cargas las diseña y aprueba un ingeniero con la norma vigente; la soldadura estructural exige procedimiento y soldador calificados.
# 
# #### 💬 Conversación de estudio: «El cordón gordo»
# 
# **Aprendiz Lucas:** Mi cordón de filete es enorme. Más soldadura, más resistente, ¿no?
# 
# **Inspectora Gabriela:** Mide el cateto. ¿Cuánto es?
# 
# **Lucas:** Doce milímetros. El plano pedía seis.
# 
# **Gabriela:** Con seis, la garganta es unos 4,2 mm. Con doce, unos 8,5 mm: el doble de resistencia, pero cuatro veces más metal depositado, más calor, más distorsión y más tiempo.
# 
# **Lucas:** O sea que me pasé y perdí plata.
# 
# **Gabriela:** Y posiblemente deformaste la pieza. El plano fija el cateto por una razón. Hazlo del tamaño pedido y revisa con un calibrador de filetes.
# 
# **Lucas:** ¿Y si pido más resistencia?
# 
# **Gabriela:** No la decides tú: lo calcula el ingeniero. Tú ejecutas el procedimiento.
# 
# ### Sintaxis clave
# 
# ```
# a = 0,707·w
# φRn = 0,75·0,6·F_EXX·a (por unidad de longitud)
# ```
# 


w = 6          # mm, cateto
FEXX = 482     # MPa (E70)
a = 0.707*w
phiRn = 0.75*0.60*FEXX*a     # N/mm
print("Garganta efectiva:", round(a,2), "mm")
print("Resistencia de diseño por mm de cordón:", round(phiRn), "N/mm")
L = 100        # mm de cordón
print("Capacidad de", L, "mm de cordón:", round(phiRn*L/1000,1), "kN")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Garganta efectiva: 4.24 mm
# Resistencia de diseño por mm de cordón: 920 N/mm
# Capacidad de 100 mm de cordón: 92.0 kN
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el cateto?
# 2. ¿Qué trabaja en un filete?
# 3. ¿Quién diseña las uniones estructurales?
# 4. ¿Cuál es F_EXX de un E70?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El lado del triángulo del filete
# 2. La garganta
# 3. Un ingeniero con las normas vigentes
# 4. 70 ksi, unos 482 MPa
# 
# </details>
# 
# ### Pregunta de práctica
# En un filete de lados iguales, la garganta efectiva es…
# - A) 0,2 por el cateto
# - B) Igual al cateto
# - C) 0,707 por el cateto
# - D) El doble del cateto
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La garganta es la altura del triángulo, o 0,707·w.
# 
# </details>

# # Bloque SO4

# ## SO4.1 · Aporte de calor
# 
# ### Explicado fácil
# El calor que entra a la pieza decide cómo queda el metal: poco calor deja falta de fusión; demasiado quema, deforma y debilita.
# 
# ### Desarrollo
# **El calor que entra.**
# 
# $$HI=\frac{V\cdot I\cdot 60}{1000\cdot v}\ \ [\text{kJ/mm}]$$
# 
# con $v$ en mm/min. Con 24 V, 200 A y 300 mm/min: $HI=0{,}96\ \text{kJ/mm}$; con eficiencia 0,8, el aporte neto es $0{,}77\ \text{kJ/mm}$.
# 
# **Efectos**
# 
# - **Mucho aporte:** zona afectada por el calor ancha, grano grande, deformación, pérdida de resistencia en algunos aceros.
# - **Poco aporte:** enfriamiento rápido, dureza alta, riesgo de fisuras y falta de fusión.
# 
# **Reglas prácticas.** Si bajas la velocidad a la mitad, el aporte se **duplica**. El inoxidable y los aceros de alta resistencia suelen tener un límite máximo de aporte en el procedimiento.
# 
# ### Sintaxis clave
# 
# ```
# HI = V·I·60/(1000·v) [kJ/mm]
# HI_neto = η·HI
# ```
# 


V, I, v = 24, 200, 300
HI = V*I*60/(1000*v)
print("HI =", round(HI,2), "kJ/mm")
eta = 0.8
print("HI neto (η =", eta, "):", round(eta*HI,2), "kJ/mm")
v2 = 150
print("Si avanzas a la mitad de velocidad:", round(V*I*60/(1000*v2),2), "kJ/mm")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# HI = 0.96 kJ/mm
# HI neto (η = 0.8 ): 0.77 kJ/mm
# Si avanzas a la mitad de velocidad: 1.92 kJ/mm
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿En qué unidades suele darse el aporte de calor?
# 2. ¿Qué variable es inversamente proporcional al aporte?
# 3. ¿Qué proceso tiene menor eficiencia térmica, TIG o MIG?
# 4. ¿Qué pasa con demasiado calor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. kJ/mm
# 2. La velocidad de avance
# 3. El TIG
# 4. Más deformación y zona afectada más ancha
# 
# </details>
# 
# ### Pregunta de práctica
# Si reduces a la mitad la velocidad de avance, el aporte de calor…
# - A) Se duplica
# - B) Se reduce a la mitad
# - C) Se mantiene
# - D) Desaparece
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. HI es inversamente proporcional a la velocidad.
# 
# </details>

# ## SO4.2 · Defectos de soldadura: causas y remedios
# 
# ### Explicado fácil
# Un defecto casi siempre tiene una causa que se puede corregir: limpieza, corriente, ángulo, gas o velocidad.
# 
# ### Desarrollo
# **Un defecto, una causa.**
# 
# | Defecto | Causa típica | Remedio |
# |---|---|---|
# | Porosidad | Humedad, aceite, poco gas, viento | Limpiar, secar, proteger |
# | Falta de fusión | Corriente baja, ángulo malo | Subir corriente, corregir técnica |
# | Falta de penetración | Abertura o talón inadecuado | Ajustar junta y corriente |
# | Socavado | Corriente alta, arco largo | Bajar corriente, acortar arco |
# | Inclusión de escoria | Mala limpieza entre pasadas | Cepillar y picar |
# | Fisura | Enfriamiento rápido, hidrógeno, alto carbono | Precalentar, bajo hidrógeno |
# | Salpicaduras | Tensión alta, gas inadecuado | Ajustar parámetros |
# 
# **Método para corregir:** primero limpieza, luego gas/ambiente, luego parámetros y por último técnica. Cambia **una** variable a la vez.
# 
# ### Fórmulas y reglas
# 
# ```
# Porosidad
# falta de fusión
# socavado
# inclusión de escoria
# fisura
# ```
# 

# ### Otro ejemplo
# 
# ```
# Defecto            Causa frecuente                     Remedio
# -----------------  ----------------------------------  -----------------------------
# Porosidad          Humedad, aceite, poco gas, viento   Limpiar, secar, proteger
# Falta de fusión    Corriente baja / ángulo malo        Subir corriente, corregir ángulo
# Socavado           Corriente alta / arco largo         Bajar corriente, acortar arco
# Inclusión escoria  Mala limpieza entre pasadas         Cepillar y picar bien
# Fisura             Enfriamiento rápido, hidrógeno      Precalentar, bajo hidrógeno
# ```

# ### Ejercicios
# 1. ¿Qué causa un socavado?
# 2. ¿Cómo se previenen las fisuras en frío?
# 3. ¿Qué causa las inclusiones de escoria?
# 4. ¿Qué se hace con la porosidad por viento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Corriente excesiva o arco largo
# 2. Precalentando y usando bajo hidrógeno seco
# 3. Mala limpieza entre pasadas
# 4. Proteger la zona de las corrientes de aire
# 
# </details>
# 
# ### Pregunta de práctica
# Los agujeritos dentro del cordón son…
# - A) Salpicadura
# - B) Socavado
# - C) Porosidad
# - D) Distorsión
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Son gas atrapado en el metal.
# 
# </details>

# ## SO4.3 · Carbono equivalente, precalentamiento y distorsión
# 
# ### Explicado fácil
# Cuanto más duro y grueso es el acero, más rápido se enfría y más se agrieta. Precalentar frena el enfriamiento.
# 
# ### Desarrollo
# **Carbono equivalente y precalentamiento.** Con $C=0{,}20$, $Mn=1{,}00$, $Cr=0{,}10$, $Mo=0{,}05$, $Ni=0{,}10$ y $Cu=0{,}20$:
# 
# $$CE=0{,}20+\tfrac{1{,}00}{6}+\tfrac{0{,}15}{5}+\tfrac{0{,}30}{15}\approx0{,}42$$
# 
# Un $CE<0{,}35$ se considera de buena soldabilidad; entre 0,35 y 0,50 suele pedir precalentamiento; por encima de 0,50, procedimiento especial. La **temperatura** la fija la norma o el procedimiento según espesor, CE y nivel de hidrógeno.
# 
# **Por qué precalentar:** enfría más despacio y deja salir el hidrógeno, que es el culpable de las fisuras en frío.
# 
# **Distorsión:** el cordón se contrae al enfriarse y arrastra la pieza. Se reduce con punteado, secuencia alterna (paso peregrino), soldadura simétrica, menos aporte y fijaciones.
# 
# #### 💬 Conversación de estudio: «La pieza se dobló»
# 
# **Soldador Iván:** Soldé un perfil largo de un lado y se curvó como un arco.
# 
# **Supervisora Elena:** ¿Soldaste todo el cordón de un solo lado y de corrido?
# 
# **Iván:** Sí, de punta a punta.
# 
# **Elena:** El cordón se enfría y se contrae solo en ese lado; eso dobla la pieza. La próxima vez: punteas bien, sueldas en tramos alternados de un lado y del otro, y reduces el aporte de calor.
# 
# **Iván:** ¿Y si el acero es más duro?
# 
# **Elena:** Calculas el carbono equivalente. Si pasa de 0,35 se precalienta y se usa electrodo de bajo hidrógeno seco, porque un enfriamiento rápido en acero duro se fisura.
# 
# **Iván:** Entonces no solo importa la técnica sino el material.
# 
# **Elena:** Y el procedimiento: está escrito en el WPS. No improvisamos.
# 
# ### Sintaxis clave
# 
# ```
# CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15
# ```
# 


C, Mn, Cr, Mo, V, Ni, Cu = 0.20, 1.00, 0.10, 0.05, 0.0, 0.10, 0.20
CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15
print("CE =", round(CE,3))
print("Soldabilidad:", "buena" if CE < 0.35 else "requiere cuidado (precalentamiento)" if CE <= 0.50 else "crítica")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# CE = 0.417
# Soldabilidad: requiere cuidado (precalentamiento)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué se precalienta?
# 2. ¿Qué técnica reduce la distorsión?
# 3. ¿Cuál es el CE de buena soldabilidad?
# 4. ¿Dónde se determina la temperatura de precalentamiento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para enfriar más despacio y dejar salir el hidrógeno
# 2. Secuencias alternadas y puntos de fijación
# 3. Menos de unos 0,35
# 4. En una norma o en el procedimiento
# 
# </details>
# 
# ### Pregunta de práctica
# Un carbono equivalente alto indica…
# - A) Que no se puede soldar con fuego
# - B) Mayor riesgo de fisuras y necesidad de precalentar
# - C) Nada importante
# - D) Menor dureza
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El acero se endurece más al enfriarse.
# 
# </details>

# # Bloque SO5

# ## SO5.1 · Inspección y ensayos
# 
# ### Explicado fácil
# Un cordón bonito no siempre es un cordón bueno. La inspección confirma que cumple con el procedimiento y la norma.
# 
# ### Desarrollo
# **Inspección.**
# 
# - **VT (visual):** siempre primero, barata. Mide cordón, socavado, porosidad, fisuras, salpicaduras, alineación.
# - **PT (líquidos penetrantes):** fisuras superficiales.
# - **MT (partículas magnéticas):** superficiales y cercanas, solo ferromagnéticos.
# - **UT (ultrasonido):** defectos internos.
# - **RT (radiografía):** imagen interna; requiere protección radiológica.
# 
# **Destructivos:** doblez guiado, tracción, impacto Charpy, macro y dureza.
# 
# Los **criterios de aceptación** los fija el código del trabajo (AWS D1.1 estructuras de acero; ASME IX y B31.3 recipientes y tuberías). UT y RT los interpretan técnicos **certificados**.
# 
# ### Fórmulas y reglas
# 
# ```
# VT
# PT
# MT
# UT
# RT
# criterios de aceptación según el código
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ensayo   Detecta                         Notas
# -------  ------------------------------  ----------------------------------
# VT       Defectos visibles               Siempre primero; barato
# PT       Fisuras superficiales           Cualquier material no poroso
# MT       Superficiales y subsuperficiales Solo ferromagnéticos
# UT       Internos                        Requiere técnico certificado
# RT       Internos (imagen)               Protección radiológica
# ```

# ### Ejercicios
# 1. ¿Qué ensayo detecta fisuras superficiales con un líquido?
# 2. ¿Qué ensayo funciona solo en materiales ferromagnéticos?
# 3. ¿Qué ensayo usa ondas de sonido para ver defectos internos?
# 4. ¿Quién fija los criterios de aceptación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Líquidos penetrantes
# 2. Partículas magnéticas
# 3. El ultrasonido
# 4. El código aplicable
# 
# </details>
# 
# ### Pregunta de práctica
# El primer y más barato método de inspección es…
# - A) La tracción
# - B) La radiografía
# - C) La inspección visual
# - D) El ultrasonido
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. VT se hace siempre antes que cualquier otro ensayo.
# 
# </details>

# ## SO5.2 · WPS, PQR y calificación del soldador
# 
# ### Explicado fácil
# En trabajos serios, nadie suelda 'como sabe': se sigue un procedimiento aprobado y el soldador demuestra que puede ejecutarlo.
# 
# ### Desarrollo
# **Papeles que respaldan el trabajo.**
# 
# - **WPS:** dice cómo soldar (proceso, material, posición, parámetros, gas, precalentamiento).
# - **PQR:** registro de las pruebas reales que respaldan el WPS.
# - **WPQ:** calificación del **soldador**: prueba práctica (por ejemplo 3G o 6G), con doblez o radiografía.
# 
# La calificación vale para ciertos procesos, materiales, espesores y posiciones y se mantiene con continuidad en el oficio. Códigos: AWS D1.1, ASME IX, API 1104.
# 
# *Material de estudio:* la calificación oficial la hace un inspector u organismo autorizado.
# 
# ### Fórmulas y reglas
# 
# ```
# WPS (procedimiento)
# PQR (respaldo)
# WPQ (soldador)
# AWS D1.1
# ASME IX
# ```
# 

# ### Otro ejemplo
# 
# ```
# Documento  Quién lo hace            Para qué sirve
# ---------  ---------------------  ----------------------------------
# WPS        Ingeniería/soldadura   Dice cómo soldar
# PQR        Laboratorio/inspector  Respalda el WPS con pruebas
# WPQ        Soldador + inspector   Demuestra que el soldador puede
# Código     AWS, ASME, API         Fija requisitos y aceptación
# ```

# ### Ejercicios
# 1. ¿Qué respalda al WPS con pruebas?
# 2. ¿Qué demuestra la calificación del soldador?
# 3. ¿Qué código cubre estructuras de acero?
# 4. ¿Quién emite la calificación oficial?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El PQR
# 2. Que puede ejecutar el procedimiento en la posición indicada
# 3. AWS D1.1
# 4. Un organismo o inspector autorizado
# 
# </details>
# 
# ### Pregunta de práctica
# El documento que dice cómo debe soldarse una unión es…
# - A) El PQR
# - B) El manual de la máquina
# - C) La factura
# - D) El WPS
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. WPS = especificación del procedimiento de soldadura.
# 
# </details>

# ## SO5.3 · Costos y productividad
# 
# ### Explicado fácil
# Soldar también es un negocio: material, tiempo, gas y energía. Saber costear evita perder plata.
# 
# ### Desarrollo
# **Costear un cordón.**
# 
# Metal depositado por metro: área × longitud × densidad. Con 40 mm² de sección: $40\times1000\times7{,}85\times10^{-6}=0{,}314\ \text{kg}$.
# 
# | Proceso | Eficiencia | Consumible necesario |
# |---|---|---|
# | SMAW | ≈ 60 % | 0,52 kg |
# | FCAW | ≈ 85 % | 0,37 kg |
# | MIG | ≈ 95 % | 0,33 kg |
# 
# **Factor de operador:** tiempo de arco ÷ tiempo total. En trabajo manual es de 20 % a 60 %. Mejorar la preparación, el posicionado y la limpieza rinde más que comprar una máquina nueva.
# 
# **El costo total** suma consumible, gas, mano de obra, electricidad, desgaste y repetición de trabajos con defectos. Un defecto reparado cuesta varias veces lo que costó soldarlo bien.
# 
# #### 💬 Conversación de estudio: «Cotizar la obra»
# 
# **Cliente Roberto:** Necesito 200 metros de cordón. ¿Cuánto cobra?
# 
# **Jefa de taller Silvia:** Depende del proceso. Con electrodo revestido, la eficiencia es de 60 %: por metro gastamos unos 0,52 kg para depositar 0,31. Con MIG, 0,33 kg.
# 
# **Roberto:** Entonces MIG es más barato.
# 
# **Silvia:** El consumible, sí, y es más rápido. Pero en exterior con viento el gas se va y salen poros; ahí conviene alambre tubular autoprotegido o electrodo.
# 
# **Roberto:** ¿Y la mano de obra?
# 
# **Silvia:** Calculo el factor de operador: si mis soldadores sueldan 35 % del tiempo y el resto es preparar y mover piezas, mejoramos con posicionadores y buena preparación.
# 
# **Roberto:** ¿Y la inspección?
# 
# **Silvia:** Incluida: visual a todo, y ensayos adicionales si el plano o el código lo piden. Un cordón con defectos sale más caro que uno bien hecho.
# 
# ### Sintaxis clave
# 
# ```
# kg aporte = kg depositados / eficiencia
# costo = kg·precio + horas·tarifa
# ```
# 


area = 40          # mm² de sección del cordón
L = 1000           # mm
rho = 7.85e-6      # kg/mm³
kg_dep = area*L*rho
print("Metal depositado por metro:", round(kg_dep,3), "kg")
for nombre, ef in [("SMAW",0.60),("FCAW",0.85),("MIG",0.95)]:
    print(nombre, "necesita", round(kg_dep/ef,3), "kg de consumible")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Metal depositado por metro: 0.314 kg
# SMAW necesita 0.523 kg de consumible
# FCAW necesita 0.369 kg de consumible
# MIG necesita 0.331 kg de consumible
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué proceso desperdicia más consumible por colillas?
# 2. ¿Cuál tiene mayor eficiencia de deposición?
# 3. ¿Qué incluye el costo por metro?
# 4. ¿Qué suele ahorrar más que cambiar de máquina?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El electrodo revestido (SMAW)
# 2. MIG
# 3. Material, gas, mano de obra, electricidad y desgaste
# 4. Mejorar el factor de operador
# 
# </details>
# 
# ### Pregunta de práctica
# El factor de operador es…
# - A) El precio del gas
# - B) La velocidad del alambre
# - C) El tiempo de arco entre el tiempo total
# - D) El peso de la máquina
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Mide qué parte del tiempo se está realmente soldando.
# 
# </details>
