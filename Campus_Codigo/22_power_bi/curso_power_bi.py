#!/usr/bin/env python
# coding: utf-8

# # Power BI
# 
# Power Query, modelado, DAX, visualización y publicación para crear tableros de negocio. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **PB1**: 1. Qué es Power BI y cómo se organiza; 2. Obtener datos y Power Query; 3. Limpiar y transformar datos; 4. Combinar consultas: anexar y fusionar
# - **PB2**: 1. Modelo de datos y esquema en estrella; 2. Tabla de fechas y jerarquías; 3. Medidas DAX: SUM, COUNT y DIVIDE; 4. CALCULATE y el contexto de filtro; 5. Inteligencia de tiempo; 6. Más DAX: SWITCH, IF, rankings y valores aleatorios
# - **PB3**: 1. Elegir la visualización correcta; 2. Diseño de un buen informe; 3. Publicar, compartir y actualizar en Power BI Service; 4. Seguridad a nivel de fila (RLS); 5. Buenas prácticas y rendimiento; 6. Proyecto: tablero de ventas
# - **PB4**: 1. Modelo estrella y relaciones; 2. DAX: contexto de filtro y CALCULATE; 3. Inteligencia de tiempo; 4. Power Query M; 5. Rendimiento y buenas prácticas del modelo
# - **PB5**: 1. Seguridad a nivel de fila (RLS); 2. Servicio de Power BI: espacios, actualización y gateways; 3. Microsoft Fabric, Lakehouse y Direct Lake; 4. Diseño de informes y narración con datos; 5. Gobierno, DevOps y herramientas externas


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


# # Bloque PB1

# ## PB1.1 · Qué es Power BI y cómo se organiza
# 
# ### Explicado fácil
# Power BI es la herramienta de Microsoft para convertir hojas llenas de números en tableros que se entienden de un vistazo: ventas por mes, productos más vendidos, metas cumplidas. Es como pasar de leer un recibo larguísimo a mirar el tablero de un auto: velocidad, gasolina y alertas a simple vista.
# 
# ### Desarrollo
# Power BI tiene tres piezas: **Desktop** (programa gratuito de Windows donde se construyen modelos e informes), **Service** (la nube donde se publican, comparten y actualizan) y **Mobile** (para consultar en el celular).
# 
# El flujo de trabajo es siempre el mismo:
# 
# 1. **Obtener** datos → 2. **Transformar** (Power Query) → 3. **Modelar** (relaciones y medidas DAX) → 4. **Visualizar** → 5. **Publicar**.
# 
# La clave para aprender bien es respetar este orden: un informe bonito sobre datos sucios o un modelo mal armado produce números equivocados.
# 
# ### Fórmulas y reglas
# 
# ```
# Desktop (construir) → Service (compartir) → Mobile (consultar)
# Obtener datos → Transformar → Modelar → Visualizar → Publicar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Flujo de trabajo en Power BI:
# 1. Obtener datos (Excel, CSV, SQL, web…)
# 2. Transformar y limpiar con Power Query
# 3. Modelar: relaciones y medidas en DAX
# 4. Visualizar: gráficos, tarjetas, segmentaciones
# 5. Publicar al Service y compartir
# ```

# ### Ejercicios
# 1. ¿Para qué sirve Power BI Service?
# 2. ¿Cuáles son las tres vistas de Desktop?
# 3. ¿Qué lenguaje se usa para las medidas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para publicar, compartir y actualizar informes en la nube
# 2. Informe, Datos y Modelo
# 3. DAX
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde se construyen los informes de Power BI?
# - A) Excel
# - B) Power BI Desktop
# - C) Power BI Service solamente
# - D) Power BI Mobile
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Desktop es la herramienta de creación.
# 
# </details>

# ## PB1.2 · Obtener datos y Power Query
# 
# ### Explicado fácil
# Power Query es el taller de limpieza: recibes datos sucios (títulos repetidos, fechas como texto, filas vacías) y los dejas ordenados con unos clics. Lo mejor: cada paso queda grabado, y cuando lleguen datos nuevos todo se repite solo.
# 
# ### Desarrollo
# En *Inicio → Obtener datos* se conectan Excel, CSV, carpetas, bases SQL, web y servicios en la nube. *Transformar datos* abre el **Editor de Power Query**: cada acción queda registrada como un **paso aplicado** (panel derecho) y se escribe en el lenguaje **M**; así el proceso es repetible al actualizar.
# 
# | Modo | Qué hace | Cuándo |
# |---|---|---|
# | **Importar** | Copia los datos al modelo | Por defecto; el más rápido |
# | **DirectQuery** | Consulta la fuente en vivo | Datos enormes o en tiempo real |
# 
# **Consejo:** al conectar un archivo, revisa primero la vista previa y que la primera fila sea realmente el encabezado.
# 
# ### Sintaxis clave
# 
# ```
# Obtener datos → Transformar datos
# pasos aplicados
# lenguaje M
# Importar vs DirectQuery
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# let
#     Origen = Csv.Document(File.Contents("C:\datos\ventas.csv"), [Delimiter=",", Encoding=65001]),
#     Encabezados = Table.PromoteHeaders(Origen, [PromoteAllScalars=true]),
#     Tipos = Table.TransformColumnTypes(Encabezados, {{"Fecha", type date}, {"Cantidad", Int64.Type}, {"Precio", type number}})
# in
#     Tipos
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# El resultado es una tabla con la fila de encabezados correcta y las columnas Fecha, Cantidad y Precio con su tipo de dato.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre Importar y DirectQuery?
# 2. ¿En qué lenguaje se escriben los pasos de Power Query?
# 3. ¿Qué ventaja tienen los pasos aplicados?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Importar copia los datos; DirectQuery consulta la fuente en vivo
# 2. M
# 3. Se repiten automáticamente al actualizar los datos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde se registra cada transformación en Power Query?
# - A) En la barra de fórmulas únicamente
# - B) En el modelo
# - C) En DAX
# - D) En los pasos aplicados
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Cada acción queda como un paso aplicado.
# 
# </details>

# ## PB1.3 · Limpiar y transformar datos
# 
# ### Explicado fácil
# Los datos casi siempre llegan sucios. Limpiarlos es como lavar y pelar las verduras antes de cocinar: sin eso, el plato sale mal. Estas son las tareas de limpieza más comunes.
# 
# ### Desarrollo
# Transformaciones habituales: quitar duplicados, quitar filas vacías o con errores, **cambiar el tipo de dato** (el paso más importante: un número leído como texto no se puede sumar), reemplazar valores, dividir una columna por delimitador, combinar columnas, **rellenar hacia abajo** (*Fill Down*), **anular dinamización** (*Unpivot*) y crear **columnas condicionales**.
# 
# *Ejemplo de Unpivot:* una tabla con columnas `Ene, Feb, Mar` se convierte en tres columnas `Producto, Mes, Valor`: formato «largo» que Power BI sabe agrupar.
# 
# **Error común:** limpiar a mano en Excel y no en Power Query; al llegar datos nuevos hay que repetir todo.
# 
# ### Sintaxis clave
# 
# ```
# Quitar duplicados
# Cambiar tipo
# Reemplazar valores
# Dividir columna
# Unpivot
# Columna condicional
# Fill Down
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# let
#     Origen = Excel.CurrentWorkbook(){[Name="Ventas"]}[Content],
#     SinDuplicados = Table.Distinct(Origen),
#     SinVacios = Table.SelectRows(SinDuplicados, each [Cantidad] <> null),
#     Total = Table.AddColumn(SinVacios, "Total", each [Cantidad] * [Precio], type number),
#     Texto = Table.TransformColumns(Total, {{"Producto", Text.Proper, type text}})
# in
#     Texto
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Producto  | Cantidad | Precio | Total
# Laptop    | 1        | 800    | 800
# Mouse     | 2        | 15     | 30
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve Fill Down?
# 2. ¿Qué es una columna condicional?
# 3. ¿Dónde conviene limpiar los datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para rellenar celdas vacías con el valor de arriba
# 2. Una columna cuyo valor depende de condiciones
# 3. En Power Query, antes de modelar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué transformación convierte columnas de meses en filas?
# - A) Pivot
# - B) Merge
# - C) Append
# - D) Unpivot (anular dinamización)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Unpivot pasa de formato ancho a formato largo.
# 
# </details>

