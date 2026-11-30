#!/usr/bin/env python
# coding: utf-8

# # SQL
# 
# Consulta y diseña bases de datos: SELECT, JOIN, subconsultas, ventanas, índices y diseño. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **SQ1**: 1. ¿Qué es una base de datos? Tablas, filas y columnas; 2. Filtrar con WHERE; 3. Ordenar, limitar y quitar repetidos; 4. Funciones de agregación; 5. GROUP BY y HAVING
# - **SQ2**: 1. JOIN: unir tablas; 2. LEFT JOIN y valores nulos; 3. INSERT, UPDATE y DELETE; 4. Crear tablas, tipos y claves; 5. Subconsultas
# - **SQ3**: 1. CASE, texto y fechas; 2. CTE: consultas por pasos con WITH; 3. Funciones de ventana; 4. Índices y rendimiento; 5. Diseño y normalización; 6. Proyecto: reporte de ventas
# - **SQ4**: 1. Transacciones y ACID; 2. Vistas y tablas temporales; 3. CTE recursivas; 4. Funciones de ventana avanzadas; 5. UPSERT, triggers y restricciones; 6. JSON y datos semiestructurados
# - **SQ5**: 1. Optimización: índices compuestos y planes; 2. Modelado dimensional y dimensiones lentas; 3. OLTP vs OLAP, particionamiento y réplicas; 4. Seguridad en bases de datos; 5. ETL, ELT y calidad de datos; 6. Motores y criterio senior en datos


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


# # Bloque SQ1

# ## SQ1.1 · ¿Qué es una base de datos? Tablas, filas y columnas
# 
# ### Explicado fácil
# Una base de datos es un archivero ordenado. Cada cajón es una tabla (por ejemplo clientes), cada hoja es una fila (un cliente) y cada dato de la hoja es una columna (nombre, ciudad, edad). SQL es el idioma con el que le pides al archivero lo que necesitas. En este libro usaremos tres tablas: clientes, productos y pedidos.
# 
# ### Desarrollo
# **SQL** (*Structured Query Language*) consulta y administra bases de datos **relacionales**: MySQL, PostgreSQL, SQL Server, Oracle, SQLite. Una **tabla** tiene *columnas* (con un tipo de dato) y *filas* (registros).
# 
# ```sql
# SELECT nombre, ciudad FROM clientes;   -- columnas elegidas
# SELECT * FROM clientes;                -- todas las columnas
# ```
# 
# `SELECT` dice **qué** columnas y `FROM` **de dónde**. Por convención las palabras reservadas van en mayúsculas y cada instrucción termina con punto y coma. `--` inicia un comentario. Consejo: evita `SELECT *` fuera de la exploración.
# 
# ### Sintaxis clave
# 
# ```sql
# SELECT col1, col2 FROM tabla;
# SELECT * FROM tabla;
# -- comentario
# ```
# 


