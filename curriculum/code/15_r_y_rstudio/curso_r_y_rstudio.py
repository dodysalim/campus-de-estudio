#!/usr/bin/env python
# coding: utf-8

# # R y RStudio
# 
# Estadística y análisis de datos: vectores, data frames, tidyverse, ggplot2, probabilidad y regresión. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **R1**: 1. Qué es R y RStudio; 2. Variables y tipos de datos; 3. Vectores; 4. Matrices y listas
# - **R2**: 1. Data frames; 2. Importar y exportar datos; 3. Filtrar, ordenar y resumir con R base; 4. Condicionales, bucles y funciones
# - **R3**: 1. dplyr: manipular datos con el tidyverse; 2. ggplot2: gráficos de calidad; 3. Estadística descriptiva; 4. Probabilidad y distribuciones; 5. Regresión lineal; 6. Proyecto: análisis completo en R
# - **R4**: 1. dplyr: el idioma de la manipulación de datos; 2. tidyr y datos ordenados (tidy); 3. ggplot2: la gramática de los gráficos; 4. Estadística: pruebas de hipótesis y correlación; 5. Modelos: regresión lineal y logística; 6. Reportes reproducibles: R Markdown y Quarto
# - **R5**: 1. Programación funcional con purrr y apply; 2. Rendimiento: vectorizar, data.table y paralelismo; 3. Crear paquetes de R; 4. Pruebas, estilo y depuración; 5. Shiny y despliegue en producción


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


# # Bloque R1

# ## R1.1 · Qué es R y RStudio
# 
# ### Explicado fácil
# R es un lenguaje hecho por estadísticos para analizar datos: es como una calculadora gigante que además dibuja gráficos y entiende tablas. RStudio es la 'cocina' donde cocinas con R: una ventana con editor, consola, gráficos y archivos en un solo lugar. R es gratis y lo usan universidades, laboratorios y empresas de todo el mundo.
# 
# ### Desarrollo
# **R y RStudio.** R es un lenguaje y entorno para computación estadística y gráficos. **RStudio** es el IDE más usado y tiene cuatro paneles: editor de scripts, consola, entorno (variables) y archivos/gráficos/ayuda. La consola ejecuta al instante; los scripts `.R` guardan el trabajo.
# 
# ```r
# install.packages("dplyr")   # se instala una sola vez
# library(dplyr)              # se carga en cada sesión
# ?mean                       # ayuda de una función
# print("Hola")               # Ctrl+Enter ejecuta la línea
# ```
# 
# Los comentarios empiezan con `#`. **Error típico:** olvidar `library()` y obtener «no se pudo encontrar la función».
# 
# ### Sintaxis clave
# 
# ```r
# print(x)
# install.packages("paquete")
# library(paquete)
# ?función
# # comentario
# Ctrl+Enter ejecuta la línea
# ```
# 


ejecutar("R", r'''# Mi primer programa en R
print("Hola, mundo")
2 + 3
sqrt(16)
10 / 4
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] "Hola, mundo"
# [1] 5
# [1] 4
# [1] 2.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es RStudio?
# 2. ¿Cómo pides ayuda sobre la función mean?
# 3. ¿Qué diferencia hay entre install.packages y library?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un entorno de desarrollo (IDE) para R
# 2. ?mean
# 3. install.packages descarga e instala una vez; library lo carga en cada sesión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Con qué comando se carga un paquete ya instalado?
# - A) import()
# - B) install.packages()
# - C) library()
# - D) load()
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. library(paquete) lo carga para usarlo.
# 
# </details>

# ## R1.2 · Variables y tipos de datos
# 
# ### Explicado fácil
# En R guardas cosas con una flechita: x <- 5 significa 'mete el 5 en la caja x'. Cada caja tiene un tipo: número, texto o verdadero/falso.
# 
# ### Desarrollo
# **Asignación y tipos.** Se asigna con `<-` (también `=`). Tipos básicos: `numeric`, `integer` (`5L`), `character`, `logical` (`TRUE`/`FALSE`) y `NULL`. R distingue mayúsculas de minúsculas. `NA` es un dato faltante y se detecta con `is.na()`.
# 
# ```r
# x <- 5
# class(x)                # "numeric"
# as.numeric("3") + 1     # 4
# is.na(c(1, NA, 3))      # FALSE TRUE FALSE
# ```
# 
# `class()` indica el tipo; `as.character()`, `as.numeric()` convierten; `is.numeric()` comprueba.
# 
# ### Sintaxis clave
# 
# ```r
# x <- 5
# class(x)
# as.numeric("3")
# is.na(x)
# TRUE / FALSE
# NA
# ```
# 


ejecutar("R", r'''x <- 5
nombre <- "Ana"
activo <- TRUE
class(x)
class(nombre)
class(activo)
as.numeric("12") + 3
is.na(NA)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] "numeric"
# [1] "character"
# [1] "logical"
# [1] 15
# [1] TRUE
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué representa NA?
# 2. ¿Qué tipo es TRUE?
# 3. ¿Qué hace class(x)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un dato faltante
# 2. logical
# 3. Muestra el tipo del objeto
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador se usa normalmente para asignar en R?
# - A) <-
# - B) ==
# - C) ->>
# - D) ::
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. <- es la asignación tradicional de R.
# 
# </details>

# ## R1.3 · Vectores
# 
# ### Explicado fácil
# Un vector es una fila de valores del mismo tipo, como una fila de casilleros con notas. En R todo es un vector, incluso un número solo. La gran ventaja: una operación se aplica a toda la fila a la vez.
# 
# ### Desarrollo
# **Vectores.** `c()` combina valores. Las operaciones se aplican **elemento a elemento** (vectorización). Los índices empiezan en **1**, no en 0.
# 
# ```r
# v <- c(4, 9, 15, 22)
# v * 2            # 8 18 30 44
# v[2]; v[2:3]; v[-1]
# v[v > 10]        # 15 22
# mean(v); sd(v); seq(1, 10, by = 3); rep("a", 3)
# ```
# 
# Otras funciones: `length`, `sum`, `median`, `min`, `max`, `rev`, `sort`, `which`. Si dos vectores tienen distinto largo, R **recicla** el más corto (con aviso).
# 
# ### Sintaxis clave
# 
# ```r
# c(1, 2, 3)
# v[2]
# v[v > 10]
# seq(1, 10, by = 3)
# rep(x, times)
# mean(v)
# sd(v)
# ```
# 