# ## PB1.4 · Combinar consultas: anexar y fusionar
# 
# ### Explicado fácil
# Anexar es apilar tablas una encima de otra, como juntar las listas de ventas de enero, febrero y marzo en una sola. Fusionar es unir tablas lado a lado usando una columna en común, como buscar con BUSCARV, pero mucho más potente.
# 
# ### Desarrollo
# - **Anexar** (*Append*) apila **filas** de tablas con la misma estructura. Ideal para 12 archivos mensuales: suele resolverse con *Obtener datos → Carpeta*.
# - **Fusionar** (*Merge*) une **columnas** de dos tablas mediante una clave común. Tipos de unión:
# 
# | Unión | Resultado |
# |---|---|
# | Interna | Solo filas con pareja en ambas |
# | Izquierda externa | Todas las de la izquierda + coincidencias |
# | Derecha externa | Todas las de la derecha + coincidencias |
# | Completa | Todas de ambas |
# | Anti izquierda | Las de la izquierda **sin** pareja |
# 
# Después de fusionar se expande la columna para elegir qué campos traer. La *anti* es útil para encontrar clientes sin ventas.
# 
# #### 💬 Conversación de estudio: «Cargar y limpiar»
# 
# **Analista Sara:** En Power Query obtengo datos de Excel, de una base o de una carpeta de archivos.
# 
# **Jefe Mauricio:** ¿Qué limpias?
# 
# **Sara:** Quito duplicados, corrijo tipos de datos y renombro columnas. Si dos tablas tienen la misma estructura, las anexo; si comparten una clave, las fusiono.
# 
# **Mauricio:** ¿Y cada mes?
# 
# **Sara:** Los pasos se guardan y se repiten con actualizar.
# 
# ### Sintaxis clave
# 
# ```
# Anexar = apilar filas
# Fusionar = unir columnas por clave
# tipos de unión: interna, izquierda, derecha, completa, anti
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# let
#     Enero = Excel.CurrentWorkbook(){[Name="VentasEnero"]}[Content],
#     Febrero = Excel.CurrentWorkbook(){[Name="VentasFebrero"]}[Content],
#     Todo = Table.Combine({Enero, Febrero}),
#     Productos = Excel.CurrentWorkbook(){[Name="Productos"]}[Content],
#     Unido = Table.NestedJoin(Todo, {"ProductoID"}, Productos, {"ProductoID"}, "Producto", JoinKind.LeftOuter),
#     Expandido = Table.ExpandTableColumn(Unido, "Producto", {"Nombre", "Categoria"})
# in
#     Expandido
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Una sola tabla con las ventas de enero y febrero y las columnas Nombre y Categoria del producto.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una unión izquierda externa?
# 2. ¿Para qué sirve Fusionar?
# 3. ¿Cómo combinas 12 archivos mensuales?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Conserva todas las filas de la primera tabla y trae las coincidencias de la segunda
# 2. Para traer columnas de otra tabla usando una clave
# 3. Con una carpeta y 'Combinar archivos', o anexando
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué opción apila las filas de varias tablas iguales?
# - A) Anexar
# - B) Fusionar
# - C) Dividir
# - D) Pivotar
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Anexar combina filas; fusionar combina columnas.
# 
# </details>

# # Bloque PB2

# ## PB2.1 · Modelo de datos y esquema en estrella
# 
# ### Explicado fácil
# Un buen modelo es como un sistema de archivos bien organizado: una tabla central con lo que pasó (las ventas) rodeada de tablas pequeñas con los detalles (productos, clientes, fechas). Se parece a una estrella.
# 
# ### Desarrollo
# En el **esquema en estrella** hay una **tabla de hechos** (eventos medibles: ventas, pedidos; muchas filas) y varias **dimensiones** (descripciones: producto, cliente, fecha, región; pocas filas). La relación conecta la clave de la dimensión (lado **uno**) con la de la tabla de hechos (lado **muchos**), y el filtro viaja de la dimensión hacia los hechos.
# 
# ```
# Producto ─┐
# Cliente ──┼─▶ Ventas (hechos)
# Fecha ────┘
# ```
# 
# Un buen modelo estrella es más rápido, más fácil de entender y evita resultados duplicados. No lo reemplaces por una sola tabla gigante.
# 
# ### Sintaxis clave
# 
# ```
# Hechos (ventas)
# Dimensiones (producto, cliente, fecha)
# relación uno a varios
# filtro de dimensión a hechos
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Dimensión Productos (1) ──┐
# Dimensión Clientes  (1) ──┼──► Hechos Ventas (*)
# Dimensión Fechas    (1) ──┘
# 
# Cada flecha: clave de la dimensión → columna de la tabla de hechos
# ```

# ### Ejercicios
# 1. ¿Qué cardinalidad es típica entre dimensión y hechos?
# 2. ¿Por qué evitar una sola tabla gigante?
# 3. ¿Qué es una dimensión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno a varios
# 2. Porque es lenta, repite datos y complica DAX
# 3. Una tabla descriptiva que permite filtrar y agrupar los hechos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tabla contiene los eventos medibles en un esquema en estrella?
# - A) Tabla de hechos
# - B) Dimensión
# - C) Tabla puente
# - D) Calendario
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La tabla de hechos guarda las transacciones.
# 
# </details>

# ## PB2.2 · Tabla de fechas y jerarquías
# 
# ### Explicado fácil
# Para analizar por mes, trimestre o año necesitas un calendario completo, sin días faltantes. Es como el calendario de la pared: cada día tiene su casilla, aunque ese día no se haya vendido nada.
# 
# ### Desarrollo
# Una **tabla de fechas** tiene **una fila por día**, sin huecos, y se marca como tabla de fechas. Se crea con DAX o en Power Query.
# 
# ```dax
# Calendario =
# ADDCOLUMNS(
#     CALENDAR(DATE(2023,1,1), DATE(2025,12,31)),
#     "Año", YEAR([Date]),
#     "MesNum", MONTH([Date]),
#     "Mes", FORMAT([Date], "MMMM")
# )
# ```
# 
# Incluye Año, Trimestre, Mes (número y nombre) y día de la semana; ordena el nombre del mes por su número. Se relaciona con la fecha de la tabla de hechos. **Sin ella, la inteligencia de tiempo no funciona.**
# 
# ### Sintaxis clave
# 
# ```
# CALENDAR(inicio, fin)
# CALENDARAUTO()
# YEAR()
# MONTH()
# FORMAT(fecha, "MMMM")
# marcar como tabla de fechas
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Calendario =
# ADDCOLUMNS(
#     CALENDAR(DATE(2026, 1, 1), DATE(2026, 12, 31)),
#     "Año", YEAR([Date]),
#     "MesNum", MONTH([Date]),
#     "Mes", FORMAT([Date], "MMMM"),
#     "Trimestre", "T" & QUARTER([Date])
# )
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Date       | Año  | MesNum | Mes     | Trimestre
# 01/01/2026 | 2026 | 1      | enero   | T1
# 02/01/2026 | 2026 | 1      | enero   | T1
# …
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Por qué no puede tener huecos la tabla de fechas?
# 2. ¿Qué es una jerarquía?
# 3. ¿Con qué columna se relaciona?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Porque la inteligencia de tiempo necesita días continuos
# 2. Niveles que permiten explorar de un total al detalle (año → mes → día)
# 3. Con la fecha de la tabla de hechos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función DAX crea una tabla con todas las fechas de un rango?
# - A) TODAY()
# - B) CALENDAR()
# - C) DATEDIFF()
# - D) DATE()
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. CALENDAR genera un día por fila.
# 
# </details>

