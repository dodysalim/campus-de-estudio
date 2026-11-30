#!/usr/bin/env python
# coding: utf-8

# # Tableau
# 
# Interfaz y conceptos, dimensiones y medidas, gráficos, filtros, campos calculados, mapas, parámetros, dashboards, uniones, expresiones LOD, cálculos de tabla, Prep y gobierno.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **TB1**: 1. Qué es Tableau y cómo está organizado; 2. Conectar datos: dimensiones y medidas; 3. Primeros gráficos: barras, líneas y Mostrarme; 4. Filtros, ordenar, grupos y jerarquías
# - **TB2**: 1. Campos calculados y funciones; 2. Gráficos avanzados: mapas, dispersión, doble eje y mapas de calor; 3. Parámetros, conjuntos y acciones; 4. Dashboards y narración con datos (storytelling); 5. Uniones, relaciones y combinación de datos
# - **TB3**: 1. Expresiones LOD: FIXED, INCLUDE y EXCLUDE; 2. Cálculos de tabla: ranking, acumulados y porcentajes; 3. Tableau Prep y calidad de datos; 4. Rendimiento, publicación y gobierno (visión senior)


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


# # Bloque TB1

# ## TB1.1 · Qué es Tableau y cómo está organizado
# 
# ### Explicado fácil
# Tableau es una herramienta para ver tus datos en gráficos interactivos arrastrando y soltando, sin escribir código.
# 
# ### Desarrollo
# **Tableau** es una plataforma de análisis y visualización. Productos: **Desktop** (crear), **Public** (gratuito, todo es público), **Cloud/Server** (publicar y compartir con seguridad), **Prep** (preparar datos) y **Mobile**. En la interfaz se arrastran campos a **Columnas**, **Filas** y **Marcas** (color, tamaño, etiqueta, detalle). Los libros se guardan como `.twb` (solo definición) o `.twbx` (empaquetado con los datos).
# 
# ### Fórmulas y reglas
# 
# ```
# Desktop
# Public
# Cloud/Server
# Prep
# Columnas / Filas / Marcas
# .twbx
# ```
# 

# ### Otro ejemplo
# 
# ```
# Mapa de la pantalla:
# ┌ Datos ┐  Columnas: [Mes]   Filas: [SUM(Ventas)]
# │ Dimensiones │  Marcas: Color · Tamaño · Texto · Detalle
# │ Medidas     │  Filtros: [Año]
# └─────────────┘  Hoja 1 | Dashboard | Historia
# ```

# ### Ejercicios
# 1. ¿Qué es Tableau Public?
# 2. ¿Para qué sirve Tableau Prep?
# 3. ¿Qué es un libro de trabajo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La versión gratuita donde todo se publica de forma pública
# 2. Para preparar y limpiar datos
# 3. El archivo con hojas, dashboards e historias
# 
# </details>
# 
# ### Pregunta de práctica
# En Tableau, los gráficos se crean principalmente…
# - A) Escribiendo código
# - B) Con macros
# - C) Con SQL
# - D) Arrastrando campos a los estantes
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Arrastrar y soltar.
# 
# </details>

# ## TB1.2 · Conectar datos: dimensiones y medidas
# 
# ### Explicado fácil
# Tableau separa tus columnas en dos tipos: las que describen (producto, ciudad) y las que se miden (ventas, cantidad).
# 
# ### Desarrollo
# Tableau se conecta a archivos (Excel, CSV, PDF), bases (SQL Server, PostgreSQL, MySQL, BigQuery, Snowflake) y servicios en la nube. **Conexión en vivo** consulta la fuente en cada acción; **extracto** (`.hyper`) es una copia comprimida y rápida.
# 
# | Tipo | Color | Ejemplos | Uso |
# |---|---|---|---|
# | **Dimensión** | azul | región, producto, fecha | categoriza |
# | **Medida** | verde | ventas, cantidad | se agrega (suma, promedio) |
# 
# Los campos pueden ser **discretos** (etiquetas separadas) o **continuos** (ejes con escala).
# 
# ### Sintaxis clave
# 
# ```
# dimensión (azul)
# medida (verde)
# discreto vs continuo
# vivo vs extracto (.hyper)
# ```
# 