ejecutar("R", r'''v <- c(4, 8, 15, 16, 23, 42)
length(v)
v[2]
v * 2
v[v > 15]
mean(v)
median(v)
seq(1, 10, by = 3)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] 6
# [1] 8
# [1]  8 16 30 32 46 84
# [1] 16 23 42
# [1] 18
# [1] 15.5
# [1]  1  4  7 10
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace c(1,2,3) * 2?
# 2. ¿Cómo seleccionas los valores mayores a 10 de v?
# 3. ¿Qué hace seq(0, 1, by = 0.25)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve 2 4 6
# 2. v[v > 10]
# 3. Genera 0, 0.25, 0.5, 0.75, 1
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es el índice del primer elemento de un vector en R?
# - A) -1
# - B) 1
# - C) depende
# - D) 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. R cuenta desde 1.
# 
# </details>

# ## R1.4 · Matrices y listas
# 
# ### Explicado fácil
# Una matriz es una tabla de números del mismo tipo, como un tablero de ajedrez. Una lista es un cajón con compartimientos donde cada uno puede guardar cosas distintas: un número, un texto y hasta una tabla.
# 
# ### Desarrollo
# **Matrices.** `matrix(datos, nrow, ncol)` llena **por columnas** por defecto (`byrow = TRUE` para filas). `dim` da dimensiones, `t()` transpone y `%*%` multiplica matrices; se accede con `m[fila, columna]`.
# 
# ```r
# m <- matrix(1:6, nrow = 2)       # 2 filas, 3 columnas
# m[1, 2]                          # 3
# t(m)
# ```
# 
# **Listas.** `list()` mezcla tipos; se accede con `$` o `[[ ]]`. Un *data frame* es una lista de vectores del mismo largo.
# 
# ```r
# l <- list(a = 1, b = "x", c = c(1, 2, 3))
# l$a; l[[3]]
# ```
# 
# #### 💬 Conversación de estudio: «Hola, R»
# 
# **Mentora Lucía:** En R casi todo es un vector. c(1, 2, 3) crea uno, y operas con todo el vector a la vez.
# 
# **Alumno Pablo:** ¿Y sus tipos?
# 
# **Lucía:** numeric, character y logical. Las matrices guardan un solo tipo en filas y columnas; las listas pueden mezclar tipos distintos.
# 
# **Pablo:** ¿Y RStudio?
# 
# **Lucía:** Es el entorno donde escribes, ejecutas y ves gráficos y variables.
# 
# ### Sintaxis clave
# 
# ```r
# matrix(1:6, nrow = 2)
# dim(m)
# m[1, 2]
# t(m)
# list(a = 1, b = "x")
# l$a
# l[[2]]
# ```
# 


ejecutar("R", r'''m <- matrix(1:6, nrow = 2)
m
dim(m)
m[2, 3]
persona <- list(nombre = "Ana", edad = 28)
persona$nombre
persona[["edad"]]
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#      [,1] [,2] [,3]
# [1,]    1    3    5
# [2,]    2    4    6
# [1] 2 3
# [1] 6
# [1] "Ana"
# [1] 28
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué da dim(m) para una matriz de 2 filas y 3 columnas?
# 2. ¿Qué diferencia hay entre vector y lista?
# 3. ¿Qué hace t(m)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2 3
# 2. El vector tiene un solo tipo; la lista puede mezclar tipos
# 3. Transpone la matriz
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se accede al elemento nombre de una lista l?
# - A) l.nombre
# - B) l\$nombre
# - C) l(nombre)
# - D) l->nombre
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Con el signo \$.
# 
# </details>

# # Bloque R2

# ## R2.1 · Data frames
# 
# ### Explicado fácil
# Un data frame es la tabla de Excel de R: filas son casos (clientes, pedidos) y columnas son variables (edad, ciudad). Es la estructura central del análisis de datos.
# 
# ### Desarrollo
# **Data frames.** Tabla con columnas del mismo largo y posiblemente de distinto tipo.
# 
# ```r
# df <- data.frame(nombre = c("Ana", "Luis"), edad = c(20, 25))
# df$edad                  # una columna
# df[1, 2]                 # una celda
# df$nota <- c(17, 12)     # nueva columna
# str(df); summary(df); head(df); nrow(df)
# ```
# 
# Exploración: `head`, `nrow`, `ncol`, `names`, `str` (estructura), `summary` (resumen estadístico), `View`. Se elimina una columna asignándole `NULL`.
# 
# ### Sintaxis clave
# 
# ```r
# data.frame(a = …, b = …)
# df$col
# df[1, 2]
# head(df)
# nrow(df)
# summary(df)
# df$nueva <- …
# ```
# 


ejecutar("R", r'''clientes <- data.frame(
  nombre = c("Ana", "Luis", "María", "Pedro"),
  ciudad = c("Guayaquil", "Quito", "Guayaquil", "Cuenca"),
  edad = c(28, 35, 41, 22)
)
clientes
nrow(clientes)
mean(clientes$edad)
clientes$mayor <- clientes$edad >= 30
clientes
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   nombre    ciudad edad
# 1    Ana Guayaquil   28
# 2   Luis     Quito   35
# 3  María Guayaquil   41
# 4  Pedro    Cuenca   22
# [1] 4
# [1] 31.5
#   nombre    ciudad edad mayor
# 1    Ana Guayaquil   28 FALSE
# 2   Luis     Quito   35  TRUE
# 3  María Guayaquil   41  TRUE
# 4  Pedro    Cuenca   22 FALSE
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace nrow(df)?
# 2. ¿Qué muestra str(df)?
# 3. ¿Cómo agregas una columna nueva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve el número de filas
# 2. La estructura: columnas, tipos y primeros valores
# 3. df\$nueva <- valores
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo seleccionas la columna edad de un data frame df?
# - A) df\$edad
# - B) df.edad
# - C) df->edad
# - D) df(edad)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Con df\$edad.
# 
# </details>

# ## R2.2 · Importar y exportar datos
# 
# ### Explicado fácil
# Casi nunca escribes los datos a mano: los lees desde un archivo CSV o Excel, trabajas y guardas el resultado.
# 
# ### Desarrollo
# **Importar y exportar.** `read.csv("archivo.csv")` lee un CSV (`read.csv2` si el separador es `;`, común en configuración regional en español). `write.csv(df, "salida.csv", row.names = FALSE)` lo guarda. Excel: paquete `readxl` (`read_excel`). Archivos grandes: `data.table::fread` o `readr::read_csv`.
# 
# ```r
# datos <- read.csv("ventas.csv")
# head(datos); str(datos)         # revisar apenas se lee
# getwd()                         # carpeta de trabajo
# ```
# 
# **Buena práctica:** trabajar con **proyectos de RStudio** y rutas relativas, no con `setwd()` de rutas absolutas.
# 
# ### Sintaxis clave
# 
# ```r
# read.csv("a.csv")
# write.csv(df, "b.csv", row.names = FALSE)
# readxl::read_excel
# getwd()
# setwd()
# ```
# 


ejecutar("R", r'''ventas <- data.frame(mes = c("Ene", "Feb", "Mar"), total = c(100, 150, 120))
write.csv(ventas, "ventas.csv", row.names = FALSE)
otra <- read.csv("ventas.csv")
otra
str(otra)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   mes total
# 1 Ene   100
# 2 Feb   150
# 3 Mar   120
# 'data.frame':	3 obs. of  2 variables:
#  $ mes  : chr  "Ene" "Feb" "Mar"
#  $ total: int  100 150 120
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace row.names = FALSE?
# 2. ¿Qué paquete lee archivos Excel?
# 3. ¿Qué muestra getwd()?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No guarda la numeración de filas
# 2. readxl
# 3. La carpeta de trabajo actual
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función lee un archivo CSV en R base?
# - A) read.csv()
# - B) open.csv()
# - C) load.table()
# - D) get.csv()
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. read.csv carga un CSV como data frame.
# 
# </details>

# ## R2.3 · Filtrar, ordenar y resumir con R base
# 
# ### Explicado fácil
# Con unas pocas instrucciones decides quiénes entran en tu análisis (filtrar), en qué orden los miras (ordenar) y cuánto suman por grupo (resumir). Es como preguntar a la tabla.
# 
# ### Desarrollo
# **Filtrar y ordenar con R base.** `df[condición, ]` filtra filas (la coma vacía devuelve todas las columnas). `subset(df, condición)` es más legible. `df[order(df$col), ]` ordena (`decreasing = TRUE` para descendente). Combinar condiciones con `&` (y) y `|` (o).
# 
# ```r
# df[df$edad > 30 & df$ciudad == "Quito", ]
# aggregate(valor ~ grupo, data = df, FUN = sum)   # suma por grupo
# table(df$ciudad)                                 # frecuencias
# unique(df$ciudad)
# ```
# 
# ### Sintaxis clave
# 
# ```r
# df[df$edad > 30, ]
# subset(df, edad > 30)
# df[order(df$edad), ]
# aggregate(y ~ g, df, sum)
# table(x)
# ```
# 


ejecutar("R", r'''clientes <- data.frame(
  nombre = c("Ana", "Luis", "María", "Pedro"),
  ciudad = c("Guayaquil", "Quito", "Guayaquil", "Cuenca"),
  edad = c(28, 35, 41, 22)
)
subset(clientes, edad > 30)
clientes[order(clientes$edad, decreasing = TRUE), ]
aggregate(edad ~ ciudad, data = clientes, FUN = mean)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   nombre    ciudad edad
# 2   Luis     Quito   35
# 3  María Guayaquil   41
#   nombre    ciudad edad
# 3  María Guayaquil   41
# 2   Luis     Quito   35
# 1    Ana Guayaquil   28
# 4  Pedro    Cuenca   22
#      ciudad edad
# 1    Cuenca 22.0
# 2 Guayaquil 34.5
# 3     Quito 35.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace subset(df, edad > 30)?
# 2. ¿Qué hace aggregate?
# 3. ¿Qué operador combina condiciones con "y"?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Selecciona las filas con edad mayor a 30
# 2. Resume una variable por grupos
# 3. &
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función ordena las filas de un data frame?
# - A) arrange_base()
# - B) order()
# - C) rank()
# - D) sort()
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. df[order(df\$col), ] reordena las filas.
# 
# </details>

# ## R2.4 · Condicionales, bucles y funciones
# 
# ### Explicado fácil
# Las mismas ideas de toda la programación: decidir, repetir y crear tus propias recetas. En R además existe sapply, que aplica una función a cada elemento sin escribir el bucle.
# 
# ### Desarrollo
# **Control de flujo y funciones.**
# 
# ```r
# if (x > 0) { print("positivo") } else { print("no positivo") }
# ifelse(v > 10, "alto", "bajo")        # decide para todo el vector
# for (x in v) print(x)
# cuadrado <- function(x) { x^2 }       # devuelve el último valor evaluado
# sapply(1:5, cuadrado)                 # 1 4 9 16 25
# ```
# 
# La familia `apply` (`sapply`, `lapply`, `apply`, `tapply`) aplica funciones a colecciones y suele ser más clara y rápida que un bucle. `return()` es opcional.
# 
# #### 💬 Conversación de estudio: «Datos en R»
# 
# **Analista Camila:** Un data frame es una tabla donde cada columna es un vector. Importo con read.csv() y filtro con df[df$edad > 18, ].
# 
# **Mentor Rubén:** ¿Y para repetir tareas?
# 
# **Camila:** Bucles for, condicionales if/else y funciones con function(). Resumo con aggregate() o table() en R base.
# 
# ### Sintaxis clave
# 
# ```r
# if / else
# ifelse(c, a, b)
# for (x in v)
# function(x) { … }
# sapply(v, f)
# ```
# 


ejecutar("R", r'''nota <- 15
if (nota >= 14) print("Aprobado") else print("Reprobado")
notas <- c(10, 15, 18)
ifelse(notas >= 14, "Aprobado", "Reprobado")
cuadrado <- function(x) x^2
sapply(1:4, cuadrado)
for (i in 1:3) cat("Vuelta", i, "\n")
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] "Aprobado"
# [1] "Reprobado" "Aprobado"  "Aprobado" 
# [1]  1  4  9 16
# Vuelta 1 
# Vuelta 2 
# Vuelta 3 
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ifelse?
# 2. ¿Qué devuelve una función sin return?
# 3. ¿Cómo se define una función?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Decide elemento a elemento en un vector
# 2. El último valor evaluado
# 3. nombre <- function(args) { … }
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función aplica otra a cada elemento de un vector y devuelve un vector?
# - A) sapply
# - B) while
# - C) ifelse
# - D) paste
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. sapply aplica una función a cada elemento.
# 
# </details>

# # Bloque R3

# ## R3.1 · dplyr: manipular datos con el tidyverse
# 
# ### Explicado fácil
# El tidyverse es una colección de paquetes que hace el análisis tan legible como una frase: 'toma los clientes, quédate con los de Quito, ordénalos por edad'. La tubería %>% (o |>) conecta cada paso con el siguiente.
# 
# ### Desarrollo
# **dplyr.** Verbos: `filter` (filas), `select` (columnas), `mutate` (crear o modificar), `arrange` (ordenar), `group_by` + `summarise` (resumir por grupos), `count` y `joins`. La **tubería** `%>%` (o la nativa `|>`) pasa el resultado a la siguiente función.
# 
# ```r
# library(dplyr)
# ventas |>
#   filter(anio == 2026) |>
#   mutate(total = cantidad * precio) |>
#   group_by(producto) |>
#   summarise(ingreso = sum(total)) |>
#   arrange(desc(ingreso))
# ```
# 
# Flujo típico: cargar $\to$ filtrar $\to$ transformar $\to$ agrupar $\to$ resumir $\to$ graficar.
# 
# ### Sintaxis clave
# 
# ```r
# library(dplyr)
# df %>% filter(c)
# select()
# mutate()
# arrange()
# group_by() %>% summarise()
# left_join()
# ```
# 


ejecutar("R", r'''library(dplyr)
ventas <- data.frame(
  ciudad = c("Quito", "Guayaquil", "Quito", "Cuenca", "Guayaquil"),
  producto = c("Mouse", "Laptop", "Laptop", "Silla", "Mouse"),
  total = c(15, 800, 800, 60, 30)
)
ventas %>%
  filter(total > 20) %>%
  group_by(ciudad) %>%
  summarise(ingresos = sum(total)) %>%
  arrange(desc(ingresos))
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# # A tibble: 3 × 2
#   ciudad    ingresos
#   <chr>        <dbl>
# 1 Guayaquil      830
# 2 Quito          800
# 3 Cuenca          60
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace la tubería %>%?
# 2. ¿Qué hace group_by + summarise?
# 3. ¿Qué verbo ordena filas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pasa el resultado a la siguiente función
# 2. Resume los datos por grupos
# 3. arrange
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué verbo de dplyr crea una columna nueva?
# - A) select
# - B) filter
# - C) arrange
# - D) mutate
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. mutate añade o modifica columnas.
# 
# </details>

# ## R3.2 · ggplot2: gráficos de calidad
# 
# ### Explicado fácil
# ggplot2 dibuja por capas, como una pintura: primero el lienzo con los datos, luego los puntos o barras, y al final los títulos y colores. Es la herramienta de gráficos más admirada del mundo del análisis.
# 
# ### Desarrollo
# **Gramática de gráficos.** `ggplot(datos, aes(x, y))` mapea variables a ejes, color o tamaño; se agregan capas con `+`.
# 
# ```r
# library(ggplot2)
# ggplot(df, aes(x = producto, y = ingreso)) +
#   geom_col() +
#   labs(title = "Ingreso por producto", x = NULL, y = "USD") +
#   theme_minimal()
# ggsave("grafico.png")
# ```
# 
# Geometrías: `geom_point` (dispersión), `geom_line`, `geom_col`/`geom_bar`, `geom_histogram`, `geom_boxplot`. `facet_wrap(~ var)` divide en paneles.
# 
# ### Sintaxis clave
# 
# ```r
# ggplot(df, aes(x, y)) + geom_col() + labs(title = …) + theme_minimal()
# facet_wrap(~ var)
# ggsave()
# ```
# 


ejecutar("R", r'''library(ggplot2)
ventas <- data.frame(
  ciudad = c("Guayaquil", "Quito", "Cuenca"),
  ingresos = c(830, 800, 60)
)
ggplot(ventas, aes(x = ciudad, y = ingresos, fill = ciudad)) +
  geom_col() +
  labs(title = "Ingresos por ciudad", x = "Ciudad", y = "Dólares") +
  theme_minimal()
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (Se muestra un gráfico de barras con tres barras de colores: Guayaquil 830, Quito 800, Cuenca 60, con el título «Ingresos por ciudad».)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace aes()?
# 2. ¿Qué geom dibuja barras con valores ya calculados?
# 3. ¿Cómo guardas un gráfico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Mapea variables a propiedades visuales (ejes, color)
# 2. geom_col
# 3. ggsave("nombre.png")
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Con qué operador se agregan capas a un gráfico ggplot?
# - A) &
# - B) %>%
# - C) +
# - D) |>
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las capas se suman con +.
# 
# </details>

# ## R3.3 · Estadística descriptiva
# 
# ### Explicado fácil
# Describir los datos es resumirlos en pocos números: cuál es el valor típico (media o mediana) y cuánto se separan los datos entre sí (desviación estándar).
# 
# ### Desarrollo
# **Descriptiva.** Tendencia central: `mean`, `median` y la moda (con `table`). Dispersión: `var`, `sd`, `IQR`, `range`. `quantile(x, 0.9)` da percentiles; `summary()` entrega mínimo, cuartiles, mediana, media y máximo.
# 
# ```r
# x <- c(4, 8, 6, 5, 7, NA)
# mean(x, na.rm = TRUE)      # 6
# sd(x, na.rm = TRUE)        # 1.58
# quantile(x, 0.9, na.rm = TRUE)
# hist(x); boxplot(x)        # forma y atípicos
# ```
# 
# Con datos faltantes hay que usar `na.rm = TRUE`.
# 
# ### Sintaxis clave
# 
# ```r
# mean
# median
# sd
# var
# quantile(x, 0.9)
# summary(x)
# table(x)
# na.rm = TRUE
# ```
# 


ejecutar("R", r'''x <- c(4, 8, 15, 16, 23, 42)
mean(x)
median(x)
sd(x)
quantile(x, 0.9)
summary(x)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] 18
# [1] 15.5
# [1] 13.49074
#  90% 
# 32.5 
#    Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
#    4.00    9.75   15.50   18.00   21.25   42.00 
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide sd?
# 2. ¿Para qué sirve na.rm = TRUE?
# 3. ¿Qué gráfico detecta valores atípicos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La dispersión de los datos respecto a la media
# 2. Para ignorar los NA al calcular
# 3. El diagrama de cajas (boxplot)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función resume mínimo, cuartiles, mediana, media y máximo?
# - A) summary()
# - B) describe()
# - C) stats()
# - D) resume()
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. summary ofrece los seis números clave.
# 
# </details>

# ## R3.4 · Probabilidad y distribuciones
# 
# ### Explicado fácil
# R tiene todas las distribuciones de la probabilidad listas: cada una con cuatro funciones que empiezan con d, p, q y r: densidad, probabilidad acumulada, cuantil y valores al azar.
# 
# ### Desarrollo
# **Cuatro funciones por distribución.** `d` (densidad o probabilidad en un punto), `p` (acumulada), `q` (cuantil: valor para una probabilidad) y `r` (números aleatorios): `dnorm/pnorm/qnorm/rnorm`, `dbinom/pbinom/qbinom/rbinom`, `dpois…`, `dunif…`. `set.seed(n)` hace reproducibles los aleatorios.
# 
# ```r
# pnorm(1.96)             # 0.975
# qnorm(0.975)            # 1.96
# dbinom(3, 10, 0.3)      # 0.2668
# set.seed(123); rnorm(3, mean = 50, sd = 10)
# ```
# 
# ### Sintaxis clave
# 
# ```r
# dnorm
# pnorm(q)
# qnorm(p)
# rnorm(n, media, sd)
# dbinom(x, n, p)
# set.seed(123)
# ```
# 


ejecutar("R", r'''pnorm(1.96)
qnorm(0.975)
dbinom(3, size = 10, prob = 0.5)
pbinom(3, 10, 0.5)
set.seed(123)
length(rnorm(100, mean = 50, sd = 10))
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] 0.9750021
# [1] 1.959964
# [1] 0.1171875
# [1] 0.171875
# [1] 100
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve set.seed?
# 2. ¿Qué prefijo se usa para generar valores al azar?
# 3. ¿Qué devuelve qnorm(0.975)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que los números aleatorios sean reproducibles
# 2. r
# 3. Aproximadamente 1.96
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función da la probabilidad acumulada de una normal?
# - A) dnorm
# - B) qnorm
# - C) rnorm
# - D) pnorm
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. pnorm calcula P(X ≤ x).
# 
# </details>

# ## R3.5 · Regresión lineal
# 
# ### Explicado fácil
# La regresión busca la mejor línea recta que describe cómo cambia una cosa cuando cambia otra: por ejemplo, cuánto sube el precio de una casa por cada metro cuadrado extra.
# 
# ### Desarrollo
# **Regresión lineal.** `lm(y ~ x, data)` ajusta $y=a+bx$ por mínimos cuadrados.
# 
# ```r
# m <- lm(consumo ~ ingreso, data = df)
# coef(m)                       # intercepto y pendiente
# summary(m)$r.squared          # proporción de variación explicada
# predict(m, data.frame(ingreso = 1000))
# cor(df$ingreso, df$consumo)   # -1 a 1
# ```
# 
# `summary()` da errores estándar y valores $p$; `residuals()` los errores. Se revisan los supuestos con gráficos de residuos. **Correlación no implica causalidad.**
# 
# ### Sintaxis clave
# 
# ```r
# lm(y ~ x, data = df)
# coef(m)
# summary(m)$r.squared
# predict(m, nuevos)
# cor(x, y)
# ```
# 


ejecutar("R", r'''x <- c(1, 2, 3, 4, 5)
y <- c(2.1, 3.9, 6.2, 7.8, 10.1)
modelo <- lm(y ~ x)
round(coef(modelo), 2)
round(cor(x, y), 4)
round(summary(modelo)$r.squared, 4)
round(predict(modelo, data.frame(x = 6)), 2)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (Intercept)           x 
#        0.05        1.99 
# [1] 0.9987
# [1] 0.9973
#     1 
# 11.99 
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide R²?
# 2. ¿Qué es la pendiente?
# 3. ¿Correlación implica causalidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La proporción de variación explicada por el modelo
# 2. El cambio de y por cada unidad que aumenta x
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función ajusta un modelo de regresión lineal?
# - A) lm()
# - B) reg()
# - C) fit()
# - D) model()
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. lm significa linear model.
# 
# </details>

# ## R3.6 · Proyecto: análisis completo en R
# 
# ### Explicado fácil
# Un análisis completo sigue una receta de cinco pasos: importar, limpiar, explorar, modelar y comunicar. En un proyecto de RStudio y un documento R Markdown puedes mezclar código, resultados y texto en un solo informe.
# 
# ### Desarrollo
# **Flujo reproducible.** (1) Importar (`read_csv`); (2) limpiar (faltantes, tipos, duplicados); (3) explorar (`summary`, gráficos); (4) modelar (`lm`, `glm`, árboles); (5) comunicar (R Markdown, Quarto, Shiny).
# 
# Se organiza en un **proyecto de RStudio** con carpetas `data/`, `scripts/` y `output/`, y se versiona con Git. Documentar supuestos y semillas (`set.seed`) permite repetir el análisis.
# 
# #### 💬 Conversación de estudio: «Tidyverse»
# 
# **Analista Julia:** Con dplyr uso filter, select, mutate, group_by y summarise, encadenados con |>.
# 
# **Profesor Mario:** ¿Y los gráficos?
# 
# **Julia:** ggplot2 los construye por capas: datos, estética y geometría. Y la regresión lineal es lm(y ~ x).
# 
# **Mario:** En el proyecto final haces el análisis completo: limpiar, explorar, graficar y modelar.
# 
# ### Sintaxis clave
# 
# ```r
# importar → limpiar → explorar → modelar → comunicar
# R Markdown / Quarto
# Shiny
# proyecto de RStudio
# ```
# 


ejecutar("R", r'''library(dplyr)
ventas <- data.frame(
  mes = c("Ene", "Ene", "Feb", "Feb", "Mar"),
  unidades = c(10, 5, 12, NA, 20),
  precio = c(3, 8, 3, 8, 3)
)
ventas <- ventas %>%
  mutate(unidades = ifelse(is.na(unidades), 0, unidades),
         total = unidades * precio)
ventas %>% group_by(mes) %>% summarise(total = sum(total))
sum(ventas$total)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# # A tibble: 3 × 2
#   mes   total
#   <chr> <dbl>
# 1 Ene      70
# 2 Feb      36
# 3 Mar      60
# [1] 166
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve Shiny?
# 2. ¿Por qué fijar la semilla (set.seed)?
# 3. ¿Cuáles son los cinco pasos del flujo de análisis?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para crear aplicaciones web interactivas en R
# 2. Para reproducir los resultados aleatorios
# 3. Importar, limpiar, explorar, modelar y comunicar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta mezcla código, resultados y texto en un informe?
# - A) Notepad
# - B) R Markdown / Quarto
# - C) Git
# - D) Excel
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. R Markdown y Quarto generan informes reproducibles.
# 
# </details>

# # Bloque R4

# ## R4.1 · dplyr: el idioma de la manipulación de datos
# 
# ### Explicado fácil
# dplyr es una cadena de montaje para tablas: filtras las filas que sirven, eliges columnas, creas columnas nuevas, agrupas y resumes. El símbolo |> (pipe) significa 'y luego', y hace que el código se lea como una receta.
# 
# ### Desarrollo
# **dplyr en profundidad.** Los verbos `filter`, `select`, `mutate`, `arrange`, `group_by` + `summarise`, `count`, `distinct` y los *joins* se encadenan con el pipe nativo `|>`. Además: `across()` aplica una función a varias columnas y `case_when()` hace condicionales vectorizados.
# 
# ```r
# df |>
#   mutate(nivel = case_when(nota >= 14 ~ "aprobado",
#                            nota >= 10 ~ "supletorio",
#                            TRUE       ~ "reprobado")) |>
#   count(nivel)
# ```
# 
# ### Sintaxis clave
# 
# ```r
# filter
# select
# mutate
# arrange
# group_by
# summarise
# left_join
# case_when
# |>
# ```
# 


ejecutar("R", r'''library(dplyr)
ventas <- data.frame(
  ciudad = c("Quito","Quito","Guayaquil","Cuenca"),
  producto = c("Mouse","Laptop","Laptop","Silla"),
  total = c(15, 800, 800, 60))
ventas |>
  group_by(ciudad) |>
  summarise(total = sum(total), n = n()) |>
  arrange(desc(total))
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# # A tibble: 3 × 3
#   ciudad     total     n
#   <chr>      <dbl> <int>
# 1 Guayaquil   800     1
# 2 Quito       815     2
# 3 Cuenca       60     1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace group_by + summarise?
# 2. ¿Qué significa |>?
# 3. ¿Qué hace mutate?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Calcula resúmenes por grupo
# 2. Pasa el resultado anterior como primer argumento de la siguiente función
# 3. Crea o modifica columnas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué verbo de dplyr elige columnas?
# - A) filter
# - B) mutate
# - C) arrange
# - D) select
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. select() elige columnas; filter() filas.
# 
# </details>

# ## R4.2 · tidyr y datos ordenados (tidy)
# 
# ### Explicado fácil
# Datos ordenados significa: cada variable en una columna, cada observación en una fila. Si tu tabla tiene una columna por mes (ene, feb, mar...), la 'alargas' para que haya una columna 'mes' y otra 'valor'.
# 
# ### Desarrollo
# **Datos ordenados (tidy).** Cada variable es una columna, cada observación una fila y cada valor una celda. `pivot_longer` pasa de ancho a largo; `pivot_wider`, de largo a ancho; también `separate`, `unite`, `drop_na`, `replace_na`.
# 
# ```r
# library(tidyr)
# ancho <- data.frame(id = 1:2, ene = c(10, 20), feb = c(15, 25))
# pivot_longer(ancho, cols = c(ene, feb), names_to = "mes", values_to = "ventas")
# ```
# 
# El resto del *tidyverse*: `readr` (`read_csv`), `stringr` (texto), `lubridate` (fechas, `ymd()`), `forcats` (factores).
# 
# ### Sintaxis clave
# 
# ```r
# pivot_longer
# pivot_wider
# separate
# unite
# drop_na
# read_csv
# lubridate::ymd
# ```
# 


ejecutar("R", r'''library(tidyr)
ancho <- data.frame(producto = c("A","B"), ene = c(10, 7), feb = c(12, 9))
largo <- pivot_longer(ancho, cols = c(ene, feb), names_to = "mes", values_to = "ventas")
largo
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# # A tibble: 4 × 3
#   producto mes   ventas
#   <chr>    <chr>  <dbl>
# 1 A        ene       10
# 2 A        feb       12
# 3 B        ene        7
# 4 B        feb        9
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un dato 'tidy'?
# 2. ¿Qué paquete trabaja con fechas?
# 3. ¿Qué hace drop_na?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cada variable en una columna y cada observación en una fila
# 2. lubridate
# 3. Elimina filas con valores faltantes
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función pasa una tabla de formato ancho a largo?
# - A) pivot_wider
# - B) separate
# - C) unite
# - D) pivot_longer
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. pivot_longer alarga.
# 
# </details>

# ## R4.3 · ggplot2: la gramática de los gráficos
# 
# ### Explicado fácil
# ggplot2 dibuja gráficos por capas, como armar un collage: primero el lienzo con los datos, luego los puntos o barras, y al final títulos y colores.
# 
# ### Desarrollo
# **Componentes.** Un gráfico = datos + estéticas (`aes`: x, y, color, size) + geometrías + escalas + facetas + coordenadas + temas.
# 
# ```r
# ggplot(mpg, aes(displ, hwy, color = drv)) +
#   geom_point() +
#   facet_wrap(~ class) +
#   labs(title = "Consumo según cilindrada") +
#   theme_minimal()
# ```
# 
# Las capas se suman con `+`; el gráfico se guarda con `ggsave()`. Consejo: un gráfico responde **una** pregunta; títulos y ejes claros.
# 
# ### Sintaxis clave
# 
# ```r
# ggplot(datos, aes(x, y)) + geom_point() + labs(title = ...) + facet_wrap(~grupo) + theme_minimal() + ggsave()
# ```
# 


ejecutar("R", r'''library(ggplot2)
ggplot(mtcars, aes(x = wt, y = mpg, color = factor(cyl))) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", se = FALSE) +
  labs(title = "Peso vs consumo", x = "Peso (1000 lb)", y = "Millas por galón", color = "Cilindros") +
  theme_minimal()
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (se muestra un diagrama de dispersión con tres líneas de tendencia, una por número de cilindros: a mayor peso, menor rendimiento)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace aes()?
# 2. ¿Qué hace facet_wrap?
# 3. ¿Qué geom dibuja barras con alturas dadas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Asigna variables a propiedades visuales
# 2. Divide el gráfico en paneles por una variable
# 3. geom_col
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Con qué símbolo se agregan capas en ggplot2?
# - A) +
# - B) |>
# - C) &
# - D) %>%
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Las capas se suman con +.
# 
# </details>

# ## R4.4 · Estadística: pruebas de hipótesis y correlación
# 
# ### Explicado fácil
# Una prueba de hipótesis pregunta: '¿lo que veo pudo pasar por pura casualidad?'. El valor p te dice qué tan probable es ver algo así si no hubiera ningún efecto real. Si es muy pequeño (menos de 0,05), sospechamos que el efecto es real.
# 
# ### Desarrollo
# **Pruebas en R.** `t.test` (comparar medias), `chisq.test` (variables categóricas), `cor.test` (correlación), `shapiro.test` (normalidad), `wilcox.test` (no paramétrica), `aov` (ANOVA).
# 
# ```r
# t.test(nota ~ grupo, data = df)    # p-valor, IC y medias por grupo
# cor.test(df$x, df$y)
# ```
# 
# Se interpretan el valor $p$ y el **intervalo de confianza** junto con el **tamaño del efecto**. Evitar el *p-hacking* (probar hasta que salga significativo). Correlación no implica causalidad.
# 
# ### Sintaxis clave
# 
# ```r
# t.test
# chisq.test
# cor.test
# shapiro.test
# aov
# valor p
# intervalo de confianza
# ```
# 


ejecutar("R", r'''a <- c(5.1, 4.9, 5.6, 5.8, 6.0, 5.4)
b <- c(6.2, 6.8, 6.5, 7.1, 6.9, 6.6)
r <- t.test(a, b)
round(r$p.value, 4)
round(cor(mtcars$wt, mtcars$mpg), 3)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1] 1e-04
# [1] -0.868
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué función compara dos medias?
# 2. ¿Qué es un intervalo de confianza?
# 3. ¿Correlación implica causalidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. t.test
# 2. Un rango plausible para el valor verdadero
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# Un valor p de 0,01 sugiere que…
# - A) El efecto es enorme
# - B) Es poco probable ver ese resultado solo por azar
# - C) La muestra es mala
# - D) No hay efecto
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. p pequeño = datos poco compatibles con 'no hay efecto'.
# 
# </details>

# ## R4.5 · Modelos: regresión lineal y logística
# 
# ### Explicado fácil
# Un modelo de regresión traza la mejor línea entre dos cosas para predecir una a partir de otra, por ejemplo cuánto consume un auto según su peso.
# 
# ### Desarrollo
# **Modelos.** `lm(y ~ x1 + x2, data)` para respuestas numéricas; `glm(..., family = binomial)` para respuestas sí/no (regresión logística). Se evalúa con residuos, $R^2$ ajustado, AUC y validación cruzada; se predice con `predict()`.
# 
# **tidymodels** ofrece un flujo coherente: `rsample` (dividir entrenamiento y prueba), `recipes` (preprocesar), `parsnip` (ajustar) y `yardstick` (medir).
# 
# ```r
# m <- glm(compra ~ edad + ingreso, data = df, family = binomial)
# predict(m, type = "response")      # probabilidades
# ```
# 
# Cuidado con el **sobreajuste** y la multicolinealidad.
# 
# ### Sintaxis clave
# 
# ```r
# lm
# glm(family = binomial)
# summary
# predict
# residuos
# R²
# tidymodels
# validación cruzada
# ```
# 


ejecutar("R", r'''modelo <- lm(mpg ~ wt, data = mtcars)
round(coef(modelo), 3)
round(summary(modelo)$r.squared, 3)
predict(modelo, data.frame(wt = 3))
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (Intercept)          wt 
#      37.285      -5.344 
# [1] 0.753
#        1 
# 21.25171
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide R²?
# 2. ¿Qué familia usa la regresión logística?
# 3. ¿Para qué se divide en entrenamiento y prueba?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La proporción de variación explicada por el modelo
# 2. binomial
# 3. Para medir el desempeño con datos no vistos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función ajusta una regresión lineal en R?
# - A) cor
# - B) glm
# - C) lm
# - D) aov
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. lm = linear model.
# 
# </details>

# ## R4.6 · Reportes reproducibles: R Markdown y Quarto
# 
# ### Explicado fácil
# R Markdown y Quarto mezclan texto, código y resultados en un solo documento. Si cambian los datos, aprietas un botón y todo el informe se actualiza solo.
# 
# ### Desarrollo
# **Documentos reproducibles.** Un `.Rmd` o `.qmd` tiene encabezado YAML, texto en Markdown y fragmentos de código (*chunks*) con opciones `echo`, `eval`, `warning`, `fig.cap`. Se renderiza a HTML, PDF, Word o diapositivas.
# 
# ````
# ---
# title: "Informe de ventas"
# format: html
# ---
# ```{r}
# summary(df)
# ```
# ````
# 
# Los **parámetros** generan el mismo informe para distintos casos. `Shiny` crea aplicaciones web interactivas y `renv` fija las versiones de los paquetes para reproducir el análisis.
# 
# #### 💬 Conversación de estudio: «R avanzado»
# 
# **Estadística Rosa:** Con tidyr dejo los datos en formato ordenado: una variable por columna.
# 
# **Colega Fabián:** ¿Y para contrastar hipótesis?
# 
# **Rosa:** t.test y cor.test; para modelos, lm y glm para regresión logística. Y con R Markdown o Quarto genero reportes reproducibles: código, resultados y texto juntos.
# 
# ### Fórmulas y reglas
# 
# ```r
# YAML
# chunks ```{r}
# knitr
# Quarto
# params
# Shiny
# renv
# ```
# 

# ### Otro ejemplo
# 
# ```
# ---
# title: "Informe de ventas"
# format: html
# params:
#   anio: 2026
# ---
# 
# ```{r}
# #| echo: false
# ventas |> dplyr::filter(anio == params$anio) |> dplyr::count(ciudad)
# ```
# ```

# ### Ejercicios
# 1. ¿Qué es un chunk?
# 2. ¿Para qué sirve Shiny?
# 3. ¿Qué formatos puede generar Quarto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un bloque de código dentro del documento
# 2. Para crear aplicaciones web interactivas en R
# 3. HTML, PDF, Word y presentaciones
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué paquete fija las versiones de las dependencias de un proyecto?
# - A) renv
# - B) knitr
# - C) ggplot2
# - D) dplyr
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. renv crea un entorno reproducible.
# 
# </details>

# # Bloque R5

# ## R5.1 · Programación funcional con purrr y apply
# 
# ### Explicado fácil
# En vez de repetir una operación con un bucle, le das a R la receta y la lista de ingredientes, y ella la aplica a todos. Es más corto y menos propenso a errores.
# 
# ### Desarrollo
# **Programación funcional.** La familia `apply` (`lapply`, `sapply`, `vapply`, `mapply`) y **purrr** (`map`, `map_dbl`, `map_chr`, `map2`, `pmap`, `walk`, `reduce`, `safely`, `possibly`) aplican una función a cada elemento. `vapply` y `map_*` **garantizan el tipo** de salida. Las funciones son «ciudadanos de primera clase»: se pasan como argumentos, se devuelven (*closures*) y se componen.
# 
# ```r
# library(purrr)
# map_dbl(list(1:3, 4:6), mean)          # 2 5
# Reduce(`+`, 1:5)                        # 15
# ```
# 
# Evita bucles que hagan crecer un vector en cada vuelta.
# 
# ### Sintaxis clave
# 
# ```r
# lapply
# sapply
# vapply
# purrr::map
# map_dbl
# reduce
# safely
# closures
# ```
# 


ejecutar("R", r'''library(purrr)
cuadrados <- map_dbl(1:5, \(x) x^2)
cuadrados
suma_acum <- reduce(1:5, `+`, .accumulate = TRUE)
suma_acum
segura <- possibly(\(x) log(x), otherwise = NA)
map_dbl(list(10, "a", 100), segura)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1]  1  4  9 16 25
# [1]  1  3  6 10 15
# [1] 2.302585       NA 4.605170
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace purrr::reduce?
# 2. ¿Qué hace possibly()?
# 3. ¿Qué es un closure?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Combina elementos de a dos hasta obtener un valor
# 2. Devuelve un valor por defecto si hay error
# 3. Una función que recuerda el entorno donde fue creada
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué garantiza vapply respecto a sapply?
# - A) Paralelismo
# - B) Un tipo de salida conocido
# - C) Menos memoria
# - D) Más velocidad siempre
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. vapply exige declarar el tipo del resultado.
# 
# </details>

# ## R5.2 · Rendimiento: vectorizar, data.table y paralelismo
# 
# ### Explicado fácil
# Para que R vuele: no hagas cosas fila por fila si puedes hacerlas por columna entera; usa herramientas diseñadas para tablas enormes y reparte el trabajo entre varios núcleos.
# 
# ### Desarrollo
# **Primero medir:** `system.time`, `microbenchmark`, `bench` y el perfilador `profvis`. **Optimizaciones:** vectorizar, preasignar memoria, evitar copias, usar tipos adecuados.
# 
# **data.table** maneja decenas de millones de filas con sintaxis concisa `DT[i, j, by]` y modifica por referencia (`:=`). Alternativas: `arrow` y `duckdb` (datos columnares y SQL), `dtplyr`, y paralelismo con `future`, `furrr` o `parallel`. Para código muy crítico, `Rcpp` integra C++.
# 
# ```r
# library(data.table)
# DT <- data.table(g = c("a", "b", "a"), v = 1:3)
# DT[, .(total = sum(v)), by = g]
# ```
# 
# ### Sintaxis clave
# 
# ```r
# system.time
# profvis
# bench
# data.table
# :=
# arrow
# duckdb
# future
# Rcpp
# ```
# 


ejecutar("R", r'''library(data.table)
DT <- data.table(g = rep(c("a","b"), each = 3), x = 1:6)
DT[, .(suma = sum(x), media = mean(x)), by = g]
DT[x > 2, y := x * 10]
DT
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#    g suma media
# 1: a    6     2
# 2: b   15     5
#    g x   y
# 1: a 1  NA
# 2: a 2  NA
# 3: a 3  30
# 4: b 4  40
# 5: b 5  50
# 6: b 6  60
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significa := en data.table?
# 2. ¿Qué es duckdb?
# 3. ¿Qué paquete integra C++ con R?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Modificar por referencia
# 2. Un motor SQL analítico embebido
# 3. Rcpp
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué primer paso se recomienda antes de optimizar?
# - A) Reescribir en C++
# - B) Usar más memoria
# - C) Quitar comentarios
# - D) Medir y perfilar
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Optimizar sin medir es adivinar.
# 
# </details>

# ## R5.3 · Crear paquetes de R
# 
# ### Explicado fácil
# Un paquete es una caja ordenada con tus funciones, su manual y sus pruebas, lista para compartir con tu equipo o con el mundo.
# 
# ### Desarrollo
# **Estructura de un paquete.** `DESCRIPTION` (metadatos y dependencias), `NAMESPACE` (qué se exporta), `R/` (funciones), `man/` (documentación), `tests/` y `vignettes/`.
# 
# **Herramientas.** `usethis` (crear y configurar), `devtools` (`load_all`, `check`, `install`), `roxygen2` (documentar con `#' @export` y generar `man/` y `NAMESPACE`), `testthat` (pruebas), `pkgdown` (sitio web). `R CMD check` valida el paquete. Se versiona con git y se publica en CRAN o GitHub.
# 
# ```r
# usethis::create_package("mipaquete")
# #' Suma dos números
# #' @export
# suma <- function(a, b) a + b
# ```
# 
# ### Sintaxis clave
# 
# ```r
# usethis::create_package
# roxygen2
# devtools::check
# DESCRIPTION
# NAMESPACE
# testthat
# pkgdown
# ```
# 


ejecutar("R", r'''#' Calcula el IVA
#' @param precio Precio sin IVA.
#' @param tasa Tasa de IVA (por defecto 0.15).
#' @return Precio con IVA.
#' @export
con_iva <- function(precio, tasa = 0.15) {
  stopifnot(is.numeric(precio), precio >= 0)
  round(precio * (1 + tasa), 2)
}
''')


# ### Ejercicios
# 1. ¿Qué archivo declara las dependencias?
# 2. ¿Para qué sirve devtools::check()?
# 3. ¿Qué es NAMESPACE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. DESCRIPTION
# 2. Para validar el paquete como lo haría CRAN
# 3. Define qué funciones se exportan e importan
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué paquete genera la documentación a partir de comentarios?
# - A) pkgdown
# - B) roxygen2
# - C) renv
# - D) testthat
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. roxygen2 convierte #' en archivos .Rd.
# 
# </details>

# ## R5.4 · Pruebas, estilo y depuración
# 
# ### Explicado fácil
# Un código senior no solo funciona: tiene pruebas que lo protegen, un estilo uniforme que cualquiera entiende y se puede depurar sin sufrir.
# 
# ### Desarrollo
# **Pruebas.** `testthat`: `test_that("descripción", { expect_equal(suma(2, 3), 5) })`; cobertura con `covr`. **Estilo:** guía tidyverse, `styler` (formateo), `lintr` (análisis estático). **Depuración:** `browser()`, `debug()`, `traceback()`, `options(error = recover)` y el depurador de RStudio.
# 
# **Errores:** `tryCatch()`, `stop()`, `warning()`, `on.exit()`. Registros con `logger` o `lgr`. Git y CI (GitHub Actions) ejecutando `R CMD check`.
# 
# ```r
# resultado <- tryCatch(log(-1), warning = function(w) NA)
# ```
# 
# ### Sintaxis clave
# 
# ```r
# test_that
# expect_equal
# covr
# styler
# lintr
# browser()
# tryCatch
# on.exit
# ```
# 


ejecutar("R", r'''library(testthat)
test_that("con_iva calcula bien", {
  expect_equal(con_iva(100), 115)
  expect_equal(con_iva(100, 0.12), 112)
  expect_error(con_iva(-5))
})

resultado <- tryCatch(log(-1), warning = function(w) "aviso capturado")
resultado
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Test passed 🎉
# [1] "aviso capturado"
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace lintr?
# 2. ¿Qué mide covr?
# 3. ¿Qué hace on.exit()?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Revisa el estilo y posibles problemas del código
# 2. La cobertura de pruebas
# 3. Ejecuta código al salir de la función
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función captura errores y avisos?
# - A) onError
# - B) try_catch
# - C) tryCatch
# - D) catch
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. tryCatch(expr, error=, warning=).
# 
# </details>

# ## R5.5 · Shiny y despliegue en producción
# 
# ### Explicado fácil
# Shiny convierte tu análisis en una página web interactiva: el usuario mueve un control y el gráfico cambia al instante, sin saber programar.
# 
# ### Desarrollo
# **Shiny.** Una app tiene `ui` (interfaz) y `server` (lógica reactiva). Conceptos: `input`, `output`, `reactive()`, `observeEvent()`, `render*()`.
# 
# ```r
# library(shiny)
# ui <- fluidPage(sliderInput("n", "n", 1, 100, 50), plotOutput("g"))
# server <- function(input, output) {
#   output$g <- renderPlot(hist(rnorm(input$n)))
# }
# shinyApp(ui, server)
# ```
# 
# **Buenas prácticas.** Módulos (`moduleServer`), `golem` o `rhino` para estructurar, `shinytest2`, `bslib` para diseño. **Despliegue:** Posit Connect, shinyapps.io, Shiny Server o Docker; APIs con `plumber`; tareas con cron o Airflow; secretos en variables de entorno. Rendimiento: caché (`bindCache`) y cálculos asíncronos (`promises`).
# 
# #### 💬 Conversación de estudio: «R en producción»
# 
# **Ingeniero Fabián:** Con purrr y la familia apply programo de forma funcional; data.table y la vectorización aceleran datos grandes.
# 
# **Colega Rosa:** ¿Y compartir mi código?
# 
# **Fabián:** Creando un paquete: funciones, documentación y pruebas. Y con Shiny publicas aplicaciones interactivas.
# 
# ### Sintaxis clave
# 
# ```r
# ui / server
# reactive
# observeEvent
# módulos
# golem / rhino
# plumber
# Docker
# Posit Connect
# ```
# 


ejecutar("R", r'''library(shiny)
ui <- fluidPage(
  sliderInput("n", "Observaciones", 10, 1000, 200),
  plotOutput("hist")
)
server <- function(input, output) {
  output$hist <- renderPlot(hist(rnorm(input$n), main = "Normal"))
}
shinyApp(ui, server)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (se abre una página con un deslizador; al moverlo, el histograma se redibuja)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace reactive()?
# 2. ¿Para qué sirven los módulos?
# 3. ¿Cómo se maneja un secreto en producción?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Crea una expresión que se recalcula cuando cambian sus entradas
# 2. Para organizar y reutilizar partes de una app
# 3. Con variables de entorno, nunca en el código
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué paquete publica funciones de R como API web?
# - A) plumber
# - B) shiny
# - C) knitr
# - D) golem
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. plumber convierte funciones en endpoints.
# 
# </details>