# ## PB2.3 · Medidas DAX: SUM, COUNT y DIVIDE
# 
# ### Explicado fácil
# Una medida es una fórmula que se recalcula según lo que mires: si filtras por Quito, suma solo Quito; si eliges marzo, suma marzo. Es como una calculadora inteligente que se adapta al filtro.
# 
# ### Desarrollo
# **DAX** es el lenguaje de fórmulas de Power BI. Una **columna calculada** se calcula fila por fila al cargar y ocupa memoria; una **medida** se calcula al momento según el contexto del visual. Para totales, usa medidas.
# 
# ```dax
# Ingresos = SUM(Ventas[Monto])
# Pedidos = DISTINCTCOUNT(Ventas[IdPedido])
# Ingresos2 = SUMX(Ventas, Ventas[Cantidad] * Ventas[Precio])
# Ticket = DIVIDE([Ingresos], [Pedidos])
# ```
# 
# `DIVIDE` evita el error de división entre cero. Si $\text{Ingresos}=1000$ y $\text{Pedidos}=40$, entonces el ticket promedio es $1000/40=25$.
# 
# ### Sintaxis clave
# 
# ```
# Medida = SUM(Tabla[Col])
# COUNTROWS(Tabla)
# DISTINCTCOUNT()
# SUMX(Tabla, [a] * [b])
# DIVIDE(a, b)
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ingresos = SUMX(Ventas, Ventas[Cantidad] * Ventas[Precio])
# Pedidos = COUNTROWS(Ventas)
# Ticket Promedio = DIVIDE([Ingresos], [Pedidos])
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Con los datos del ejemplo de este libro (7 pedidos):
# Ingresos = 1985
# Pedidos = 7
# Ticket Promedio = 283,57
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuál es la diferencia entre medida y columna calculada?
# 2. ¿Para qué sirve SUMX?
# 3. ¿Qué cuenta DISTINCTCOUNT?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La medida se calcula según el contexto en el momento; la columna se calcula por fila y se almacena
# 2. Para calcular una expresión fila a fila y luego sumar
# 3. Los valores distintos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función divide sin dar error si el denominador es 0?
# - A) SAFEDIV
# - B) / siempre
# - C) IFERROR only
# - D) DIVIDE
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. DIVIDE devuelve vacío (o un valor alterno) ante división por cero.
# 
# </details>

# ## PB2.4 · CALCULATE y el contexto de filtro
# 
# ### Explicado fácil
# CALCULATE es la función más importante de DAX: te permite cambiar los filtros de una medida. Es como decir 'dame las ventas, pero solo de la categoría Tecnología, sin importar qué filtro haya puesto el usuario'.
# 
# ### Desarrollo
# El **contexto de filtro** es el conjunto de filtros activos en un visual (fila, columna, segmentación, filtro de página). `CALCULATE(expresión, filtros…)` evalúa la expresión **modificando ese contexto**.
# 
# ```dax
# Ventas Tecnología = CALCULATE([Ingresos], Productos[Categoria] = "Tecnología")
# Ingresos Total = CALCULATE([Ingresos], REMOVEFILTERS(Productos))
# % del Total = DIVIDE([Ingresos], [Ingresos Total])
# ```
# 
# `ALL`, `REMOVEFILTERS` y `ALLEXCEPT` quitan filtros; `FILTER` recorre una tabla con una condición. Es **la** función más importante de DAX: domínala antes de pasar a lo avanzado.
# 
# ### Sintaxis clave
# 
# ```
# CALCULATE([Medida], Tabla[Col] = valor)
# ALL(Tabla)
# REMOVEFILTERS()
# ALLEXCEPT()
# FILTER(Tabla, condición)
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ingresos Tecnología =
# CALCULATE([Ingresos], Productos[Categoria] = "Tecnología")
# 
# Ingresos Totales = CALCULATE([Ingresos], ALL(Productos))
# 
# % del Total = DIVIDE([Ingresos], [Ingresos Totales])
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Para Tecnología (Laptop, Mouse): Ingresos Tecnología = 800 + 30 + 15 + 800 = 1645
# Ingresos Totales = 1985
# % del Total (Tecnología) = 82,87 %
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve ALL?
# 2. ¿Cómo calculas el porcentaje del total?
# 3. ¿Qué es el contexto de filtro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para quitar los filtros de una tabla o columna
# 2. DIVIDE([Ingresos], CALCULATE([Ingresos], ALL(Tabla)))
# 3. Los filtros activos que determinan qué filas ve una medida
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función cambia el contexto de filtro de una medida?
# - A) SUMX
# - B) FORMAT
# - C) RELATED
# - D) CALCULATE
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. CALCULATE modifica los filtros.
# 
# </details>

# ## PB2.5 · Inteligencia de tiempo
# 
# ### Explicado fácil
# Con la inteligencia de tiempo comparas 'este mes contra el mismo mes del año pasado', acumulas lo que va del año o calculas el crecimiento, sin escribir fórmulas complicadas.
# 
# ### Desarrollo
# Requiere una **tabla de fechas** marcada como tal. Funciones: `TOTALYTD`, `TOTALMTD`, `TOTALQTD` (acumulados), `SAMEPERIODLASTYEAR`, `DATEADD`, `DATESINPERIOD`.
# 
# ```dax
# Ingresos YTD = TOTALYTD([Ingresos], Calendario[Date])
# Ingresos AA  = CALCULATE([Ingresos], SAMEPERIODLASTYEAR(Calendario[Date]))
# Crec % = VAR actual = [Ingresos]
#          VAR previo = [Ingresos AA]
#          RETURN DIVIDE(actual - previo, previo)
# ```
# 
# Crecimiento interanual: $\dfrac{\text{actual}-\text{anterior}}{\text{anterior}}$. Si pasaste de 80 a 100, el crecimiento es $\dfrac{100-80}{80}=25\,\%$. `VAR … RETURN` hace la fórmula legible y rápida.
# 
# ### Sintaxis clave
# 
# ```
# TOTALYTD([M], Fechas[Date])
# SAMEPERIODLASTYEAR(Fechas[Date])
# DATEADD(Fechas[Date], -1, MONTH)
# VAR … RETURN
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ingresos YTD = TOTALYTD([Ingresos], Calendario[Date])
# 
# Ingresos Año Anterior =
# CALCULATE([Ingresos], SAMEPERIODLASTYEAR(Calendario[Date]))
# 
# Crecimiento % =
# VAR Actual = [Ingresos]
# VAR Anterior = [Ingresos Año Anterior]
# RETURN DIVIDE(Actual - Anterior, Anterior)
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Con las ventas de enero a marzo del ejemplo:
# Ingresos YTD en marzo = 830 + 240 + 915 = 1985
# Ingresos YTD en febrero = 1070
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué calcula TOTALYTD?
# 2. ¿Para qué sirven las variables VAR?
# 3. ¿Qué se necesita para usar inteligencia de tiempo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El acumulado del año hasta la fecha
# 2. Para guardar valores intermedios y simplificar la fórmula
# 3. Una tabla de fechas continua y marcada como tabla de fechas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función devuelve el mismo período del año anterior?
# - A) DATEDIFF
# - B) PREVIOUSDAY
# - C) SAMEPERIODLASTYEAR
# - D) TOTALYTD
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. SAMEPERIODLASTYEAR desplaza las fechas un año atrás.
# 
# </details>