import pandas as pd
df = pd.DataFrame({"Region": ["Sierra", "Costa", "Sierra", "Costa"], "Producto": ["A", "A", "B", "B"], "Ventas": [100, 150, 80, 120]})
print("Dimensiones: Region, Producto   Medida: Ventas")
print("\nArrastrar Region a Filas y Ventas a Columnas →  SUM(Ventas) por Region:\n", df.groupby("Region").Ventas.sum().to_string())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Dimensiones: Region, Producto   Medida: Ventas
# 
# Arrastrar Region a Filas y Ventas a Columnas →  SUM(Ventas) por Region:
#  Region
# Costa     270
# Sierra    180
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un extracto?
# 2. ¿De qué color son las dimensiones?
# 3. ¿Qué determina la agregación en la vista?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una copia comprimida de los datos (.hyper)
# 2. Azul
# 3. Las dimensiones presentes
# 
# </details>
# 
# ### Pregunta de práctica
# Una medida es…
# - A) Un campo numérico que se agrega
# - B) Un texto
# - C) Una fecha
# - D) Un color
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se suma, promedia o cuenta.
# 
# </details>

# ## TB1.3 · Primeros gráficos: barras, líneas y Mostrarme
# 
# ### Explicado fácil
# Arrastras Mes a Columnas y Ventas a Filas, y Tableau dibuja una línea. Así de fácil.
# 
# ### Desarrollo
# Barras: una dimensión y una medida (comparar). Línea: una fecha continua en Columnas (tendencia). Dispersión: dos medidas con dimensión en Detalle (relación). **Mostrarme** (*Show Me*) sugiere el tipo de gráfico según los campos seleccionados. Evita el circular con muchas categorías. Ordena las barras de mayor a menor para facilitar la lectura.
# 
# ### Sintaxis clave
# 
# ```
# barras = comparar
# línea = tendencia
# dispersión = relación
# Mostrarme
# marcas
# ```
# 