ejecutar("sql", r'''SELECT * FROM clientes;
SELECT nombre, precio FROM productos;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | nombre | ciudad | edad
# ---------------------------
# 1 | Ana | Guayaquil | 28
# 2 | Luis | Quito | 35
# 3 | María | Guayaquil | 41
# 4 | Pedro | Cuenca | 22
# 5 | Sofía | Quito | 30
# nombre | precio
# ---------------
# Laptop | 800
# Mouse | 15
# Escritorio | 120
# Silla | 60
# Libro | 20
# ```
# 
# </details>

# ### Ejercicios
# 1. Escribe una consulta que muestre solo el nombre de los clientes.
# 2. ¿Qué significa el asterisco en SELECT *?
# 3. ¿Cómo se llama una fila de una tabla?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT nombre FROM clientes  →  Ana ; Luis ; María ; Pedro ; Sofía
# 2. Todas las columnas
# 3. Registro
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué instrucción se usa para leer datos?
# - A) INSERT
# - B) UPDATE
# - C) DELETE
# - D) SELECT
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. SELECT consulta; las otras modifican datos.
# 
# </details>

# ## SQ1.2 · Filtrar con WHERE
# 
# ### Explicado fácil
# WHERE es el colador: de todo el cajón, solo deja pasar las hojas que cumplen tu condición, por ejemplo 'solo los clientes de Quito'.
# 
# ### Desarrollo
# **WHERE** filtra filas: `=`, `<>`, `<`, `>`, `<=`, `>=`, combinadas con `AND`, `OR`, `NOT`.
# 
# ```sql
# SELECT * FROM productos
# WHERE precio BETWEEN 50 AND 500
#   AND categoria IN ('Laptops', 'Monitores')
#   AND nombre LIKE 'A%'          -- empieza con A
#   AND stock IS NOT NULL;
# ```
# 
# `BETWEEN a AND b` incluye ambos extremos; `LIKE` usa `%` (cualquier texto) y `_` (un carácter); el texto va entre **comillas simples**. **Error típico:** `= NULL` nunca es verdadero; se usa `IS NULL`.
# 
# ### Sintaxis clave
# 
# ```sql
# WHERE col = valor
# AND / OR / NOT
# BETWEEN a AND b
# IN ('a','b')
# LIKE 'A%'
# IS NULL
# ```
# 


ejecutar("sql", r'''SELECT nombre, edad FROM clientes WHERE ciudad = 'Quito';
SELECT nombre FROM clientes WHERE edad BETWEEN 25 AND 35 AND ciudad <> 'Cuenca';
SELECT nombre FROM productos WHERE nombre LIKE 'L%';
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | edad
# -------------
# Luis | 35
# Sofía | 30
# nombre
# ------
# Ana
# Luis
# Sofía
# nombre
# ------
# Laptop
# Libro
# ```
# 
# </details>

# ### Ejercicios
# 1. Clientes mayores de 30 años.
# 2. Productos de la categoría Hogar.
# 3. ¿Cómo buscas valores vacíos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT nombre FROM clientes WHERE edad > 30  →  Luis ; María
# 2. SELECT nombre FROM productos WHERE categoria = 'Hogar'  →  Escritorio ; Silla
# 3. Con IS NULL, no con = NULL
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué cláusula filtra las filas de una consulta?
# - A) LIMIT
# - B) ORDER BY
# - C) WHERE
# - D) GROUP BY
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. WHERE decide qué filas se incluyen.
# 
# </details>

# ## SQ1.3 · Ordenar, limitar y quitar repetidos
# 
# ### Explicado fácil
# Ordenar es poner la fila de personas por estatura; limitar es quedarte con las primeras tres; DISTINCT es decir 'no me repitas ciudades'.
# 
# ### Desarrollo
# **Ordenar y limitar.** `ORDER BY col ASC|DESC` (ASC es el predeterminado); `LIMIT n` devuelve solo $n$ filas (en SQL Server, `TOP n`); `DISTINCT` elimina repetidos; `AS` da alias; se pueden calcular expresiones.
# 
# ```sql
# SELECT DISTINCT ciudad FROM clientes ORDER BY ciudad;
# SELECT nombre, precio * 1.15 AS precio_con_iva
# FROM productos
# ORDER BY precio DESC
# LIMIT 3;                         -- los 3 más caros
# ```
# 
# ### Sintaxis clave
# 
# ```sql
# ORDER BY col DESC
# LIMIT 3
# SELECT DISTINCT col
# col AS alias
# ```
# 


ejecutar("sql", r'''SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3;
SELECT DISTINCT ciudad FROM clientes;
SELECT nombre, precio * 1.12 AS precio_con_iva FROM productos WHERE categoria = 'Hogar';
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | precio
# ---------------
# Laptop | 800
# Escritorio | 120
# Silla | 60
# ciudad
# ------
# Guayaquil
# Quito
# Cuenca
# nombre | precio_con_iva
# -----------------------
# Escritorio | 134.4
# Silla | 67.2
# ```
# 
# </details>

# ### Ejercicios
# 1. Los 2 clientes más jóvenes.
# 2. ¿Cuál es la ciudad distinta de los clientes? (lista)
# 3. ¿Qué orden usa ORDER BY por defecto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT nombre, edad FROM clientes ORDER BY edad LIMIT 2  →  Pedro | 22 ; Ana | 28
# 2. SELECT DISTINCT ciudad FROM clientes  →  Guayaquil ; Quito ; Cuenca
# 3. Ascendente (ASC)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra elimina filas repetidas?
# - A) ONLY
# - B) DISTINCT
# - C) GROUP
# - D) UNIQUE
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. DISTINCT deja cada combinación una sola vez.
# 
# </details>

# ## SQ1.4 · Funciones de agregación
# 
# ### Explicado fácil
# Resumir es preguntar cuántos, cuánto suman y cuánto promedian: contar los cajones, sumar el dinero, sacar el promedio. Todo el cajón se convierte en un solo número.
# 
# ### Desarrollo
# **Agregaciones.** Resumen muchas filas en un valor: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. `COUNT(*)` cuenta filas; `COUNT(col)` **ignora los NULL**. Se combinan con `WHERE` para resumir solo una parte y con `ROUND(x, n)`.
# 
# ```sql
# SELECT COUNT(*) AS pedidos,
#        SUM(total) AS ingreso,
#        ROUND(AVG(total), 2) AS ticket_medio,
#        MIN(total), MAX(total)
# FROM pedidos
# WHERE fecha >= '2026-01-01';
# ```
# 
# ### Sintaxis clave
# 
# ```sql
# COUNT(*)
# SUM(col)
# AVG(col)
# MIN(col)
# MAX(col)
# ROUND(x, 2)
# ```
# 


ejecutar("sql", r'''SELECT COUNT(*) AS total_clientes FROM clientes;
SELECT SUM(precio) AS suma, AVG(precio) AS promedio, MAX(precio) AS mas_caro FROM productos;
SELECT ROUND(AVG(edad), 1) AS edad_media FROM clientes WHERE ciudad = 'Quito';
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# total_clientes
# --------------
# 5
# suma | promedio | mas_caro
# --------------------------
# 1015 | 203 | 800
# edad_media
# ----------
# 32.5
# ```
# 
# </details>

# ### Ejercicios
# 1. Precio mínimo de los productos.
# 2. Número de pedidos.
# 3. ¿AVG ignora los NULL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT MIN(precio) FROM productos  →  15
# 2. SELECT COUNT(*) FROM pedidos  →  7
# 3. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función cuenta filas?
# - A) COUNT
# - B) SUM
# - C) AVG
# - D) MAX
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. COUNT devuelve la cantidad de filas.
# 
# </details>

# ## SQ1.5 · GROUP BY y HAVING
# 
# ### Explicado fácil
# GROUP BY es armar montoncitos por ciudad y luego resumir cada montón: cuántos clientes hay en Quito, cuántos en Guayaquil. HAVING es filtrar esos montones ya resumidos.
# 
# ### Desarrollo
# **GROUP BY.** Agrupa filas con el mismo valor para agregar **por grupo**. Toda columna del `SELECT` que no sea agregada debe aparecer en el `GROUP BY`. `WHERE` filtra filas **antes** de agrupar; `HAVING` filtra grupos **después**.
# 
# ```sql
# SELECT ciudad, COUNT(*) AS clientes
# FROM clientes
# GROUP BY ciudad
# HAVING COUNT(*) > 1
# ORDER BY clientes DESC;
# ```
# 
# **Orden lógico de ejecución:** `FROM` $\to$ `WHERE` $\to$ `GROUP BY` $\to$ `HAVING` $\to$ `SELECT` $\to$ `ORDER BY` $\to$ `LIMIT`. Por eso un alias del `SELECT` no se puede usar en el `WHERE`.
# 
# #### 💬 Conversación de estudio: «Mi primera consulta»
# 
# **Instructora Alicia:** SELECT nombre, precio FROM productos WHERE precio > 10 ORDER BY precio DESC;
# 
# **Alumno Pedro:** Filtra por precio y ordena de mayor a menor. ¿Y para contar por categoría?
# 
# **Alicia:** SELECT categoria, COUNT(*) FROM productos GROUP BY categoria; y con HAVING filtras los grupos, por ejemplo los que tengan más de 5 productos.
# 
# ### Sintaxis clave
# 
# ```sql
# GROUP BY col
# HAVING COUNT(*) > 1
# orden: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY
# ```
# 


ejecutar("sql", r'''SELECT ciudad, COUNT(*) AS clientes, ROUND(AVG(edad), 1) AS edad_media FROM clientes GROUP BY ciudad;
SELECT categoria, SUM(precio) AS total FROM productos GROUP BY categoria HAVING SUM(precio) > 100;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ciudad | clientes | edad_media
# ------------------------------
# Cuenca | 1 | 22
# Guayaquil | 2 | 34.5
# Quito | 2 | 32.5
# categoria | total
# -----------------
# Hogar | 180
# Tecnología | 815
# ```
# 
# </details>

# ### Ejercicios
# 1. Número de productos por categoría.
# 2. ¿WHERE o HAVING filtra antes de agrupar?
# 3. Ciudades con más de 1 cliente.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT categoria, COUNT(*) FROM productos GROUP BY categoria  →  Hogar | 2 ; Papelería | 1 ; Tecnología | 2
# 2. WHERE
# 3. SELECT ciudad FROM clientes GROUP BY ciudad HAVING COUNT(*) > 1  →  Guayaquil ; Quito
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué cláusula filtra grupos ya agrupados?
# - A) DISTINCT
# - B) WHERE
# - C) HAVING
# - D) LIMIT
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. HAVING se aplica después de GROUP BY.
# 
# </details>

# # Bloque SQ2

# ## SQ2.1 · JOIN: unir tablas
# 
# ### Explicado fácil
# Los datos están repartidos en cajones distintos: en uno los clientes y en otro los pedidos. JOIN es poner una cinta que une a cada pedido con su cliente, usando el número de identificación que comparten.
# 
# ### Desarrollo
# **JOIN.** Combina filas de dos tablas con una condición `ON`, normalmente **clave primaria** contra **clave foránea**. `INNER JOIN` devuelve solo las filas que coinciden en ambas.
# 
# ```sql
# SELECT c.nombre, p.fecha, p.total
# FROM clientes c
# INNER JOIN pedidos p ON p.cliente_id = c.id
# ORDER BY p.fecha;
# ```
# 
# Los alias (`c`, `p`) abrevian. Se pueden encadenar varios `JOIN`. **Error grave:** olvidar la condición `ON` genera un producto cartesiano (cada fila con todas las de la otra tabla).
# 
# ### Sintaxis clave
# 
# ```sql
# FROM a INNER JOIN b ON a.id = b.a_id
# alias: clientes c
# encadenar JOIN
# ```
# 


ejecutar("sql", r'''SELECT c.nombre AS cliente, pr.nombre AS producto, p.cantidad
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
ORDER BY p.id;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# cliente | producto | cantidad
# -----------------------------
# Ana | Laptop | 1
# Ana | Mouse | 2
# Luis | Escritorio | 1
# María | Silla | 2
# María | Libro | 5
# Sofía | Mouse | 1
# Luis | Laptop | 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace INNER JOIN?
# 2. ¿Qué es una clave foránea?
# 3. Pedidos con el nombre del cliente (solo nombre y cantidad).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve solo filas que coinciden en ambas tablas
# 2. Una columna que apunta a la clave primaria de otra tabla
# 3. SELECT c.nombre, p.cantidad FROM pedidos p JOIN clientes c ON c.id = p.cliente_id ORDER BY p.id  →  Ana | 1 ; Ana | 2 ; Luis | 1 ; María | 2 ; María | 5 ; Sofía | 1 ; Luis | 1
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué condición une las tablas en un JOIN?
# - A) HAVING
# - B) ON
# - C) BY
# - D) WHERE
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. ON indica qué columnas se corresponden.
# 
# </details>

# ## SQ2.2 · LEFT JOIN y valores nulos
# 
# ### Explicado fácil
# LEFT JOIN es decir 'muéstrame todos los clientes, tengan pedidos o no'. A los que no tienen pedido les pone un espacio vacío (NULL). Sirve para descubrir quién no compró.
# 
# ### Desarrollo
# **LEFT JOIN.** Conserva **todas** las filas de la tabla izquierda y rellena con `NULL` si no hay coincidencia. `RIGHT JOIN` hace lo contrario; `FULL JOIN` conserva ambas.
# 
# ```sql
# -- clientes que nunca compraron
# SELECT c.nombre
# FROM clientes c
# LEFT JOIN pedidos p ON p.cliente_id = c.id
# WHERE p.id IS NULL;
# 
# SELECT c.nombre, COALESCE(SUM(p.total), 0) AS gastado
# FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id
# GROUP BY c.nombre;
# ```
# 
# `COALESCE(col, valor)` reemplaza `NULL` por un valor.
# 
# ### Sintaxis clave
# 
# ```sql
# LEFT JOIN … ON …
# WHERE b.id IS NULL
# COALESCE(col, 0)
# ```
# 


ejecutar("sql", r'''SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id, c.nombre
ORDER BY c.id;
SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id WHERE p.id IS NULL;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | pedidos
# ----------------
# Ana | 2
# Luis | 2
# María | 2
# Pedro | 0
# Sofía | 1
# nombre
# ------
# Pedro
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué valor aparece cuando no hay coincidencia?
# 2. ¿Cómo reemplazas NULL por 0?
# 3. Clientes sin pedidos (nombre).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. NULL
# 2. COALESCE(col, 0)
# 3. SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id WHERE p.id IS NULL  →  Pedro
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de JOIN conserva todas las filas de la tabla izquierda?
# - A) INNER JOIN
# - B) CROSS JOIN
# - C) SELF JOIN
# - D) LEFT JOIN
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. LEFT JOIN no pierde filas de la izquierda.
# 
# </details>

# ## SQ2.3 · INSERT, UPDATE y DELETE
# 
# ### Explicado fácil
# Hasta aquí solo mirábamos el archivero; ahora lo modificamos: INSERT agrega una hoja nueva, UPDATE corrige un dato y DELETE rompe una hoja. DELETE sin condición es como vaciar el cajón entero: ¡cuidado!
# 
# ### Desarrollo
# **Modificar datos.**
# 
# ```sql
# INSERT INTO clientes (nombre, ciudad) VALUES ('Eva', 'Cuenca');
# UPDATE productos SET precio = precio * 1.10 WHERE categoria = 'Laptops';
# DELETE FROM pedidos WHERE total = 0;
# ```
# 
# **Peligro:** sin `WHERE`, `UPDATE` y `DELETE` afectan **toda** la tabla. En producción: primero un `SELECT` con la misma condición para ver qué se afectará, y usar **transacciones** (`BEGIN`, `COMMIT`, `ROLLBACK`) para poder deshacer.
# 
# ### Sintaxis clave
# 
# ```sql
# INSERT INTO t (a,b) VALUES (…)
# UPDATE t SET a=… WHERE …
# DELETE FROM t WHERE …
# BEGIN / COMMIT / ROLLBACK
# ```
# 


ejecutar("sql", r'''INSERT INTO clientes (id, nombre, ciudad, edad) VALUES (6, 'Carlos', 'Loja', 45);
UPDATE clientes SET ciudad = 'Quito' WHERE nombre = 'Pedro';
DELETE FROM clientes WHERE id = 6;
SELECT id, nombre, ciudad FROM clientes ORDER BY id;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | nombre | ciudad
# --------------------
# 1 | Ana | Guayaquil
# 2 | Luis | Quito
# 3 | María | Guayaquil
# 4 | Pedro | Quito
# 5 | Sofía | Quito
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comando cambia datos existentes?
# 2. ¿Para qué sirve ROLLBACK?
# 3. ¿Qué verificas antes de un DELETE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. UPDATE
# 2. Para deshacer los cambios de una transacción
# 3. Con un SELECT de la misma condición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué pasa si ejecutas DELETE FROM clientes sin WHERE?
# - A) Borra una fila
# - B) Borra todas las filas
# - C) Da error siempre
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Sin WHERE se aplica a toda la tabla.
# 
# </details>

# ## SQ2.4 · Crear tablas, tipos y claves
# 
# ### Explicado fácil
# Antes de guardar datos hay que diseñar el cajón: qué columnas tendrá y qué se permite escribir en cada una. Una clave primaria es como la cédula: identifica a cada fila de forma única.
# 
# ### Desarrollo
# **Definir estructura.**
# 
# ```sql
# CREATE TABLE pedidos (
#   id         INTEGER PRIMARY KEY,
#   cliente_id INTEGER NOT NULL,
#   fecha      DATE DEFAULT CURRENT_DATE,
#   total      DECIMAL(10,2) CHECK (total >= 0),
#   FOREIGN KEY (cliente_id) REFERENCES clientes(id)
# );
# ```
# 
# Tipos comunes: `INTEGER`, `REAL`/`DECIMAL`, `TEXT`/`VARCHAR`, `DATE`, `BOOLEAN`. Restricciones: `PRIMARY KEY` (identificador único), `NOT NULL`, `UNIQUE`, `DEFAULT`, `FOREIGN KEY`. `ALTER TABLE` modifica y `DROP TABLE` elimina.
# 
# ### Sintaxis clave
# 
# ```sql
# CREATE TABLE t (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL)
# FOREIGN KEY
# ALTER TABLE
# DROP TABLE
# ```
# 


ejecutar("sql", r'''CREATE TABLE empleados (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL,
  sueldo REAL DEFAULT 500
);
INSERT INTO empleados (id, nombre) VALUES (1, 'Rosa');
SELECT * FROM empleados;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | nombre | sueldo
# --------------------
# 1 | Rosa | 500
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve NOT NULL?
# 2. ¿Qué hace FOREIGN KEY?
# 3. ¿Qué comando elimina una tabla?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que la columna sea obligatoria
# 2. Relaciona una columna con la clave de otra tabla
# 3. DROP TABLE
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué restricción identifica de forma única cada fila?
# - A) CHECK
# - B) UNIQUE
# - C) PRIMARY KEY
# - D) DEFAULT
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. PRIMARY KEY es el identificador de la fila.
# 
# </details>

# ## SQ2.5 · Subconsultas
# 
# ### Explicado fácil
# Una subconsulta es una pregunta dentro de otra pregunta: 'dime los productos más caros que el precio promedio'. Primero se calcula el promedio y luego se compara.
# 
# ### Desarrollo
# **Subconsultas.** Un `SELECT` dentro de otro. Puede devolver un valor (con `=`, `>`), una lista (`IN`, `NOT IN`, `ANY`) o una tabla (en `FROM`). `EXISTS` comprueba si hay resultados.
# 
# ```sql
# SELECT nombre, precio FROM productos
# WHERE precio > (SELECT AVG(precio) FROM productos);   -- sobre el promedio
# 
# SELECT nombre FROM clientes
# WHERE id IN (SELECT cliente_id FROM pedidos WHERE total > 500);
# ```
# 
# Muchas pueden reescribirse con `JOIN`; elige la forma más legible y con buen rendimiento.
# 
# #### 💬 Conversación de estudio: «Unir tablas»
# 
# **Analista Ximena:** INNER JOIN trae solo las filas que coinciden en ambas tablas; LEFT JOIN conserva todas las de la izquierda y pone NULL donde no hay coincidencia.
# 
# **Compañero Daniel:** ¿Y para modificar?
# 
# **Ximena:** INSERT agrega, UPDATE cambia y DELETE borra, y siempre con WHERE, o cambias toda la tabla. Las claves primarias y foráneas mantienen la integridad.
# 
# ### Sintaxis clave
# 
# ```sql
# WHERE col > (SELECT AVG(col) FROM t)
# WHERE id IN (SELECT …)
# EXISTS (SELECT …)
# ```
# 


ejecutar("sql", r'''SELECT nombre, precio FROM productos WHERE precio > (SELECT AVG(precio) FROM productos);
SELECT nombre FROM clientes WHERE id IN (SELECT cliente_id FROM pedidos WHERE cantidad >= 2);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | precio
# ---------------
# Laptop | 800
# nombre
# ------
# Ana
# María
# ```
# 
# </details>

# ### Ejercicios
# 1. Clientes con edad mayor al promedio.
# 2. ¿Qué devuelve EXISTS?
# 3. ¿Se puede usar una subconsulta en FROM?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT nombre FROM clientes WHERE edad > (SELECT AVG(edad) FROM clientes)  →  Luis ; María
# 2. Verdadero si la subconsulta tiene filas
# 3. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se llama un SELECT dentro de otro?
# - A) Subconsulta
# - B) Vista
# - C) Índice
# - D) Alias
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es una subconsulta o consulta anidada.
# 
# </details>

# # Bloque SQ3

# ## SQ3.1 · CASE, texto y fechas
# 
# ### Explicado fácil
# CASE es un 'si... entonces...' dentro de la consulta, como un semáforo que según el valor pone verde, amarillo o rojo. También hay herramientas para cortar texto y trabajar con fechas.
# 
# ### Desarrollo
# **CASE.** Crea columnas calculadas con lógica.
# 
# ```sql
# SELECT nombre,
#        CASE WHEN precio >= 500 THEN 'alto'
#             WHEN precio >= 100 THEN 'medio'
#             ELSE 'bajo' END AS rango,
#        UPPER(nombre) AS mayus, LENGTH(nombre) AS largo
# FROM productos;
# ```
# 
# Texto: `UPPER`, `LOWER`, `LENGTH`, `SUBSTR`, `REPLACE`, concatenación `||` (SQLite, PostgreSQL) o `CONCAT` (MySQL). Fechas: `strftime` (SQLite); `EXTRACT`, `DATE_TRUNC`, `DATEDIFF` en otros motores. Los nombres cambian entre motores; la idea es la misma.
# 
# ### Sintaxis clave
# 
# ```sql
# CASE WHEN … THEN … ELSE … END
# UPPER()
# SUBSTR(t, i, n)
# strftime('%m', fecha)
# ```
# 


ejecutar("sql", r'''SELECT nombre, precio,
  CASE WHEN precio >= 100 THEN 'Caro' WHEN precio >= 20 THEN 'Medio' ELSE 'Barato' END AS rango
FROM productos;
SELECT UPPER(nombre) AS nombre, LENGTH(nombre) AS letras FROM clientes WHERE ciudad = 'Quito';
SELECT strftime('%m', fecha) AS mes, COUNT(*) AS pedidos FROM pedidos GROUP BY mes;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | precio | rango
# -----------------------
# Laptop | 800 | Caro
# Mouse | 15 | Barato
# Escritorio | 120 | Caro
# Silla | 60 | Medio
# Libro | 20 | Medio
# nombre | letras
# ---------------
# LUIS | 4
# SOFíA | 5
# mes | pedidos
# -------------
# 01 | 2
# 02 | 2
# 03 | 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace LOWER('ABC')?
# 2. ¿Cómo cierras un CASE?
# 3. ¿Los nombres de funciones de fecha son iguales en todos los motores?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve 'abc'
# 2. Con END
# 3. No, cambian según el motor
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué estructura implementa 'si... entonces... sino' en SQL?
# - A) IF GOTO
# - B) SWITCH
# - C) LOOP
# - D) CASE WHEN
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. CASE WHEN permite lógica condicional en la consulta.
# 
# </details>

# ## SQ3.2 · CTE: consultas por pasos con WITH
# 
# ### Explicado fácil
# Una CTE es dividir un problema grande en pasos con nombre, como una receta con mise en place: 'primero preparo la salsa, luego armo el plato'. Hace que la consulta se lea de arriba hacia abajo.
# 
# ### Desarrollo
# **CTE (`WITH`).** Define una tabla temporal con nombre que existe solo durante la consulta; se pueden definir varias separadas por comas. Mejora la legibilidad frente a subconsultas anidadas.
# 
# ```sql
# WITH ventas AS (
#   SELECT cliente_id, SUM(total) AS gastado FROM pedidos GROUP BY cliente_id
# ), top AS (
#   SELECT * FROM ventas WHERE gastado > 1000
# )
# SELECT c.nombre, t.gastado
# FROM top t JOIN clientes c ON c.id = t.cliente_id;
# ```
# 
# Piensa la consulta **por pasos**, cada CTE resuelve un subproblema.
# 
# ### Sintaxis clave
# 
# ```sql
# WITH t AS (SELECT …) SELECT … FROM t
# varias CTE separadas por comas
# ```
# 


ejecutar("sql", r'''WITH totales AS (
  SELECT p.cliente_id, SUM(p.cantidad * pr.precio) AS gasto
  FROM pedidos p JOIN productos pr ON pr.id = p.producto_id
  GROUP BY p.cliente_id
)
SELECT c.nombre, t.gasto FROM totales t JOIN clientes c ON c.id = t.cliente_id ORDER BY t.gasto DESC;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | gasto
# --------------
# Luis | 920
# Ana | 830
# María | 220
# Sofía | 15
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuál es la ventaja principal de una CTE?
# 2. ¿Una CTE queda guardada para siempre?
# 3. ¿Para qué sirve una CTE recursiva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Legibilidad: separa el problema en pasos
# 2. No, solo vive durante la consulta
# 3. Para recorrer jerarquías
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra inicia una CTE?
# - A) WITH
# - B) CTE
# - C) TEMP
# - D) LET
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se escribe WITH nombre AS (...).
# 
# </details>

# ## SQ3.3 · Funciones de ventana
# 
# ### Explicado fácil
# Una función de ventana te deja mirar al grupo sin perder las filas, como poner a cada alumno su posición en la clase sin quitarlo de la lista. Sirve para rankings, acumulados y comparar con la fila anterior.
# 
# ### Desarrollo
# **Funciones de ventana.** Calculan sobre un conjunto de filas relacionadas (la *ventana*) **sin colapsarlas**, a diferencia de `GROUP BY`. Forma: `función() OVER (PARTITION BY … ORDER BY …)`.
# 
# ```sql
# SELECT cliente_id, fecha, total,
#        ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY fecha) AS n,
#        SUM(total)   OVER (PARTITION BY cliente_id ORDER BY fecha) AS acumulado,
#        LAG(total)   OVER (PARTITION BY cliente_id ORDER BY fecha) AS anterior
# FROM pedidos;
# ```
# 
# `ROW_NUMBER`, `RANK`, `DENSE_RANK` numeran; `SUM() OVER` da acumulados; `LAG`/`LEAD` miran la fila anterior o siguiente.
# 
# ### Sintaxis clave
# 
# ```sql
# ROW_NUMBER() OVER (ORDER BY x)
# RANK()
# SUM(x) OVER (PARTITION BY y ORDER BY z)
# LAG(x)
# ```
# 


ejecutar("sql", r'''SELECT nombre, categoria, precio,
  RANK() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto
FROM productos;
SELECT id, cantidad, SUM(cantidad) OVER (ORDER BY id) AS acumulado FROM pedidos;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | categoria | precio | puesto
# ------------------------------------
# Escritorio | Hogar | 120 | 1
# Silla | Hogar | 60 | 2
# Libro | Papelería | 20 | 1
# Laptop | Tecnología | 800 | 1
# Mouse | Tecnología | 15 | 2
# id | cantidad | acumulado
# -------------------------
# 1 | 1 | 1
# 2 | 2 | 3
# 3 | 1 | 4
# 4 | 2 | 6
# 5 | 5 | 11
# 6 | 1 | 12
# 7 | 1 | 13
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay con GROUP BY?
# 2. ¿Qué función da la fila anterior?
# 3. ¿Qué hace PARTITION BY?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las ventanas conservan todas las filas
# 2. LAG
# 3. Reinicia el cálculo en cada grupo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué cláusula define la ventana de una función de ventana?
# - A) WINDOW BY
# - B) GROUP
# - C) FRAME
# - D) OVER
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. OVER define sobre qué filas se calcula.
# 
# </details>

# ## SQ3.4 · Índices y rendimiento
# 
# ### Explicado fácil
# Un índice es el índice alfabético al final de un libro: en vez de leer todas las páginas, vas directo al tema. Acelera las búsquedas, pero ocupa espacio y hace más lentas las escrituras.
# 
# ### Desarrollo
# **Índices.** Estructura (normalmente un árbol B) que acelera las consultas sobre una columna.
# 
# ```sql
# CREATE INDEX idx_pedidos_cliente ON pedidos(cliente_id);
# EXPLAIN QUERY PLAN SELECT * FROM pedidos WHERE cliente_id = 7;
# ```
# 
# Conviene indexar columnas de `WHERE`, `JOIN` y `ORDER BY` con **muchos valores distintos**. Costo: ocupan espacio y hacen más lentas las escrituras. Evita `SELECT *` en consultas grandes, filtra temprano y **no apliques funciones sobre la columna indexada** en el `WHERE`.
# 
# ### Sintaxis clave
# 
# ```sql
# CREATE INDEX idx ON t(col)
# EXPLAIN QUERY PLAN …
# evitar SELECT *
# evitar funciones sobre columnas filtradas
# ```
# 


ejecutar("sql", r'''CREATE INDEX idx_pedidos_cliente ON pedidos(cliente_id);
EXPLAIN QUERY PLAN SELECT * FROM pedidos WHERE cliente_id = 3;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | parent | notused | detail
# ------------------------------
# 3 | 0 | 0 | SEARCH pedidos USING INDEX idx_pedidos_cliente (cliente_id=?)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué desventaja tiene indexar demasiado?
# 2. ¿Qué comando muestra el plan de ejecución?
# 3. ¿Conviene indexar una columna con solo 2 valores distintos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ocupa espacio y hace más lentas las escrituras
# 2. EXPLAIN
# 3. Normalmente no
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve un índice?
# - A) Para acelerar búsquedas
# - B) Para duplicar datos
# - C) Para borrar filas
# - D) Para crear tablas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Acelera lecturas sobre las columnas indexadas.
# 
# </details>

# ## SQ3.5 · Diseño y normalización
# 
# ### Explicado fácil
# Normalizar es no repetir información: en lugar de escribir la dirección del cliente en cada pedido, guardas al cliente una vez y los pedidos apuntan a él. Así, si cambia de dirección, la cambias en un solo lugar.
# 
# ### Desarrollo
# **Normalización.** Organiza las tablas para evitar redundancia y errores.
# 
# - **1FN:** valores atómicos, sin listas en una celda.
# - **2FN:** cada columna depende de **toda** la clave.
# - **3FN:** sin dependencias entre columnas que no son clave.
# 
# **Relaciones.** Uno a muchos (cliente–pedidos) y muchos a muchos (se resuelve con una **tabla intermedia**, por ejemplo `pedido_items(pedido_id, producto_id, cantidad)`). En analítica se usan modelos desnormalizados tipo **estrella** (hechos y dimensiones).
# 
# ### Sintaxis clave
# 
# ```sql
# 1FN atómico
# 2FN dependencia total de la clave
# 3FN sin dependencias transitivas
# uno a muchos
# muchos a muchos → tabla intermedia
# ```
# 


ejecutar("sql", r'''-- Relación muchos a muchos: pedidos conecta clientes y productos
SELECT c.nombre, COUNT(DISTINCT p.producto_id) AS productos_distintos
FROM clientes c JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.nombre ORDER BY c.nombre;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# nombre | productos_distintos
# ----------------------------
# Ana | 2
# Luis | 2
# María | 2
# Sofía | 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo se resuelve una relación muchos a muchos?
# 2. ¿Qué pide la 1FN?
# 3. ¿Qué es un esquema en estrella?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con una tabla intermedia
# 2. Valores atómicos en cada celda
# 3. Una tabla de hechos rodeada de tablas de dimensiones
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué objetivo tiene la normalización?
# - A) Cifrar datos
# - B) Hacer tablas más grandes
# - C) Evitar datos repetidos e inconsistencias
# - D) Borrar índices
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Reduce la redundancia.
# 
# </details>

# ## SQ3.6 · Proyecto: reporte de ventas
# 
# ### Explicado fácil
# Ahora respondes preguntas reales del negocio: ¿quién gasta más? ¿qué producto se vende más? ¿cuánto se vendió por ciudad? Es combinar JOIN, GROUP BY y ordenar para dar respuestas.
# 
# ### Desarrollo
# **Reporte por capas.** (1) Unir las tablas necesarias; (2) calcular métricas (`ingreso = cantidad * precio`); (3) agrupar por dimensiones (ciudad, categoría, mes); (4) ordenar; (5) **verificar** con totales conocidos.
# 
# ```sql
# SELECT c.ciudad, pr.categoria,
#        SUM(i.cantidad * pr.precio) AS ingreso
# FROM pedido_items i
# JOIN pedidos p   ON p.id  = i.pedido_id
# JOIN clientes c  ON c.id  = p.cliente_id
# JOIN productos pr ON pr.id = i.producto_id
# GROUP BY c.ciudad, pr.categoria
# ORDER BY ingreso DESC;
# ```
# 
# Buenas prácticas: nombres claros, formato consistente, comentarios y consultas parametrizadas.
# 
# #### 💬 Conversación de estudio: «SQL para análisis»
# 
# **Analista Carla:** Con WITH creo pasos legibles, las CTE, en lugar de subconsultas anidadas.
# 
# **Mentor Hugo:** ¿Y un ranking por categoría?
# 
# **Carla:** ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY ventas DESC). Y los índices aceleran las búsquedas, aunque hacen más lenta la escritura.
# 
# ### Sintaxis clave
# 
# ```sql
# ingreso = cantidad * precio
# GROUP BY dimensión
# ORDER BY métrica DESC
# verificar totales
# ```
# 


ejecutar("sql", r'''SELECT c.ciudad, pr.categoria, SUM(p.cantidad * pr.precio) AS ingresos
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
GROUP BY c.ciudad, pr.categoria
ORDER BY ingresos DESC;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ciudad | categoria | ingresos
# -----------------------------
# Guayaquil | Tecnología | 830
# Quito | Tecnología | 815
# Guayaquil | Hogar | 120
# Quito | Hogar | 120
# Guayaquil | Papelería | 100
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuánto se vendió en total?
# 2. ¿Qué dimensiones usamos en el reporte?
# 3. ¿Cómo verificas que el reporte es correcto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SELECT SUM(p.cantidad * pr.precio) AS total FROM pedidos p JOIN productos pr ON pr.id = p.producto_id  →  1985
# 2. Ciudad y categoría
# 3. Comparando sus totales con un resultado conocido
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se calcula el ingreso de un pedido?
# - A) cantidad − precio
# - B) precio + cantidad
# - C) cantidad × precio
# - D) precio / cantidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ingreso = unidades vendidas por precio unitario.
# 
# </details>

# # Bloque SQ4

# ## SQ4.1 · Transacciones y ACID
# 
# ### Explicado fácil
# Una transacción es un paquete de pasos que se cumplen todos o ninguno, como una transferencia bancaria: si se descuenta de una cuenta, también debe abonarse a la otra. Si algo falla a la mitad, se deshace todo.
# 
# ### Desarrollo
# **ACID.** *Atomicidad* (todo o nada), *Consistencia* (respeta las reglas), *Aislamiento* (las transacciones concurrentes no se estorban), *Durabilidad* (lo confirmado no se pierde).
# 
# ```sql
# BEGIN;
# UPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;
# UPDATE cuentas SET saldo = saldo + 100 WHERE id = 2;
# COMMIT;      -- o ROLLBACK si algo falla
# ```
# 
# Niveles de aislamiento (`READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`) equilibran seguridad y velocidad; evitan lecturas sucias, no repetibles y fantasmas. Un **deadlock** ocurre cuando dos transacciones se esperan mutuamente.
# 
# ### Sintaxis clave
# 
# ```sql
# BEGIN
# COMMIT
# ROLLBACK
# ACID
# niveles de aislamiento
# deadlock
# ```
# 


ejecutar("sql", r'''CREATE TABLE cuentas (id INTEGER PRIMARY KEY, titular TEXT, saldo REAL);
INSERT INTO cuentas VALUES (1, 'Ana', 100), (2, 'Luis', 50);
BEGIN;
UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 30 WHERE id = 2;
COMMIT;
SELECT titular, saldo FROM cuentas ORDER BY id;
BEGIN;
UPDATE cuentas SET saldo = 0 WHERE id = 1;
ROLLBACK;
SELECT titular, saldo FROM cuentas ORDER BY id
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# titular | saldo
# ---------------
# Ana | 70
# Luis | 80
# titular | saldo
# ---------------
# Ana | 70
# Luis | 80
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ROLLBACK?
# 2. ¿Qué es un deadlock?
# 3. ¿Qué significa la D de ACID?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Deshace los cambios de la transacción
# 2. Dos transacciones que se esperan mutuamente
# 3. Durabilidad: lo confirmado no se pierde
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué garantiza la Atomicidad?
# - A) Velocidad
# - B) Orden alfabético
# - C) Copias de seguridad
# - D) Que la transacción se complete toda o nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Todo o nada.
# 
# </details>

# ## SQ4.2 · Vistas y tablas temporales
# 
# ### Explicado fácil
# Una vista es una ventana con nombre hacia una consulta: guarda la pregunta, no las respuestas. Así tu equipo reutiliza la misma lógica y no cada quien escribe la suya.
# 
# ### Desarrollo
# **Vistas.** `CREATE VIEW nombre AS SELECT …` guarda una consulta que se ejecuta cada vez que se consulta la vista. Sirve para simplificar consultas, reutilizar lógica y **restringir columnas** visibles.
# 
# ```sql
# CREATE VIEW ingresos_por_ciudad AS
# SELECT c.ciudad, SUM(p.total) AS ingreso
# FROM clientes c JOIN pedidos p ON p.cliente_id = c.id
# GROUP BY c.ciudad;
# ```
# 
# Las **vistas materializadas** (PostgreSQL, Oracle) guardan el resultado y se refrescan. Las **tablas temporales** (`CREATE TEMP TABLE`) existen solo durante la sesión y dividen procesos largos en pasos.
# 
# ### Sintaxis clave
# 
# ```sql
# CREATE VIEW v AS SELECT …
# DROP VIEW
# vista materializada
# CREATE TEMP TABLE
# ```
# 


ejecutar("sql", r'''CREATE VIEW ingresos_por_ciudad AS
SELECT c.ciudad, SUM(p.cantidad * pr.precio) AS ingresos
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN productos pr ON pr.id = p.producto_id
GROUP BY c.ciudad;
SELECT * FROM ingresos_por_ciudad ORDER BY ingresos DESC
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ciudad | ingresos
# -----------------
# Guayaquil | 1050
# Quito | 935
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ventaja da una vista?
# 2. ¿Qué es una vista materializada?
# 3. ¿Cuánto vive una tabla temporal?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reutilizar y simplificar lógica, y limitar columnas visibles
# 2. Una vista que guarda el resultado y se refresca
# 3. Durante la sesión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué guarda una vista?
# - A) Los índices
# - B) Los datos
# - C) La consulta
# - D) Una copia de la tabla
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Una vista guarda la definición de la consulta.
# 
# </details>

# ## SQ4.3 · CTE recursivas
# 
# ### Explicado fácil
# Una consulta recursiva se llama a sí misma, como las muñecas rusas: abres una y aparece otra dentro. Sirve para recorrer organigramas, categorías con subcategorías o rutas.
# 
# ### Desarrollo
# **CTE recursiva.** `WITH RECURSIVE` tiene dos partes unidas con `UNION ALL`: la **ancla** (punto de partida) y la parte **recursiva** (se une con el resultado anterior), y repite hasta que no aparecen filas nuevas. Usos: jerarquías (jefe–empleado), secuencias de números o fechas, grafos.
# 
# ```sql
# WITH RECURSIVE n(i) AS (
#   SELECT 1
#   UNION ALL
#   SELECT i + 1 FROM n WHERE i < 5       -- condición de parada
# )
# SELECT i FROM n;                         -- 1 2 3 4 5
# ```
# 
# Siempre garantiza que termine (condición de parada o límite de profundidad).
# 
# ### Sintaxis clave
# 
# ```sql
# WITH RECURSIVE t AS (ancla UNION ALL recursiva) SELECT …
# condición de parada
# jerarquías
# ```
# 


ejecutar("sql", r'''WITH RECURSIVE numeros(n) AS (
  SELECT 1
  UNION ALL
  SELECT n + 1 FROM numeros WHERE n < 5
)
SELECT n, n * n AS cuadrado FROM numeros
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# n | cuadrado
# ------------
# 1 | 1
# 2 | 4
# 3 | 9
# 4 | 16
# 5 | 25
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve una consulta recursiva?
# 2. ¿Cómo se evita un bucle infinito?
# 3. ¿Qué operador une ancla y recursión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para recorrer jerarquías y generar secuencias
# 2. Con una condición de parada
# 3. UNION ALL
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué dos partes tiene una CTE recursiva?
# - A) WHERE y HAVING
# - B) Ancla y parte recursiva
# - C) Vista y tabla
# - D) SELECT y DELETE
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Ancla más la parte que se repite.
# 
# </details>

# ## SQ4.4 · Funciones de ventana avanzadas
# 
# ### Explicado fácil
# Con LAG miras la fila anterior para comparar 'hoy contra ayer'; con acumulados ves cuánto llevas sumado; con NTILE repartes a todos en grupos iguales, como dividir a los alumnos en cuartiles.
# 
# ### Desarrollo
# **Ventanas avanzadas.** `LAG(col, n)` y `LEAD(col, n)` acceden a filas anteriores o siguientes. `SUM() OVER (ORDER BY …)` da acumulados; con `ROWS BETWEEN n PRECEDING AND CURRENT ROW` se definen medias móviles. También `FIRST_VALUE`, `LAST_VALUE`, `NTILE(n)`, `PERCENT_RANK`, `CUME_DIST`.
# 
# ```sql
# SELECT fecha, ventas,
#        ventas - LAG(ventas) OVER (ORDER BY fecha) AS cambio,
#        AVG(ventas) OVER (ORDER BY fecha
#             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS media_movil
# FROM ventas_diarias;
# ```
# 
# Son la clave de series de tiempo, rankings por grupo, crecimiento mes a mes y «top N por categoría».
# 
# ### Sintaxis clave
# 
# ```sql
# LAG(x) OVER (ORDER BY f)
# SUM(x) OVER (ORDER BY f ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
# NTILE(4)
# FIRST_VALUE
# ```
# 


ejecutar("sql", r'''SELECT fecha, cantidad,
  LAG(cantidad) OVER (ORDER BY fecha) AS anterior,
  SUM(cantidad) OVER (ORDER BY fecha) AS acumulado,
  ROUND(AVG(cantidad) OVER (ORDER BY fecha ROWS BETWEEN 1 PRECEDING AND CURRENT ROW), 2) AS media_movil
FROM pedidos ORDER BY fecha
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# fecha | cantidad | anterior | acumulado | media_movil
# ----------------------------------------
# 2026-01-10 | 1 |  | 1 | 1
# 2026-01-12 | 2 | 1 | 3 | 1.5
# 2026-02-03 | 1 | 2 | 4 | 1.5
# 2026-02-15 | 2 | 1 | 6 | 1.5
# 2026-03-01 | 5 | 2 | 11 | 3.5
# 2026-03-09 | 1 | 5 | 12 | 3
# 2026-03-20 | 1 | 1 | 13 | 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace NTILE(4)?
# 2. ¿Cómo calculas una media móvil?
# 3. ¿Qué calcula SUM() OVER (ORDER BY f)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Divide las filas en 4 grupos de tamaño similar
# 2. AVG con ROWS BETWEEN n PRECEDING AND CURRENT ROW
# 3. Un acumulado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función devuelve el valor de la fila anterior?
# - A) NTILE
# - B) LEAD
# - C) LAG
# - D) FIRST_VALUE
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. LAG mira hacia atrás.
# 
# </details>

# ## SQ4.5 · UPSERT, triggers y restricciones
# 
# ### Explicado fácil
# Un upsert es 'inserta si no existe, actualiza si ya existe' en un solo paso. Un trigger es una alarma automática: cuando ocurre un cambio en una tabla, la base ejecuta otra acción por sí sola.
# 
# ### Desarrollo
# **Upsert.** Insertar o actualizar de forma atómica: `INSERT … ON CONFLICT(id) DO UPDATE SET …` (SQLite, PostgreSQL) o `MERGE` (SQL Server, Oracle).
# 
# ```sql
# INSERT INTO stock (producto_id, cantidad) VALUES (1, 10)
# ON CONFLICT(producto_id) DO UPDATE SET cantidad = cantidad + excluded.cantidad;
# ```
# 
# **Triggers** (`BEFORE`/`AFTER INSERT/UPDATE/DELETE`) ejecutan lógica automática: auditoría, validaciones, historial. Úsalos con moderación porque ocultan lógica. **Restricciones:** `CHECK`, `UNIQUE`, `NOT NULL` y `FOREIGN KEY` con `ON DELETE CASCADE` o `RESTRICT` garantizan la integridad.
# 
# ### Sintaxis clave
# 
# ```sql
# INSERT … ON CONFLICT(id) DO UPDATE SET …
# MERGE
# CREATE TRIGGER
# CHECK
# ON DELETE CASCADE
# ```
# 


ejecutar("sql", r'''CREATE TABLE stock (producto TEXT PRIMARY KEY, cantidad INTEGER CHECK (cantidad >= 0));
CREATE TABLE auditoria (producto TEXT, nueva_cantidad INTEGER);
CREATE TRIGGER t_stock AFTER UPDATE ON stock BEGIN INSERT INTO auditoria VALUES (NEW.producto, NEW.cantidad); END;
INSERT INTO stock VALUES ('mouse', 10);
INSERT INTO stock VALUES ('mouse', 25) ON CONFLICT(producto) DO UPDATE SET cantidad = excluded.cantidad;
SELECT * FROM stock;
SELECT * FROM auditoria
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# producto | cantidad
# -------------------
# mouse | 25
# producto | nueva_cantidad
# -------------------------
# mouse | 25
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve CHECK?
# 2. ¿Qué desventaja tienen los triggers?
# 3. ¿Qué hace ON DELETE CASCADE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para exigir una regla sobre los valores de una columna
# 2. Ocultan lógica y dificultan depurar
# 3. Borra las filas hijas al borrar la fila padre
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace un upsert?
# - A) Inserta o actualiza según exista la fila
# - B) Borra la tabla
# - C) Ordena filas
# - D) Crea un índice
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Combina insert y update atómicamente.
# 
# </details>

# ## SQ4.6 · JSON y datos semiestructurados
# 
# ### Explicado fácil
# Hoy muchos datos llegan como JSON (una ficha con campos anidados). Las bases modernas pueden guardarlo y consultarlo sin tener que dividirlo en columnas.
# 
# ### Desarrollo
# **JSON en SQL.** PostgreSQL ofrece `JSONB`; MySQL y SQLite tienen funciones JSON; SQL Server usa `JSON_VALUE` y `OPENJSON`; BigQuery maneja `STRUCT` y `ARRAY`.
# 
# ```sql
# SELECT json_extract(datos, '$.color') AS color   -- SQLite
# FROM productos
# WHERE json_extract(datos, '$.talla') = 'M';
# -- PostgreSQL:  datos ->> 'color'
# ```
# 
# Operaciones típicas: extraer un campo, filtrar por un campo y **aplanar** arreglos en filas. JSON es útil para atributos variables; para datos muy consultados conviene columnas normales. En motores avanzados se pueden indexar campos JSON.
# 
# #### 💬 Conversación de estudio: «Transacciones»
# 
# **Ingeniero Marco:** Una transferencia debita una cuenta y acredita otra: debe hacerse todo o nada. Eso es una transacción con propiedades ACID.
# 
# **Analista Elisa:** ¿Y las vistas?
# 
# **Marco:** Guardan una consulta con nombre para simplificar el acceso. Las CTE recursivas recorren jerarquías, como organigramas.
# 
# ### Sintaxis clave
# 
# ```sql
# json_extract(col, '$.campo')
# col ->> 'campo'
# JSONB
# aplanar arreglos
# columnas vs JSON
# ```
# 


ejecutar("sql", r'''CREATE TABLE eventos (id INTEGER, datos TEXT);
INSERT INTO eventos VALUES (1, '{"usuario": "Ana", "accion": "compra", "total": 45.5}'), (2, '{"usuario": "Luis", "accion": "visita", "total": 0}');
SELECT id, json_extract(datos, '$.usuario') AS usuario, json_extract(datos, '$.total') AS total FROM eventos WHERE json_extract(datos, '$.accion') = 'compra'
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | usuario | total
# --------------------
# 1 | Ana | 45.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace json_extract?
# 2. ¿Qué tipo usa PostgreSQL para JSON eficiente?
# 3. ¿Se pueden indexar campos JSON?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Extrae un campo de un texto JSON
# 2. JSONB
# 3. Sí, en motores avanzados
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuándo conviene guardar JSON en una base relacional?
# - A) Siempre
# - B) Nunca
# - C) Para claves primarias
# - D) Para atributos variables o poco consultados
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Para datos flexibles; lo muy consultado va en columnas.
# 
# </details>

# # Bloque SQ5

# ## SQ5.1 · Optimización: índices compuestos y planes
# 
# ### Explicado fácil
# Un índice compuesto es un directorio ordenado primero por apellido y luego por nombre: sirve para buscar por apellido, o apellido y nombre, pero no solo por nombre. El orden de las columnas importa.
# 
# ### Desarrollo
# **Planes y rendimiento.** Se optimiza leyendo el plan (`EXPLAIN` / `EXPLAIN ANALYZE`). Reglas:
# 
# - Un **índice compuesto** sigue la regla del **prefijo izquierdo**: `(a, b, c)` sirve para filtros por `a`, `a,b` y `a,b,c`, no para `b` solo.
# - Un **índice cubriente** incluye todas las columnas de la consulta y evita leer la tabla.
# - Predicados **sargables**: `WHERE fecha >= '2026-01-01'` y no `WHERE YEAR(fecha) = 2026`.
# - Evitar `SELECT *`, usar `LIMIT` y filtrar antes de unir.
# 
# Más índices aceleran lecturas pero frenan escrituras: se miden.
# 
# ### Sintaxis clave
# 
# ```sql
# EXPLAIN
# índice compuesto (prefijo izquierdo)
# índice cubriente
# predicados sargables
# evitar SELECT *
# ```
# 


ejecutar("sql", r'''CREATE INDEX idx_ped ON pedidos(cliente_id, fecha);
EXPLAIN QUERY PLAN SELECT fecha FROM pedidos WHERE cliente_id = 3 AND fecha >= '2026-02-01';
EXPLAIN QUERY PLAN SELECT * FROM pedidos WHERE fecha >= '2026-02-01'
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | parent | notused | detail
# ------------------------------
# 2 | 0 | 0 | SEARCH pedidos USING COVERING INDEX idx_ped (cliente_id=? AND fecha>?)
# id | parent | notused | detail
# ------------------------------
# 2 | 0 | 0 | SCAN pedidos
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un índice cubriente?
# 2. ¿Por qué importa el orden de columnas en un índice compuesto?
# 3. ¿Qué desventaja tiene crear muchos índices?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno que contiene todas las columnas de la consulta
# 2. Porque solo sirve para prefijos izquierdos
# 3. Ralentizan las escrituras y ocupan espacio
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa un predicado 'sargable'?
# - A) Que es una subconsulta
# - B) Que usa funciones
# - C) Que puede usar un índice
# - D) Que es lento
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se puede resolver con un índice; evita funciones sobre la columna.
# 
# </details>

# ## SQ5.2 · Modelado dimensional y dimensiones lentas
# 
# ### Explicado fácil
# Para analizar, los datos se organizan distinto que para operar: una tabla central de hechos (las ventas) y dimensiones alrededor (quién, qué, cuándo, dónde). Y si un cliente se muda, queremos recordar dónde vivía cuando compró.
# 
# ### Desarrollo
# **Modelo dimensional (Kimball).** Esquema en **estrella**: una tabla de **hechos** con medidas numéricas y claves hacia las **dimensiones** (cliente, producto, fecha). Se define el **grano** (qué representa una fila de hechos). Las **claves sustitutas** evitan depender de claves de negocio.
# 
# **SCD** (dimensiones de cambio lento): *tipo 1* sobrescribe; *tipo 2* conserva el historial con fechas de vigencia y bandera de actual; *tipo 3* guarda el valor anterior en otra columna.
# 
# ```sql
# SELECT d.mes, p.categoria, SUM(f.importe)
# FROM hechos_ventas f
# JOIN dim_fecha d ON d.id = f.fecha_id
# JOIN dim_producto p ON p.id = f.producto_id
# GROUP BY d.mes, p.categoria;
# ```
# 
# ### Sintaxis clave
# 
# ```sql
# hechos + dimensiones
# grano
# claves sustitutas
# SCD tipo 1 / 2 / 3
# estrella
# ```
# 


ejecutar("sql", r'''CREATE TABLE dim_cliente (sk INTEGER PRIMARY KEY, id_cliente INTEGER, ciudad TEXT, desde TEXT, hasta TEXT, actual INTEGER);
INSERT INTO dim_cliente VALUES (1, 10, 'Quito', '2025-01-01', '2026-03-01', 0), (2, 10, 'Guayaquil', '2026-03-01', '9999-12-31', 1);
SELECT id_cliente, ciudad, desde, hasta FROM dim_cliente WHERE actual = 1;
SELECT ciudad FROM dim_cliente WHERE id_cliente = 10 AND '2025-06-15' >= desde AND '2025-06-15' < hasta
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id_cliente | ciudad | desde | hasta
# -----------------------------------
# 10 | Guayaquil | 2026-03-01 | 9999-12-31
# ciudad
# ------
# Quito
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el grano de una tabla de hechos?
# 2. ¿Para qué sirve una clave sustituta?
# 3. ¿Qué hace el SCD tipo 1?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Lo que representa exactamente una fila
# 2. Para independizar el modelo de las claves de negocio
# 3. Sobrescribe el valor sin guardar historial
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de SCD conserva todo el historial?
# - A) Tipo 3
# - B) Tipo 2
# - C) Tipo 0
# - D) Tipo 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El tipo 2 agrega una fila nueva por cada cambio.
# 
# </details>

# ## SQ5.3 · OLTP vs OLAP, particionamiento y réplicas
# 
# ### Explicado fácil
# Un sistema OLTP es la caja registradora (muchas operaciones pequeñas); uno OLAP es la oficina del gerente (pocas consultas enormes). Mezclarlos suele salir mal, por eso se separan.
# 
# ### Desarrollo
# **OLTP vs OLAP.**
# 
# | | OLTP | OLAP |
# |---|---|---|
# | Carga | transacciones cortas, muchas escrituras | análisis de gran volumen, lecturas masivas |
# | Modelo | normalizado | desnormalizado (estrella) |
# | Almacenamiento | por filas | columnar |
# | Motores | PostgreSQL, MySQL, SQL Server | BigQuery, Snowflake, Redshift, ClickHouse |
# 
# **Escalar:** índices, **particionamiento** (por fecha o región), **réplicas** de lectura, *sharding* (repartir datos entre servidores), caché y colas. El **teorema CAP** recuerda que, ante una partición de red, hay que elegir entre consistencia y disponibilidad.
# 
# ### Fórmulas y reglas
# 
# ```sql
# OLTP
# OLAP
# almacenamiento columnar
# particionamiento
# sharding
# réplicas
# CAP
# ```
# 

# ### Otro ejemplo
# 
# ```
# Comparación rápida:
#                  OLTP                    OLAP
# Ejemplo          Tienda en línea         Análisis de ventas
# Operaciones      Muchas, pequeñas        Pocas, enormes
# Modelo           Normalizado             Estrella / columnar
# Motor típico     PostgreSQL, MySQL       BigQuery, Snowflake
# Prioridad        Latencia y consistencia Velocidad de análisis
# ```

# ### Ejercicios
# 1. ¿Qué es el particionamiento?
# 2. ¿Para qué sirven las réplicas de lectura?
# 3. ¿Qué dice el teorema CAP?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dividir una tabla grande en partes (por fecha, región…)
# 2. Para repartir las consultas de lectura
# 3. Ante una partición de red hay que elegir entre consistencia y disponibilidad
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de sistema soporta miles de transacciones pequeñas por segundo?
# - A) OLAP
# - B) Data lake
# - C) BI
# - D) OLTP
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. OLTP está optimizado para transacciones.
# 
# </details>

# ## SQ5.4 · Seguridad en bases de datos
# 
# ### Explicado fácil
# Una base de datos guarda lo más valioso de una empresa. Se protege con llaves distintas para cada persona, cerrando las puertas que no se usan y revisando quién entró.
# 
# ### Desarrollo
# **Seguridad.** Mínimo privilegio con **roles** (`GRANT`/`REVOKE`); cuentas separadas para la aplicación y las personas; nunca usar el administrador en la aplicación; **consultas parametrizadas** contra la inyección SQL; cifrado en tránsito (TLS) y en reposo; enmascaramiento de datos sensibles (PII); seguridad por filas; auditoría de accesos; **copias de seguridad probadas** y restauración ensayada.
# 
# ```sql
# CREATE ROLE analista;
# GRANT SELECT ON ingresos_por_ciudad TO analista;
# REVOKE ALL ON clientes FROM analista;
# ```
# 
# Cumplir normas de protección de datos personales (en Ecuador, la LOPDP).
# 
# ### Sintaxis clave
# 
# ```sql
# GRANT / REVOKE
# roles
# parámetros
# TLS
# cifrado en reposo
# enmascarar PII
# auditoría
# backups
# ```
# 


ejecutar("sql", r'''-- PostgreSQL
CREATE ROLE analista LOGIN PASSWORD 'cambiar-esta-clave';
GRANT SELECT ON ventas, productos TO analista;
REVOKE ALL ON clientes FROM analista;

-- Vista que oculta datos sensibles
CREATE VIEW clientes_publico AS
SELECT id, ciudad FROM clientes;
GRANT SELECT ON clientes_publico TO analista;
''')


# ### Ejercicios
# 1. ¿Cómo se previene la inyección SQL?
# 2. ¿Para qué sirve REVOKE?
# 3. ¿Qué es PII?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con consultas parametrizadas
# 2. Para quitar permisos
# 3. Información personal identificable
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el mínimo privilegio?
# - A) Dar todos los permisos
# - B) No usar contraseñas
# - C) Usar un solo usuario
# - D) Dar solo los permisos necesarios
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Cada cuenta solo puede lo que necesita.
# 
# </details>

# ## SQ5.5 · ETL, ELT y calidad de datos
# 
# ### Explicado fácil
# Mover datos es fácil; confiar en ellos es lo difícil. La calidad se verifica con pruebas automáticas, igual que el software: ¿hay duplicados?, ¿faltan datos?, ¿los totales cuadran?
# 
# ### Desarrollo
# **ETL vs ELT.** ETL transforma **antes** de cargar; **ELT** carga primero al almacén y transforma allí con SQL (el enfoque moderno con *dbt*). Las transformaciones se organizan en capas: crudo (*raw*), limpio (*staging*) y de negocio (*marts*).
# 
# **Calidad.** Pruebas de unicidad de claves, no nulos, integridad referencial, rangos válidos y conciliación de totales con la fuente; vigilancia de la frescura y documentación del **linaje**. Los procesos deben ser **idempotentes**: ejecutarlos dos veces deja el mismo resultado.
# 
# ### Sintaxis clave
# 
# ```sql
# ETL vs ELT
# dbt
# capas raw/staging/marts
# pruebas de calidad
# idempotencia
# linaje
# ```
# 


ejecutar("sql", r'''-- Prueba de calidad: claves duplicadas
SELECT id, COUNT(*) AS veces FROM clientes GROUP BY id HAVING COUNT(*) > 1;
-- Prueba de integridad: pedidos sin cliente
SELECT p.id FROM pedidos p LEFT JOIN clientes c ON c.id = p.cliente_id WHERE c.id IS NULL;
-- Conciliación de totales
SELECT SUM(cantidad) AS unidades FROM pedidos
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# id | veces
# ----------
# id
# --
# unidades
# --------
# 13
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre ETL y ELT?
# 2. ¿Qué prueba detecta claves duplicadas?
# 3. ¿Qué es el linaje de datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. ETL transforma antes de cargar; ELT carga y transforma en el almacén
# 2. GROUP BY clave HAVING COUNT(*) > 1
# 3. El recorrido de un dato desde su origen hasta su uso
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa que un proceso sea idempotente?
# - A) Que es muy rápido
# - B) Que usa índices
# - C) Que no tiene errores
# - D) Que ejecutarlo varias veces da el mismo resultado
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Reejecutarlo no duplica ni daña los datos.
# 
# </details>

# ## SQ5.6 · Motores y criterio senior en datos
# 
# ### Explicado fácil
# Cada motor habla SQL con acento propio. Un senior sabe qué se mantiene igual, qué cambia y cuándo usar cada herramienta.
# 
# ### Desarrollo
# **Diferencias entre motores.**
# 
# | Tema | Variantes |
# |---|---|
# | Límite de filas | `LIMIT` (PostgreSQL, MySQL), `TOP` (SQL Server), `FETCH FIRST` (Oracle) |
# | Concatenar | `\|\|` o `CONCAT` |
# | Nulos | `COALESCE`, `ISNULL`, `NVL` |
# | Auto numeración | `SERIAL`, `IDENTITY`, `AUTO_INCREMENT` |
# | Procedimientos | PL/pgSQL, T-SQL, PL/SQL |
# 
# **Criterio senior.** Modela pensando en los casos de uso, lee planes de ejecución, mide, documenta supuestos y trata los datos como un producto: calidad, seguridad y costo.
# 
# #### 💬 Conversación de estudio: «Datos en producción»
# 
# **Arquitecta Elisa:** OLTP atiende transacciones del día a día; OLAP, análisis. Para análisis modelamos en dimensiones y hechos.
# 
# **Ingeniero Marco:** ¿Y cuando crece mucho?
# 
# **Elisa:** Particionamiento, réplicas de lectura, índices compuestos y control de accesos. Y ETL o ELT con controles de calidad.
# 
# ### Fórmulas y reglas
# 
# ```sql
# LIMIT / TOP / FETCH FIRST
# COALESCE / ISNULL / NVL
# SERIAL / IDENTITY
# T-SQL
# PL/pgSQL
# PL/SQL
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación para consultas profesionales:
# ☐ ¿Está claro el grano del resultado?
# ☐ ¿Los JOIN pueden multiplicar filas por error?
# ☐ ¿Se manejan los NULL?
# ☐ ¿Hay índices para los filtros y uniones?
# ☐ ¿Se usan CTE y nombres claros?
# ☐ ¿Los totales cuadran con la fuente?
# ☐ ¿Se probó con datos reales y casos límite?
# ```

# ### Ejercicios
# 1. ¿Cuál es un riesgo típico de un JOIN?
# 2. ¿Qué función maneja nulos en varios motores?
# 3. ¿Qué es T-SQL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Multiplicar filas por claves no únicas
# 2. COALESCE
# 3. El dialecto de SQL de SQL Server
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se limita el número de filas en SQL Server?
# - A) FETCH
# - B) TOP
# - C) ROWNUM
# - D) LIMIT
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. SQL Server usa SELECT TOP n.
# 
# </details>