# ## PB2.6 · Más DAX: SWITCH, IF, rankings y valores aleatorios
# 
# ### Explicado fácil
# Con SWITCH y RANKX conviertes números en etiquetas y posiciones: 'Alto', 'Medio' o 'Bajo', o 'Top 3 de productos'. Es lo que hace que un informe cuente una historia.
# 
# ### Desarrollo
# `IF(cond, a, b)` y `SWITCH(TRUE(), cond1, res1, cond2, res2, …)` dan lógica condicional. `RANKX` clasifica y `TOPN` devuelve los N mejores. `SELECTEDVALUE` toma el valor elegido en una segmentación. `RELATED` trae un valor del lado «uno». `COALESCE` reemplaza vacíos.
# 
# ```dax
# Segmento = SWITCH(TRUE(), [Ingresos] >= 10000, "Alto", [Ingresos] >= 5000, "Medio", "Bajo")
# Ranking = RANKX(ALL(Productos[Nombre]), [Ingresos])
# Top3 = TOPN(3, Productos, [Ingresos])
# ```
# 
# #### 💬 Conversación de estudio: «Modelo y DAX»
# 
# **Analista Carolina:** El esquema en estrella tiene una tabla de hechos con las ventas y dimensiones como producto, cliente y fecha.
# 
# **Jefe Mauricio:** ¿Cómo calculas el total?
# 
# **Carolina:** Con una medida: Ventas = SUM(Hechos[Monto]). Y con CALCULATE cambio el contexto de filtro, por ejemplo solo una región.
# 
# **Mauricio:** ¿Y comparar con el año pasado?
# 
# **Carolina:** Con inteligencia de tiempo sobre una tabla de fechas completa.
# 
# ### Sintaxis clave
# 
# ```
# SWITCH(TRUE(), …)
# RANKX(ALL(T[c]), [M])
# TOPN(3, T, [M])
# SELECTEDVALUE()
# RELATED()
# COALESCE()
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Nivel Ventas =
# SWITCH(
#     TRUE(),
#     [Ingresos] >= 500, "Alto",
#     [Ingresos] >= 100, "Medio",
#     "Bajo"
# )
# 
# Ranking Productos =
# RANKX(ALL(Productos[Nombre]), [Ingresos])
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Producto  | Ingresos | Nivel  | Ranking
# Laptop    | 1600     | Alto   | 1
# Escritorio| 120      | Medio  | 2
# Silla     | 120      | Medio  | 2
# Libro     | 100      | Medio  | 4
# Mouse     | 45       | Bajo   | 5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve SELECTEDVALUE?
# 2. ¿Qué hace RELATED?
# 3. ¿Qué devuelve TOPN(3, …)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para leer el valor elegido en una segmentación
# 2. Trae un valor de una tabla relacionada del lado uno
# 3. Las 3 mejores filas según la expresión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función devuelve el puesto de un elemento según una medida?
# - A) SWITCH
# - B) RANKX
# - C) SELECTEDVALUE
# - D) TOPN
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. RANKX asigna un ranking.
# 
# </details>

# # Bloque PB3

# ## PB3.1 · Elegir la visualización correcta
# 
# ### Explicado fácil
# Cada gráfico responde una pregunta distinta: barras para comparar, líneas para ver cambios en el tiempo, tarjetas para un número clave y mapas para saber dónde. Elegir mal es como usar un martillo para atornillar.
# 
# ### Desarrollo
# Elige el gráfico según la pregunta:
# 
# | Quiero… | Uso |
# |---|---|
# | Comparar categorías | Barras/columnas |
# | Ver tendencia en el tiempo | Líneas |
# | Partes de un todo (pocas) | Anillo/circular |
# | Relación entre dos variables | Dispersión |
# | Un solo KPI | Tarjeta |
# | Detalle con totales | Matriz/tabla |
# | Datos geográficos | Mapa |
# | Cómo se llega de A a B | Cascada |
# 
# **Evita** el circular con muchas rebanadas y los gráficos 3D: dificultan la lectura.
# 
# ### Fórmulas y reglas
# 
# ```
# Comparar → barras
# Tiempo → líneas
# Un número → tarjeta
# Partes de un todo → anillo (pocas categorías)
# Relación → dispersión
# ```
# 

# ### Otro ejemplo
# 
# ```
# Pregunta del negocio → gráfico recomendado
# ¿Cuánto vendimos este mes?       → Tarjeta
# ¿Qué producto vende más?          → Barras horizontales ordenadas
# ¿Cómo evolucionan las ventas?     → Líneas por mes
# ¿Dónde vendemos más?              → Mapa
# ¿Qué parte es de cada categoría?  → Anillo (máx. 5)
# ```

# ### Ejercicios
# 1. ¿Para qué sirve una segmentación?
# 2. ¿Cuándo usar un gráfico circular?
# 3. ¿Qué visual muestra un KPI único?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que el usuario filtre el informe
# 2. Con pocas categorías que suman un todo
# 3. Tarjeta
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué visual se usa mejor para mostrar la evolución en el tiempo?
# - A) Gráfico circular
# - B) Tarjeta
# - C) Mapa
# - D) Gráfico de líneas
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Las líneas muestran la tendencia.
# 
# </details>

# ## PB3.2 · Diseño de un buen informe
# 
# ### Explicado fácil
# Un informe se lee como un afiche: lo más importante arriba y a la izquierda, pocos colores, nada que sobre. Si necesitas explicar el gráfico, el gráfico no cumplió su trabajo.
# 
# ### Desarrollo
# Principios: (1) empieza con las **preguntas del usuario**; (2) KPI arriba (tarjetas); (3) filtros visibles; (4) detalle abajo; (5) **5–7 visuales** por página; (6) paleta de 2–4 colores, usando el color solo para resaltar; (7) **títulos que digan la conclusión** («Ventas crecieron 12 % en marzo» mejor que «Ventas por mes»); (8) alineación y espacios consistentes.
# 
# Extras: **formato condicional**, **tooltips** de página y **drill-through** para pasar de un resumen al detalle.
# 
# ### Fórmulas y reglas
# 
# ```
# KPI arriba
# filtros visibles
# 5 a 7 visuales
# paleta limitada
# títulos informativos
# formato condicional
# tooltips
# drill-through
# ```
# 

# ### Otro ejemplo
# 
# ```
# Estructura sugerida de una página:
# ┌──────────────────────────────────────┐
# │ Título  |  Segmentaciones (año, ciudad)│
# ├───────┬───────┬───────┬──────────────┤
# │ KPI 1 │ KPI 2 │ KPI 3 │ KPI 4        │
# ├───────┴───────┴──┬────┴──────────────┤
# │ Tendencia mensual│ Top productos     │
# ├──────────────────┴───────────────────┤
# │ Matriz de detalle                    │
# └──────────────────────────────────────┘
# ```

# ### Ejercicios
# 1. ¿Cuántos colores se recomienda usar?
# 2. ¿Qué es drill-through?
# 3. ¿Qué es el formato condicional?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pocos, de 2 a 4, y color solo para resaltar
# 2. Navegar a una página de detalle sobre un elemento seleccionado
# 3. Cambiar colores o íconos según el valor
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde conviene ubicar los KPI principales?
# - A) En otra página siempre
# - B) Arriba, a la vista
# - C) En el tooltip
# - D) Al final
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Lo más importante va arriba.
# 
# </details>