import pandas as pd
m = pd.Series({"Ene": 100, "Feb": 120, "Mar": 95, "Abr": 150}, name="Ventas")
print("Línea (Mes continuo × SUM(Ventas)):")
for k, v in m.items(): print(f"{k}  {'#' * (v // 10)} {v}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Línea (Mes continuo × SUM(Ventas)):
# Ene  ########## 100
# Feb  ############ 120
# Mar  ######### 95
# Abr  ############### 150
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace Mostrarme?
# 2. ¿Qué se usa para relación entre dos medidas?
# 3. ¿Para qué sirve la tarjeta Marcas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sugiere gráficos según los campos
# 2. Dispersión
# 3. Para color, tamaño, etiquetas y detalle
# 
# </details>
# 
# ### Pregunta de práctica
# Para una tendencia en el tiempo conviene…
# - A) Un gráfico de líneas
# - B) Un circular
# - C) Una tabla de texto
# - D) Un mapa
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Fechas continuas en Columnas.
# 
# </details>

# ## TB1.4 · Filtros, ordenar, grupos y jerarquías
# 
# ### Explicado fácil
# Mostrar solo lo que importa: un año, una región, los diez mejores.
# 
# ### Desarrollo
# Tipos de filtro: de dimensión (lista), de medida (rango), de fecha, **superiores (Top N)**, de contexto y comodines. Se pueden mostrar al usuario final. **Orden de operaciones** (resumido): filtros de extracto → origen de datos → **contexto** → LOD `FIXED` → filtros de dimensión → filtros de medida → cálculos de tabla. Por eso un Top N se calcula antes de un filtro de dimensión salvo que éste sea de contexto. También: **grupos**, **bins** (intervalos) y **jerarquías** (país → provincia → ciudad).
# 
# #### 💬 Conversación de estudio: «Primer tablero»
# 
# **Analista Brenda:** Arrastro una dimensión, como Región, y una medida, como Ventas, y Tableau propone un gráfico.
# 
# **Colega Ricardo:** ¿Qué diferencia hay entre dimensión y medida?
# 
# **Brenda:** La dimensión categoriza; la medida se agrega. Con filtros, ordenamientos, grupos y jerarquías exploramos los datos.
# 
# ### Sintaxis clave
# 
# ```
# filtros
# contexto
# Top N
# grupos
# bins
# jerarquías
# orden de operaciones
# ```
# 


import pandas as pd
df = pd.DataFrame({"Producto": list("ABCDEF"), "Ventas": [50, 300, 120, 80, 220, 10]})
print("Filtro Top 3 por SUM(Ventas):\n", df.nlargest(3, "Ventas").to_string(index=False))
print("\nContenedores (bins) de 100:", pd.cut(df.Ventas, [0, 100, 200, 300]).value_counts().sort_index().to_dict())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Filtro Top 3 por SUM(Ventas):
#  Producto  Ventas
#        B     300
#        E     220
#        C     120
# 
# Contenedores (bins) de 100: {Interval(0, 100, closed='right'): 3, Interval(100, 200, closed='right'): 1, Interval(200, 300, closed='right'): 2}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un grupo?
# 2. ¿Qué es un contenedor (bin)?
# 3. ¿Qué es una jerarquía?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Combinar miembros de una dimensión
# 2. Un intervalo para agrupar valores numéricos
# 3. Niveles de detalle que se pueden desplegar
# 
# </details>
# 
# ### Pregunta de práctica
# Un filtro Top N muestra…
# - A) Todos
# - B) Los N peores
# - C) Solo texto
# - D) Los N mejores según una medida
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Por ejemplo, Top 10 productos.
# 
# </details>

# # Bloque TB2

# ## TB2.1 · Campos calculados y funciones
# 
# ### Explicado fácil
# Si el dato que necesitas no existe, lo calculas: margen, categorías, edad, años de antigüedad.
# 
# ### Desarrollo
# Un **campo calculado** es una fórmula sobre campos existentes.
# 
# ```
# IF [Utilidad] < 0 THEN "Pérdida" ELSE "Ganancia" END
# SUM([Utilidad]) / SUM([Ventas])               // margen
# DATEDIFF('day', [Fecha pedido], [Fecha envío])
# ZN(SUM([Ventas]))                              // nulos a cero
# ```
# 
# Familias: lógicas (`IF`, `CASE`, `IIF`), numéricas, de texto (`LEFT`, `CONTAINS`), de fecha (`DATEPART`, `DATETRUNC`, `DATEDIFF`) y de agregación. **Error común:** mezclar agregados y no agregados en la misma fórmula.
# 
# ### Sintaxis clave
# 
# ```
# IF … THEN … END
# CASE
# DATEDIFF
# ZN
# SUM([Utilidad])/SUM([Ventas])
# ```
# 


import pandas as pd
df = pd.DataFrame({"Ventas": [100, 200, 50], "Utilidad": [20, 30, -5]})
print("Margen % = SUM([Utilidad]) / SUM([Ventas]) →", round(df.Utilidad.sum() / df.Ventas.sum(), 3))
print("IF [Utilidad] > 0 THEN \"Gana\" ELSE \"Pierde\" END →", ["Gana" if u > 0 else "Pierde" for u in df.Utilidad])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Margen % = SUM([Utilidad]) / SUM([Ventas]) → 0.129
# IF [Utilidad] > 0 THEN "Gana" ELSE "Pierde" END → ['Gana', 'Gana', 'Pierde']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace DATEDIFF?
# 2. ¿Qué error evitar en fórmulas?
# 3. ¿Cómo se crea un campo calculado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Calcula la diferencia entre dos fechas
# 2. Mezclar agregado y no agregado
# 3. Clic derecho en el panel de datos > Crear campo calculado
# 
# </details>
# 
# ### Pregunta de práctica
# ZN([campo]) convierte…
# - A) Nulos en cero
# - B) Texto en número
# - C) Fechas en texto
# - D) Ceros en nulos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Útil antes de sumar con nulos.
# 
# </details>

# ## TB2.2 · Gráficos avanzados: mapas, dispersión, doble eje y mapas de calor
# 
# ### Explicado fácil
# Cuando una barra no alcanza: mapas por provincia, burbujas, comparaciones entre dos medidas.
# 
# ### Desarrollo
# **Mapas:** los campos geográficos se detectan con un globo; hay mapas de símbolos y coropléticos (coloreados). **Dispersión** con dimensión en Detalle. **Doble eje** y gráficos combinados (barras + línea, con el eje sincronizado si comparten unidad). **Mapas de calor** (dos dimensiones, color por medida) y **líneas de referencia** (promedio, meta) dan contexto. Cada gráfico debe responder una pregunta concreta.
# 
# ### Sintaxis clave
# 
# ```
# mapa coroplético
# dispersión
# doble eje
# mapa de calor
# línea de referencia
# ```
# 


import pandas as pd, numpy as np
rng = np.random.default_rng(1)
df = pd.DataFrame({"Ventas": rng.integers(50, 500, 8)}); df["Utilidad"] = (df.Ventas * rng.uniform(.05, .3, 8)).round(0)
print("Correlación Ventas–Utilidad (dispersión):", round(df.Ventas.corr(df.Utilidad), 2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Correlación Ventas–Utilidad (dispersión): 0.91
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve el doble eje?
# 2. ¿Qué es una línea de referencia?
# 3. ¿Qué muestra un mapa de calor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para combinar dos medidas con escalas distintas
# 2. Una línea que marca un valor, como una meta
# 3. Valores como intensidad de color
# 
# </details>
# 
# ### Pregunta de práctica
# Un mapa coloreado por valores se llama…
# - A) Coroplético
# - B) Circular
# - C) De caja
# - D) De bala
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El color representa la medida por región.
# 
# </details>

# ## TB2.3 · Parámetros, conjuntos y acciones
# 
# ### Explicado fácil
# Dale al usuario controles: un deslizador para elegir la meta o un menú para cambiar la medida.
# 
# ### Desarrollo
# - **Parámetros:** valores que el usuario cambia (número, texto, fecha, lista) y se usan en cálculos, filtros o referencias (una meta, un Top N).
# - **Conjuntos (sets):** subconjuntos definidos por condición (clientes con ventas > 10 000).
# - **Acciones:** filtro, resaltado o URL al hacer clic.
# 
# ```
# CASE [Parámetro métrica]
# WHEN "Ventas" THEN SUM([Ventas])
# WHEN "Utilidad" THEN SUM([Utilidad])
# END
# ```
# 
# ### Sintaxis clave
# 
# ```
# parámetro
# conjunto
# acción de filtro
# CASE [Parámetro]
# ```
# 


meta = 120                                     # parámetro [Meta]
ventas = {"Ene": 100, "Feb": 130, "Mar": 90}
print("IF SUM([Ventas]) >= [Meta] THEN \"Cumple\" ELSE \"No\" END")
for m, v in ventas.items(): print(m, v, "→", "Cumple" if v >= meta else "No")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# IF SUM([Ventas]) >= [Meta] THEN "Cumple" ELSE "No" END
# Ene 100 → No
# Feb 130 → Cumple
# Mar 90 → No
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un conjunto?
# 2. ¿Qué es una acción de filtro?
# 3. ¿Dónde se usa CASE con parámetro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un subconjunto de datos definido por una condición
# 2. Hacer clic en una hoja para filtrar otras
# 3. Para conmutar la medida mostrada
# 
# </details>
# 
# ### Pregunta de práctica
# Un parámetro permite…
# - A) Cambiar la base
# - B) Que el usuario cambie un valor usado en cálculos
# - C) Guardar
# - D) Solo ver datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Control interactivo.
# 
# </details>

# ## TB2.4 · Dashboards y narración con datos (storytelling)
# 
# ### Explicado fácil
# Un dashboard junta varios gráficos en una pantalla que responde una pregunta de negocio.
# 
# ### Desarrollo
# Un **dashboard** combina hojas, filtros, leyendas, texto e imágenes. Pasos: definir objetivo y público → hacer un boceto → elegir 3–6 indicadores clave → **KPIs arriba, detalle abajo** → usar **contenedores** horizontales y verticales para alinear → añadir acciones de filtro entre hojas → probar en distintos tamaños. Con **Story Points** se arma una narración paso a paso. Los títulos deben decir la conclusión, no solo el nombre del gráfico.
# 
# ### Fórmulas y reglas
# 
# ```
# dashboard
# KPI
# contenedores
# acciones
# Story Points
# títulos con conclusión
# ```
# 

# ### Otro ejemplo
# 
# ```
# Boceto de tablero de ventas:
# ┌───────────────────────────────┐
# │ KPI: Ventas | Margen | Meta   │
# ├───────────────┬───────────────┤
# │ Línea: tendencia mensual      │
# ├───────────────┼───────────────┤
# │ Barras: por región │ Mapa     │
# └───────────────┴───────────────┘
# Filtros: año, producto (a la izquierda)
# ```

# ### Ejercicios
# 1. ¿Para qué sirven los contenedores?
# 2. ¿Qué son las Story Points?
# 3. ¿Qué poner arriba?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para alinear y organizar elementos
# 2. Una secuencia de vistas para contar una historia
# 3. Los KPI más importantes
# 
# </details>
# 
# ### Pregunta de práctica
# Un buen dashboard debe…
# - A) Usar muchos colores
# - B) Responder una pregunta con pocos gráficos claros
# - C) No tener títulos
# - D) Incluir todos los gráficos posibles
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Menos es más.
# 
# </details>

# ## TB2.5 · Uniones, relaciones y combinación de datos
# 
# ### Explicado fácil
# Cuando los datos están en varias tablas (ventas, clientes, productos) hay que conectarlas.
# 
# ### Desarrollo
# **Relaciones** (modelo lógico, desde 2020.2): conectan tablas por campos comunes sin fusionarlas; Tableau elige el tipo de unión según lo que se use y evita duplicar filas. **Uniones (joins):** interna, izquierda, derecha y externa completa; **union** apila filas de tablas con la misma estructura; **blending** combina orígenes distintos en la vista. **Cuidado con la granularidad:** unir una tabla de pedidos con una de líneas de pedido duplica los importes del pedido si no se maneja bien.
# 
# #### 💬 Conversación de estudio: «Tableau intermedio»
# 
# **Analista Julia:** Con campos calculados creo métricas nuevas, como margen = ventas − costo.
# 
# **Colega Mateo:** ¿Y para que el usuario elija?
# 
# **Julia:** Parámetros. Y las acciones conectan gráficos: al hacer clic en una región se filtra todo el dashboard.
# 
# ### Sintaxis clave
# 
# ```
# relaciones
# join (interna/izq/der/completa)
# union
# blending
# granularidad
# ```
# 


import pandas as pd
ventas = pd.DataFrame({"id": [1, 1, 2, 4], "monto": [100, 50, 80, 30]})
clientes = pd.DataFrame({"id": [1, 2, 3], "nombre": ["Ana", "Luis", "Eva"]})
print("Unión izquierda (ventas ⟕ clientes):\n", ventas.merge(clientes, on="id", how="left").to_string(index=False))
print("\nUnión interna:\n", ventas.merge(clientes, on="id").to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Unión izquierda (ventas ⟕ clientes):
#   id  monto nombre
#   1    100    Ana
#   1     50    Ana
#   2     80   Luis
#   4     30    NaN
# 
# Unión interna:
#   id  monto nombre
#   1    100    Ana
#   1     50    Ana
#   2     80   Luis
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es granularidad?
# 2. ¿Qué hace una unión izquierda?
# 3. ¿Qué es blending?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Qué representa cada fila
# 2. Conserva todas las filas de la tabla izquierda
# 3. Combinar hojas de orígenes distintos por campos comunes
# 
# </details>
# 
# ### Pregunta de práctica
# Un union (unión de filas) sirve para…
# - A) Filtrar
# - B) Apilar tablas con las mismas columnas
# - C) Dibujar
# - D) Unir por una clave
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Por ejemplo, un archivo por mes.
# 
# </details>

# # Bloque TB3

# ## TB3.1 · Expresiones LOD: FIXED, INCLUDE y EXCLUDE
# 
# ### Explicado fácil
# A veces quieres un cálculo a un nivel distinto del que muestra la vista: «las ventas totales del cliente», aunque el gráfico esté por producto.
# 
# ### Desarrollo
# Las expresiones **LOD** (nivel de detalle) calculan a un nivel independiente de la vista:
# 
# ```
# {FIXED [Cliente] : SUM([Ventas])}          // por cliente, sin importar la vista
# {FIXED [Cliente] : MIN([Fecha pedido])}    // primera compra
# {INCLUDE [Producto] : AVG([Ventas])}       // añade una dimensión
# {EXCLUDE [Región] : SUM([Ventas])}         // quita una dimensión
# SUM([Ventas]) / SUM({FIXED : SUM([Ventas])})   // % del total
# ```
# 
# ### Sintaxis clave
# 
# ```
# {FIXED [dim] : SUM()}
# {INCLUDE}
# {EXCLUDE}
# primera compra
# % del total
# ```
# 


import pandas as pd
df = pd.DataFrame({"Cliente": ["Ana", "Ana", "Luis", "Luis", "Luis"], "Producto": ["A", "B", "A", "B", "B"], "Ventas": [100, 50, 80, 20, 30], "Fecha": pd.to_datetime(["2026-01-05", "2026-02-10", "2026-01-20", "2026-03-01", "2026-03-15"])})
df["Ventas_cliente"] = df.groupby("Cliente").Ventas.transform("sum")      # {FIXED [Cliente] : SUM([Ventas])}
df["Primera_compra"] = df.groupby("Cliente").Fecha.transform("min")     # {FIXED [Cliente] : MIN([Fecha])}
df["% del cliente"] = (df.Ventas / df.Ventas_cliente * 100).round(1)
print(df[["Cliente", "Producto", "Ventas", "Ventas_cliente", "Primera_compra", "% del cliente"]].to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Cliente Producto  Ventas  Ventas_cliente Primera_compra  % del cliente
#     Ana        A     100             150     2026-01-05           66.7
#     Ana        B      50             150     2026-01-05           33.3
#    Luis        A      80             130     2026-01-20           61.5
#    Luis        B      20             130     2026-01-20           15.4
#    Luis        B      30             130     2026-01-20           23.1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace INCLUDE?
# 2. ¿Qué hace EXCLUDE?
# 3. ¿Para qué sirve MIN con FIXED?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Añade una dimensión al nivel de cálculo
# 2. Quita una dimensión del nivel de cálculo
# 3. Para hallar la primera fecha por cliente
# 
# </details>
# 
# ### Pregunta de práctica
# {FIXED [Cliente] : SUM([Ventas])} calcula…
# - A) El máximo
# - B) Ventas solo del gráfico
# - C) Ventas por cliente sin importar la vista
# - D) El promedio
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Nivel fijo.
# 
# </details>

# ## TB3.2 · Cálculos de tabla: ranking, acumulados y porcentajes
# 
# ### Explicado fácil
# Calculan sobre los resultados que ya se ven en la tabla: el ranking, el acumulado del año, la diferencia con el mes anterior.
# 
# ### Desarrollo
# Los **cálculos de tabla** se aplican a la vista **después** de agregar: `RANK()`, `RUNNING_SUM()`, `WINDOW_AVG()`, `LOOKUP(SUM([Ventas]), -1)` (valor anterior), `TOTAL()`, diferencia y % de diferencia. Hay que definir la **dirección y el nivel** de cálculo (a lo largo de la tabla, por panel, etc.). Con ellos se hacen rankings, acumulados, promedios móviles y variaciones; el análisis de pronóstico agrega una proyección con intervalo de confianza.
# 
# ### Sintaxis clave
# 
# ```
# RANK()
# RUNNING_SUM()
# WINDOW_AVG()
# LOOKUP(-1)
# % de total
# pronóstico
# ```
# 


import pandas as pd
s = pd.DataFrame({"Mes": ["Ene", "Feb", "Mar", "Abr"], "Ventas": [100, 120, 90, 150]})
s["Acumulado (RUNNING_SUM)"] = s.Ventas.cumsum()
s["Anterior (LOOKUP -1)"] = s.Ventas.shift(1)
s["% cambio"] = ((s.Ventas / s.Ventas.shift(1) - 1) * 100).round(1)
s["Media móvil 3"] = s.Ventas.rolling(3).mean().round(1)
s["Ranking"] = s.Ventas.rank(ascending=False).astype(int)
print(s.to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Mes  Ventas  Acumulado (RUNNING_SUM)  Anterior (LOOKUP -1)  % cambio  Media móvil 3  Ranking
# Ene     100                      100                   NaN       NaN            NaN        3
# Feb     120                      220                 100.0      20.0            NaN        2
# Mar      90                      310                 120.0     -25.0          103.3        4
# Abr     150                      460                  90.0      66.7          120.0        1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay con LOD?
# 2. ¿Qué hace LOOKUP(-1)?
# 3. ¿Qué es un pronóstico en Tableau?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Los cálculos de tabla operan sobre la vista ya agregada
# 2. Trae el valor de la fila anterior
# 3. Una proyección con suavizamiento exponencial
# 
# </details>
# 
# ### Pregunta de práctica
# RUNNING_SUM calcula…
# - A) Un texto
# - B) El máximo
# - C) Un acumulado
# - D) El promedio
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Suma acumulada a lo largo de la tabla.
# 
# </details>

# ## TB3.3 · Tableau Prep y calidad de datos
# 
# ### Explicado fácil
# Antes de graficar, hay que limpiar. Prep lo hace de forma visual con un flujo de pasos.
# 
# ### Desarrollo
# **Tableau Prep** organiza el trabajo como un **flujo**: entrada → limpiar → agregar/unir/pivotar → salida (extracto `.hyper`, CSV o base de datos). Limpieza: quitar espacios, agrupar valores similares, cambiar tipos, dividir campos, filtrar nulos y errores. Revisa perfiles de calidad (valores únicos, nulos) y programa el flujo con **Prep Conductor** para que se ejecute solo.
# 
# ### Sintaxis clave
# 
# ```
# flujo
# limpiar
# unir
# pivotar
# salida
# Prep Conductor
# ```
# 


import pandas as pd
d = pd.DataFrame({"Ciudad": ["Quito ", "quito", "QUITO", "Cuenca", None], "Ventas": [10, 20, 5, 7, 3]})
d["Ciudad"] = d.Ciudad.str.strip().str.title()                # paso: limpiar y agrupar valores
print("Después del paso de limpieza:\n", d.groupby("Ciudad", dropna=False).Ventas.sum().to_string())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Después del paso de limpieza:
#  Ciudad
# Cuenca     7
# Quito     35
# NaN        3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un flujo?
# 2. ¿Qué es pivotar?
# 3. ¿Qué automatiza Prep Conductor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La secuencia visual de pasos de preparación
# 2. Convertir columnas en filas
# 3. La ejecución programada de flujos
# 
# </details>
# 
# ### Pregunta de práctica
# Tableau Prep sirve para…
# - A) Crear dashboards
# - B) Enviar correos
# - C) Hacer mapas
# - D) Preparar y limpiar datos en un flujo visual
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Antes de visualizar.
# 
# </details>

# ## TB3.4 · Rendimiento, publicación y gobierno (visión senior)
# 
# ### Explicado fácil
# Un tablero lento no se usa. Un senior lo diseña rápido, seguro y mantenible.
# 
# ### Desarrollo
# **Rendimiento:** usar extractos y agregarlos, filtrar en el origen, limitar las marcas, evitar demasiados filtros y hojas por dashboard, preferir cálculos numéricos a los de texto, cuidar los LOD y cálculos de tabla costosos. Diagnóstico: **Grabador de rendimiento**. **Gobierno:** orígenes de datos certificados, permisos por proyecto, **seguridad a nivel de fila**, programación de actualizaciones y, para analítica avanzada, integración con Python (**TabPy**).
# 
# #### 💬 Conversación de estudio: «Tableau senior»
# 
# **Analista Mateo:** Las expresiones LOD, como FIXED, calculan a un nivel distinto al de la vista, por ejemplo la venta total por cliente.
# 
# **Colega Julia:** ¿Y rankings?
# 
# **Mateo:** Con cálculos de tabla: rank, acumulados y porcentaje del total. Y antes de publicar reviso el rendimiento y la calidad de los datos.
# 
# ### Fórmulas y reglas
# 
# ```
# extracto
# grabador de rendimiento
# seguridad por fila
# orígenes certificados
# TabPy
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de rendimiento:
# • Extracto agregado en lugar de conexión en vivo grande
# • ≤ 3–5 hojas pesadas por dashboard
# • Filtros de contexto con propósito
# • Campos numéricos y booleanos, no cadenas, en cálculos
# • Probar con el Grabador de rendimiento
# • Publicar origen de datos certificado y compartirlo
# ```

# ### Ejercicios
# 1. ¿Para qué sirve la seguridad a nivel de fila?
# 2. ¿Qué es un origen de datos certificado?
# 3. ¿Qué herramienta mide el rendimiento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que cada usuario vea solo sus datos
# 2. Un origen aprobado y confiable para toda la organización
# 3. El Grabador de rendimiento
# 
# </details>
# 
# ### Pregunta de práctica
# Para acelerar un dashboard lento conviene…
# - A) Usar solo texto
# - B) Usar extractos y reducir marcas y filtros
# - C) Quitar la seguridad
# - D) Añadir más gráficos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Menos datos y menos complejidad.
# 
# </details>