# ## PB3.3 · Publicar, compartir y actualizar en Power BI Service
# 
# ### Explicado fácil
# Un informe en tu computadora no le sirve a nadie más. Al publicarlo en la nube, tu equipo puede verlo desde el navegador o el celular, y se actualiza solo cada día.
# 
# ### Desarrollo
# Desde Desktop, *Publicar* envía el informe a un **área de trabajo** del Service, donde viven el modelo semántico, los informes y los paneles. Se comparte con enlaces, con **apps** (paquete para muchos usuarios) o en Teams.
# 
# La **actualización programada** mantiene los datos al día; si la fuente está en una red local necesitas una **puerta de enlace (gateway)**. Licencias: Free (uso personal), Pro (compartir) y Premium Per User (funciones avanzadas).
# 
# ### Fórmulas y reglas
# 
# ```
# Publicar → Workspace → Compartir / App
# actualización programada
# gateway
# licencias Free / Pro / PPU
# ```
# 

# ### Otro ejemplo
# 
# ```
# Pasos para publicar:
# 1. En Desktop: Inicio → Publicar → elegir el área de trabajo
# 2. En el Service: Configuración del conjunto de datos → credenciales
# 3. Programar la actualización (por ejemplo cada día a las 06:00)
# 4. Compartir: enlace, app o Teams
# ```

# ### Ejercicios
# 1. ¿Qué es un workspace?
# 2. ¿Qué es una app de Power BI?
# 3. ¿Para qué sirve la actualización programada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un espacio de trabajo en el Service para organizar contenido
# 2. Un paquete de informes y paneles para distribuir a muchos usuarios
# 3. Para mantener los datos al día automáticamente
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se necesita para actualizar datos que están en un servidor local?
# - A) Un correo
# - B) Excel
# - C) Nada
# - D) Una puerta de enlace (gateway)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El gateway conecta el Service con fuentes locales.
# 
# </details>

# ## PB3.4 · Seguridad a nivel de fila (RLS)
# 
# ### Explicado fácil
# A veces cada persona debe ver solo lo suyo: el gerente de Quito solo ve Quito. La seguridad por filas es como dar a cada empleado una llave que abre solo su propio cajón.
# 
# ### Desarrollo
# **RLS** (*Row-Level Security*) limita las filas que ve cada usuario con filtros DAX definidos en **roles**.
# 
# ```dax
# // Rol estático
# [Ciudad] = "Quito"
# // Rol dinámico: cada gerente ve lo suyo
# [CorreoGerente] = USERPRINCIPALNAME()
# ```
# 
# Se crean en *Modelado → Administrar roles*, se prueban con **Ver como** y en el Service se asignan usuarios a cada rol. **OLS** oculta tablas o columnas. La RLS no aplica a quienes tienen rol de edición en el área de trabajo.
# 
# ### Sintaxis clave
# 
# ```
# Rol con filtro DAX
# USERPRINCIPALNAME()
# Administrar roles
# Ver como
# OLS
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Rol "Gerente Quito":
#     Clientes[Ciudad] = "Quito"
# 
# Rol dinámico:
#     Gerentes[Correo] = USERPRINCIPALNAME()
# ```

# ### Ejercicios
# 1. ¿Qué hace RLS?
# 2. ¿Cómo pruebas un rol?
# 3. ¿Quién no está restringido por RLS?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Limita qué filas puede ver cada usuario
# 2. Con 'Ver como'
# 3. Los administradores y miembros con permiso de edición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función devuelve el correo del usuario que abre el informe?
# - A) USERNAME_ONLY()
# - B) LOGIN()
# - C) EMAIL()
# - D) USERPRINCIPALNAME()
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. USERPRINCIPALNAME se usa para RLS dinámico.
# 
# </details>

# ## PB3.5 · Buenas prácticas y rendimiento
# 
# ### Explicado fácil
# Un informe lento frustra. Casi siempre se arregla con un buen modelo, pocas columnas y medidas simples, como un auto que corre mejor con el motor limpio y sin peso extra.
# 
# ### Desarrollo
# Rendimiento: esquema en estrella; **quitar** columnas y filas que no se usan; preferir **medidas** a columnas calculadas; tipos de datos adecuados; **reducir la cardinalidad** (evitar textos únicos largos, fechas con segundos); ocultar claves técnicas; limitar los visuales por página.
# 
# Herramientas: **Analizador de rendimiento** (Desktop), **DAX Studio** y **Tabular Editor**. Regla: primero mide, luego optimiza.
# 
# ### Fórmulas y reglas
# 
# ```
# Esquema en estrella
# quitar lo que no se usa
# medidas > columnas calculadas
# Analizador de rendimiento
# DAX Studio
# Tabular Editor
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación antes de publicar:
# ☐ El modelo es una estrella con relaciones uno a varios
# ☐ Sin columnas innecesarias ni filas vacías
# ☐ Medidas en una tabla propia, con formato correcto
# ☐ Máximo 7 visuales por página
# ☐ Analizador de rendimiento revisado
# ☐ Probado en el celular y con RLS
# ```

# ### Ejercicios
# 1. ¿Por qué quitar columnas que no se usan?
# 2. ¿Qué es DAX Studio?
# 3. ¿Qué ventaja tiene una tabla de medidas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reduce el tamaño del modelo y mejora la velocidad
# 2. Una herramienta externa para analizar y optimizar consultas DAX
# 3. Organiza y facilita encontrar las medidas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta de Desktop mide cuánto tarda cada visual?
# - A) Analizador de rendimiento
# - B) Power Query
# - C) Informe de paginación
# - D) Editor de temas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El Analizador de rendimiento muestra tiempos por visual.
# 
# </details>

# ## PB3.6 · Proyecto: tablero de ventas
# 
# ### Explicado fácil
# Es hora de juntar todo: importas los datos, los limpias, armas una estrella, escribes tres medidas y dibujas un tablero que el gerente entienda en 10 segundos.
# 
# ### Desarrollo
# **Proyecto guiado: tablero de ventas.**
# 
# 1. Conectar un Excel con *Ventas*, *Productos* y *Clientes*.
# 2. Power Query: tipos de datos, quitar duplicados, fusionar nombres.
# 3. Modelo: relaciones uno a varios con *Calendario*.
# 4. Medidas: `Ingresos`, `Pedidos`, `Ticket Promedio`, `Ingresos YTD`, `Crecimiento %`.
# 5. Informe: tarjetas de KPI, líneas por mes, barras por categoría, segmentadores de año y región.
# 6. Publicar y programar la actualización.
# 
# Al final, comprueba un total a mano contra Excel: si no coincide, hay un error de modelo.
# 
# #### 💬 Conversación de estudio: «Publicar un informe»
# 
# **Gerente Jorge:** Quiero un tablero de ventas.
# 
# **Analista Paula:** Pondré tarjetas con los KPI, un gráfico de línea para la tendencia y un par de filtros. Poco y claro.
# 
# **Jorge:** ¿Cómo lo ve el equipo?
# 
# **Paula:** Lo publico en Power BI Service, programo la actualización y uso seguridad por filas para que cada gerente vea solo su región.
# 
# ### Sintaxis clave
# 
# ```
# Conectar → limpiar → modelar → medir → visualizar → publicar
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Medidas del proyecto:
# Ingresos = SUMX(Ventas, Ventas[Cantidad] * Ventas[Precio])
# Pedidos = COUNTROWS(Ventas)
# Ticket Promedio = DIVIDE([Ingresos], [Pedidos])
# Ingresos YTD = TOTALYTD([Ingresos], Calendario[Date])
# Crecimiento % = DIVIDE([Ingresos] - [Ingresos Año Anterior], [Ingresos Año Anterior])
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Resultado esperado con los datos de ejemplo:
# Ingresos: 1 985 · Pedidos: 7 · Ticket promedio: 283,57
# Ingresos por mes: enero 830 · febrero 240 · marzo 915
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué KPI pondrías arriba?
# 2. ¿Qué segmentaciones usarías?
# 3. ¿Qué harías tras publicar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ingresos, Pedidos, Ticket Promedio y Crecimiento
# 2. Año y ciudad
# 3. Programar actualización y asignar RLS
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es el orden correcto de un proyecto en Power BI?
# - A) Visualizar, limpiar, conectar
# - B) Publicar, medir, modelar
# - C) Medir, conectar, visualizar
# - D) Conectar, limpiar, modelar, medir, visualizar, publicar
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Los datos se preparan antes de visualizarse.
# 
# </details>

# # Bloque PB4

# ## PB4.1 · Modelo estrella y relaciones
# 
# ### Explicado fácil
# Un buen modelo es como una estrella: en el centro la tabla de hechos (las ventas) y alrededor las tablas de dimensiones (clientes, productos, fechas) que describen cada venta. Así los filtros fluyen de las dimensiones hacia los hechos.
# 
# ### Desarrollo
# El esquema en estrella separa **hechos** de **dimensiones**. Relaciones **uno a muchos** (1:\*) con filtro en **una dirección** (de la dimensión al hecho). Evita relaciones muchos a muchos y bidireccionales salvo necesidad real. Usa claves numéricas, y `USERELATIONSHIP` para activar relaciones inactivas (por ejemplo, fecha de envío frente a fecha de pedido).
# 
# ```dax
# Ingresos por envío = CALCULATE([Ingresos], USERELATIONSHIP(Ventas[FechaEnvio], Calendario[Date]))
# ```
# 
# ### Sintaxis clave
# 
# ```
# hechos / dimensiones
# 1:*
# filtro unidireccional
# tabla de fechas
# USERELATIONSHIP
# claves numéricas
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ventas (hechos): IdVenta, IdProducto, IdCliente, Fecha, Cantidad, Total
# Producto (dim): IdProducto, Nombre, Categoría
# Cliente  (dim): IdCliente, Nombre, Ciudad
# Fecha    (dim): Fecha, Año, Mes, Trimestre
# 
# Relaciones: Producto[IdProducto] 1 → * Ventas[IdProducto]
#             Cliente[IdCliente]  1 → * Ventas[IdCliente]
#             Fecha[Fecha]        1 → * Ventas[Fecha]
# ```

# ### Ejercicios
# 1. ¿Qué cardinalidad es la ideal entre dimensión y hechos?
# 2. ¿Para qué sirve USERELATIONSHIP?
# 3. ¿Por qué una tabla de fechas propia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno a muchos
# 2. Activar una relación inactiva dentro de una medida
# 3. Para que funcione la inteligencia de tiempo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿En un esquema en estrella, qué tabla está en el centro?
# - A) Parámetros
# - B) Dimensión
# - C) Hechos
# - D) Calendario
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Los hechos contienen las medidas numéricas.
# 
# </details>

# ## PB4.2 · DAX: contexto de filtro y CALCULATE
# 
# ### Explicado fácil
# El mismo número cambia según dónde lo mires: ventas totales, ventas de Quito, ventas de Quito en 2026. Ese 'dónde' es el contexto de filtro. CALCULATE te deja cambiar el contexto a voluntad, como cambiar de lente.
# 
# ### Desarrollo
# El **contexto de filtro** lo crean los segmentadores, filas y columnas de los visuales y las relaciones. Hay además **contexto de fila** (columnas calculadas e iteradores como `SUMX`). Cuando `CALCULATE` se usa dentro de un contexto de fila, ocurre la **transición de contexto**: la fila se convierte en filtro.
# 
# ```dax
# Margen = SUMX(Ventas, Ventas[Cantidad] * (Ventas[Precio] - Ventas[Costo]))
# Margen % = VAR m = [Margen] VAR i = [Ingresos] RETURN DIVIDE(m, i)
# ```
# 
# `KEEPFILTERS` respeta los filtros existentes; `ALLEXCEPT` quita todos menos los indicados.
# 
# ### Sintaxis clave
# 
# ```
# CALCULATE
# FILTER
# ALL
# REMOVEFILTERS
# SUMX
# VAR / RETURN
# transición de contexto
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ventas Quito = CALCULATE ( [Ventas], Cliente[Ciudad] = "Quito" )
# 
# % del Total =
# VAR Parcial = [Ventas]
# VAR Total   = CALCULATE ( [Ventas], REMOVEFILTERS ( Producto ) )
# RETURN DIVIDE ( Parcial, Total )
# 
# Margen = SUMX ( Ventas, Ventas[Cantidad] * ( Ventas[Precio] - Ventas[Costo] ) )
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Con 4 productos y Quito = 815 de un total de 1.675: % del Total = 48,66 %
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirven VAR y RETURN?
# 2. ¿Qué hace REMOVEFILTERS?
# 3. ¿Qué es SUMX?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para guardar valores intermedios y mejorar legibilidad y rendimiento
# 2. Quita los filtros de la tabla o columna indicada
# 3. Un iterador que evalúa una expresión por fila y suma
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función modifica el contexto de filtro?
# - A) SUM
# - B) RELATED
# - C) COUNT
# - D) CALCULATE
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. CALCULATE reevalúa bajo nuevos filtros.
# 
# </details>

# ## PB4.3 · Inteligencia de tiempo
# 
# ### Explicado fácil
# Comparar este mes con el mes pasado o con el mismo mes del año anterior es lo más pedido en los informes. DAX tiene funciones listas, siempre que tengas una buena tabla de fechas.
# 
# ### Desarrollo
# Además de `TOTALYTD`/`SAMEPERIODLASTYEAR` están `DATEADD`, `PARALLELPERIOD`, `DATESINPERIOD` y `DATESBETWEEN`.
# 
# ```dax
# Ingresos 3M = CALCULATE([Ingresos], DATESINPERIOD(Calendario[Date], MAX(Calendario[Date]), -3, MONTH))
# Variación = [Ingresos] - CALCULATE([Ingresos], DATEADD(Calendario[Date], -1, MONTH))
# ```
# 
# Requisitos: fechas continuas sin huecos y tabla marcada como de fechas. Los **grupos de cálculo** evitan duplicar cada medida (YTD, AA…) para cada indicador.
# 
# ### Sintaxis clave
# 
# ```
# TOTALYTD
# SAMEPERIODLASTYEAR
# DATEADD
# DATESINPERIOD
# CALENDAR
# grupos de cálculo
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ventas YTD = TOTALYTD ( [Ventas], 'Fecha'[Fecha] )
# Ventas Año Anterior = CALCULATE ( [Ventas], SAMEPERIODLASTYEAR ( 'Fecha'[Fecha] ) )
# Crecimiento % = DIVIDE ( [Ventas] - [Ventas Año Anterior], [Ventas Año Anterior] )
# Ultimos 90 días = CALCULATE ( [Ventas], DATESINPERIOD ( 'Fecha'[Fecha], MAX ( 'Fecha'[Fecha] ), -90, DAY ) )
# ```

# ### Ejercicios
# 1. ¿Qué función compara con el año anterior?
# 2. ¿Qué requiere la inteligencia de tiempo?
# 3. ¿Qué función crea un calendario?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SAMEPERIODLASTYEAR
# 2. Una tabla de fechas continua y marcada
# 3. CALENDAR o CALENDARAUTO
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función calcula el acumulado del año?
# - A) TOTALYTD
# - B) SUM
# - C) DISTINCT
# - D) RANKX
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. YTD = year to date.
# 
# </details>

# ## PB4.4 · Power Query M
# 
# ### Explicado fácil
# Power Query es el lavadero de datos: traes información sucia de varias fuentes y la dejas limpia con pasos grabados que se repiten solos cada vez que actualizas.
# 
# ### Desarrollo
# M tiene la forma `let paso1 = …, paso2 = … in resultado`, donde cada paso usa el anterior.
# 
# ```m
# let
#     Origen = Excel.Workbook(File.Contents("C:\datos\ventas.xlsx"), true),
#     Hoja = Origen{[Item="Ventas", Kind="Sheet"]}[Data],
#     Filtrado = Table.SelectRows(Hoja, each [Monto] > 0),
#     Nueva = Table.AddColumn(Filtrado, "Total", each [Cantidad] * [Precio])
# in
#     Nueva
# ```
# 
# Buenas prácticas: filtrar y quitar columnas **lo antes posible**, conservar el **query folding** (que la fuente haga el trabajo) y usar parámetros para rutas y fechas.
# 
# ### Sintaxis clave
# 
# ```
# let … in
# Table.SelectRows
# Table.AddColumn
# Table.Group
# Unpivot
# query folding
# parámetros
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# let
#     Origen   = Sql.Database("servidor", "tienda"),
#     Ventas   = Origen{[Schema="dbo", Item="Ventas"]}[Data],
#     Filtrado = Table.SelectRows(Ventas, each [Fecha] >= #date(2026, 1, 1)),
#     Con_IVA  = Table.AddColumn(Filtrado, "Total_IVA", each [Total] * 1.15, type number),
#     Agrupado = Table.Group(Con_IVA, {"Ciudad"}, {{"Ventas", each List.Sum([Total_IVA]), type number}})
# in
#     Agrupado
# ```

# ### Ejercicios
# 1. ¿Cuál es la estructura básica de una consulta M?
# 2. ¿Qué hace Table.SelectRows?
# 3. ¿Por qué filtrar temprano?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. let … in
# 2. Filtra filas
# 3. Para procesar menos datos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el query folding?
# - A) Un tipo de gráfico
# - B) Que los pasos se traduzcan a la consulta de la fuente
# - C) Un conector
# - D) Compresión de datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La base de datos ejecuta los pasos, es mucho más rápido.
# 
# </details>

# ## PB4.5 · Rendimiento y buenas prácticas del modelo
# 
# ### Explicado fácil
# Un informe lento cansa a cualquiera. Los motivos casi siempre son: tablas demasiado anchas, columnas que no se usan, medidas pesadas o demasiados visuales en una página.
# 
# ### Desarrollo
# **Importar** es el modo más rápido; **DirectQuery** da datos en vivo con más carga en la fuente; el **modo compuesto** combina ambos. Para reducir el modelo: eliminar columnas no usadas, evitar alta cardinalidad (hora con segundos, GUID), usar tipos numéricos y **agregaciones**.
# 
# Herramientas: Analizador de rendimiento, **DAX Studio** (tiempos de consultas), **Tabular Editor** (editar y automatizar el modelo). Proceso: medir → localizar el cuello de botella → corregir → medir otra vez.
# 
# #### 💬 Conversación de estudio: «Power BI avanzado»
# 
# **Analista Daniel:** Mi medida de ventas da un valor raro en la matriz.
# 
# **Mentora Lucía:** Revisa el contexto de filtro: cada celda filtra distinto. ¿Y las relaciones?
# 
# **Daniel:** Una a muchos, con dirección de filtro simple.
# 
# **Lucía:** Bien. Para comparar con el año anterior usa inteligencia de tiempo sobre una tabla de fechas completa. Y para rendimiento: esquema en estrella, menos columnas y Power Query con plegado de consultas.
# 
# ### Fórmulas y reglas
# 
# ```
# importación
# DirectQuery
# agregaciones
# Analizador de rendimiento
# DAX Studio
# Tabular Editor
# cardinalidad
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de revisión de rendimiento:
# ☐ Quitar columnas y filas que no se usan
# ☐ Separar fecha y hora; evitar GUID en el modelo
# ☐ Estrella en lugar de una tabla gigante
# ☐ Medidas en lugar de columnas calculadas
# ☐ Medir con el Analizador de rendimiento y DAX Studio
# ☐ Máx. 8-10 visuales por página
# ```

# ### Ejercicios
# 1. ¿Qué herramienta mide el tiempo de cada visual?
# 2. ¿Qué es una columna de alta cardinalidad?
# 3. ¿Qué prefiere el rendimiento: medidas o columnas calculadas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El Analizador de rendimiento
# 2. Una con muchísimos valores distintos
# 3. Medidas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué modo de almacenamiento suele ser el más rápido?
# - A) DirectQuery
# - B) Dual
# - C) Live
# - D) Importación
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Importación carga los datos en memoria comprimidos.
# 
# </details>

# # Bloque PB5

# ## PB5.1 · Seguridad a nivel de fila (RLS)
# 
# ### Explicado fácil
# Un gerente regional no debe ver las ventas de otras regiones. RLS pone un 'portero' que filtra automáticamente los datos según quién entra.
# 
# ### Desarrollo
# La RLS define **roles** con filtros DAX. La **RLS dinámica** usa `USERPRINCIPALNAME()` y una tabla de permisos (usuario → región) en lugar de un rol por persona.
# 
# ```dax
# [Region] IN SELECTCOLUMNS(FILTER(Permisos, Permisos[Correo] = USERPRINCIPALNAME()), "r", Permisos[Region])
# ```
# 
# Se prueba con *Ver como*. **OLS** oculta tablas o columnas sensibles. Recuerda: la seguridad solo es real una vez publicada y con usuarios asignados a los roles.
# 
# ### Sintaxis clave
# 
# ```
# roles
# filtro DAX
# USERPRINCIPALNAME()
# RLS dinámico
# OLS
# Ver como
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# // Rol estático
# [Region] = "Sierra"
# 
# // Rol dinámico: tabla Permisos[Correo], Permisos[Region]
# Permisos[Correo] = USERPRINCIPALNAME ()
# ```

# ### Ejercicios
# 1. ¿Para qué sirve 'Ver como'?
# 2. ¿Qué oculta OLS?
# 3. ¿Por qué conviene RLS dinámico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para probar un rol
# 2. Tablas o columnas
# 3. Evita crear un rol por persona
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función DAX devuelve el correo del usuario conectado?
# - A) USERNAME()
# - B) ME()
# - C) LOGIN()
# - D) USERPRINCIPALNAME()
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Se usa para RLS dinámico.
# 
# </details>

# ## PB5.2 · Servicio de Power BI: espacios, actualización y gateways
# 
# ### Explicado fácil
# Desktop es donde construyes; el servicio en la nube es donde publicas, compartes y actualizas. Un gateway es el puente seguro entre la nube y tus datos locales.
# 
# ### Desarrollo
# En el Service: modelos semánticos, informes, paneles, **áreas de trabajo** (roles Administrador, Miembro, Colaborador, Lector) y **aplicaciones**. Actualización programada (hasta 8 veces al día en Pro, 48 en Premium) y **actualización incremental** para tablas grandes (solo recarga lo nuevo). El **gateway** conecta fuentes locales. Las canalizaciones de implementación (*pipelines*) separan Desarrollo, Prueba y Producción; con archivos `.pbip` y Git se versiona el proyecto.
# 
# ### Fórmulas y reglas
# 
# ```
# espacio de trabajo
# semantic model
# gateway
# actualización incremental
# Pro / Premium
# canalizaciones
# .pbip + Git
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ciclo de vida recomendado:
# 1. Desarrollo en Desktop (.pbip en Git)
# 2. Publicar al espacio de Desarrollo
# 3. Canalización → Pruebas (validar con usuarios)
# 4. Canalización → Producción
# 5. Programar actualización y alertas
# 6. Publicar como Aplicación
# ```

# ### Ejercicios
# 1. ¿Qué es la actualización incremental?
# 2. ¿Qué ofrecen las canalizaciones de implementación?
# 3. ¿Qué formato permite versionar en Git?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Refrescar solo los datos nuevos o cambiados
# 2. Pasar contenido entre desarrollo, pruebas y producción
# 3. El proyecto .pbip
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué conecta el servicio en la nube con datos locales?
# - A) Marcador
# - B) Gateway
# - C) Segmentador
# - D) Dashboard
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El gateway de datos local.
# 
# </details>

# ## PB5.3 · Microsoft Fabric, Lakehouse y Direct Lake
# 
# ### Explicado fácil
# Fabric es el supermercado de datos de Microsoft: en un solo lugar tienes almacenamiento, transformación, ciencia de datos e informes. Direct Lake lee los datos del lago directamente a velocidad de importación.
# 
# ### Desarrollo
# **Microsoft Fabric** unifica: **OneLake** (un único lago de datos), **Lakehouse** (archivos y tablas Delta), **Warehouse** (SQL), **Data Factory** (pipelines), notebooks con Spark, Real-Time Intelligence y Power BI.
# 
# **Direct Lake** carga columnas directamente de tablas Delta en OneLake, con velocidad cercana a «Importar» sin copiar todo. **Arquitectura medallón:** Bronce (datos crudos) → Plata (limpios) → Oro (listos para análisis). Los *shortcuts* referencian datos sin copiarlos.
# 
# ### Fórmulas y reglas
# 
# ```
# OneLake
# Lakehouse
# Delta
# Direct Lake
# Data Factory
# arquitectura medallón
# shortcuts
# ```
# 

# ### Otro ejemplo
# 
# ```
# Bronce: archivos CSV/JSON tal como llegan
#    ↓ limpieza y tipos (Spark / Dataflow)
# Plata: tablas Delta depuradas y unidas
#    ↓ agregaciones y modelo estrella
# Oro: tablas listas → modelo semántico Direct Lake → informes
# ```

# ### Ejercicios
# 1. ¿Qué es OneLake?
# 2. ¿Qué es la arquitectura medallón?
# 3. ¿Qué ventaja da Direct Lake?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El lago de datos único de Fabric
# 2. Capas bronce, plata y oro de calidad creciente
# 3. Rendimiento tipo importación sin copiar los datos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué formato de tabla usa el Lakehouse de Fabric?
# - A) PDF
# - B) CSV
# - C) Delta
# - D) XML
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Delta Lake sobre OneLake.
# 
# </details>

# ## PB5.4 · Diseño de informes y narración con datos
# 
# ### Explicado fácil
# Un gran informe responde una pregunta en cinco segundos. Lo importante arriba a la izquierda, colores con propósito y cero adornos que no informen.
# 
# ### Desarrollo
# Principios: jerarquía visual, **un mensaje por página**, KPI arriba y detalle abajo, gráfico adecuado a la pregunta, contraste y **accesibilidad** (texto alternativo, orden de tabulación, paletas aptas para daltonismo). Un **tema JSON** aplica colores y fuentes corporativas de una sola vez. Cuenta una historia: contexto → hallazgo → acción recomendada, y usa *drill-through* y *tooltips* para explicar sin recargar la página.
# 
# ### Fórmulas y reglas
# 
# ```
# jerarquía visual
# KPI
# drill-through
# tooltips
# tema JSON
# accesibilidad
# paleta daltónica
# ```
# 

# ### Otro ejemplo
# 
# ```
# Plantilla de página:
# ┌──────────────────────────────┐
# │ Título + filtros (segmentadores) │
# ├────────┬────────┬────────┤
# │ KPI 1  │ KPI 2  │ KPI 3  │
# ├────────┴────────┴────────┤
# │ Tendencia (líneas) │ Comparación (barras) │
# ├──────────────────────────────┤
# │ Tabla de detalle / drill-through │
# └──────────────────────────────┘
# ```

# ### Ejercicios
# 1. ¿Para qué sirve el drill-through?
# 2. ¿Cómo se unifica el estilo de la marca?
# 3. ¿Cuántos mensajes principales por página?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ir a una página de detalle de un elemento seleccionado
# 2. Con un tema JSON
# 3. Uno
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué gráfico es mejor para una tendencia en el tiempo?
# - A) Embudo
# - B) Líneas
# - C) Mapa de árbol
# - D) Circular
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Las líneas muestran evolución.
# 
# </details>

# ## PB5.5 · Gobierno, DevOps y herramientas externas
# 
# ### Explicado fácil
# Cuando una empresa tiene cientos de informes, hace falta orden: quién puede publicar, qué datos están certificados y cómo se cambian sin romper nada.
# 
# ### Desarrollo
# **Gobierno:** conjuntos de datos **certificados** y promovidos, etiquetas de confidencialidad, linaje de datos, métricas de uso. **Equipo:** un modelo compartido y muchos informes, convenciones de nombres, documentación y carpeta de medidas. **DevOps:** control de versiones con Git, pipelines de implementación y automatización con **REST API** y PowerShell. Herramientas externas: Tabular Editor (scripts y mejores prácticas) y ALM Toolkit (comparar y desplegar cambios de modelo).
# 
# #### 💬 Conversación de estudio: «Power BI en la empresa»
# 
# **Arquitecta Lucía:** En la empresa organizamos los informes en espacios de trabajo, con permisos por rol.
# 
# **Analista Marco:** ¿Cómo se conectan los datos locales?
# 
# **Lucía:** Con un gateway, y se programa la actualización. La seguridad por filas limita lo que ve cada usuario.
# 
# **Marco:** ¿Y Fabric?
# 
# **Lucía:** Unifica ingestión, almacenamiento en un lakehouse y reportes. Y se versiona con herramientas de DevOps.
# 
# ### Fórmulas y reglas
# 
# ```
# certificación
# linaje
# etiquetas de sensibilidad
# Tabular Editor
# ALM Toolkit
# REST API
# Git
# ```
# 

# ### Otro ejemplo
# 
# ```
# Checklist de gobierno:
# ☐ Un modelo certificado por tema de negocio
# ☐ Nombres: [Medidas], tablas en singular, sin espacios raros
# ☐ Todo cambio pasa por Git y por Pruebas
# ☐ Etiquetas de sensibilidad aplicadas
# ☐ Monitoreo de uso y de actualizaciones fallidas
# ```

# ### Ejercicios
# 1. ¿Qué es un conjunto de datos certificado?
# 2. ¿Qué muestra el linaje?
# 3. ¿Qué permite la REST API?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno validado y recomendado oficialmente por la organización
# 2. De dónde vienen los datos y qué los usa
# 3. Automatizar tareas del servicio
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta compara y fusiona modelos de datos?
# - A) Excel
# - B) ALM Toolkit
# - C) Word
# - D) Paint
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. ALM Toolkit compara esquemas de modelos tabulares.
# 
# </details>
