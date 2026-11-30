#!/usr/bin/env python
# coding: utf-8

# # Google Sheets
# 
# Hojas en la nube, fórmulas, colaboración, BUSCARX, ARRAYFORMULA, QUERY, tablas dinámicas, validación, importación de datos, Apps Script, Looker Studio y gobierno.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **GS1**: 1. Qué es Google Sheets y en qué se parece a Excel; 2. Fórmulas y funciones básicas; 3. Formato, filtros y vistas de filtro; 4. Compartir, comentarios y control de versiones
# - **GS2**: 1. SI, BUSCARV, BUSCARX y SUMAR.SI.CONJUNTO en Sheets; 2. ARRAYFORMULA: una fórmula para toda la columna; 3. QUERY: SQL dentro de Sheets; 4. Tablas dinámicas, gráficos y segmentadores; 5. Validación de datos y formato condicional
# - **GS3**: 1. Importar datos: IMPORTRANGE, IMPORTXML, IMPORTHTML y GOOGLEFINANCE; 2. Apps Script: automatizar Sheets con JavaScript; 3. Integraciones: Looker Studio, BigQuery, Formularios y APIs; 4. Gobierno, seguridad y buenas prácticas de colaboración (visión senior)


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


# # Bloque GS1

# ## GS1.1 · Qué es Google Sheets y en qué se parece a Excel
# 
# ### Explicado fácil
# Es una hoja de cálculo que vive en internet: la abres desde cualquier lugar y puedes editarla con otras personas al mismo tiempo.
# 
# ### Desarrollo
# **Google Sheets** es la hoja de cálculo de Google Workspace: se guarda sola en Drive, funciona en el navegador y en el celular, y permite **colaborar en tiempo real**. Comparte con Excel las celdas, rangos, fórmulas (`=`), formato y gráficos; abre y exporta `.xlsx` y `.csv`. Su ventaja es la colaboración y las funciones conectadas a la web; su límite, el volumen de datos (millones de filas se analizan mejor en BigQuery). Se automatiza con **Apps Script**.
# 
# ### Sintaxis clave
# 
# ```
# Drive
# autoguardado
# colaboración en tiempo real
# .xlsx/.csv
# Apps Script
# ```
# 


comparacion = [("Guardado", "manual / OneDrive", "automático en Drive"), ("Colaboración", "limitada / 365", "tiempo real"), ("Automatización", "VBA, Power Query", "Apps Script"), ("Datos enormes", "Power Pivot", "BigQuery conectado")]
print(f"{'Tema':16s}{'Excel':22s}{'Sheets':22s}")
for a, b, c in comparacion: print(f"{a:16s}{b:22s}{c:22s}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Tema            Excel                 Sheets                
# Guardado        manual / OneDrive     automático en Drive   
# Colaboración    limitada / 365        tiempo real           
# Automatización  VBA, Power Query      Apps Script           
# Datos enormes   Power Pivot           BigQuery conectado    
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Dónde se guarda?
# 2. ¿Qué lenguaje automatiza Sheets?
# 3. ¿Abre archivos .xlsx?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En Google Drive
# 2. Apps Script (JavaScript)
# 3. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# Una gran ventaja de Sheets es…
# - A) Colaboración en tiempo real
# - B) Macros VBA
# - C) Power Pivot
# - D) Funciona sin internet siempre
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Varias personas editan a la vez.
# 
# </details>

# ## GS1.2 · Fórmulas y funciones básicas
# 
# ### Explicado fácil
# Igual que en Excel: empiezas con = y usas funciones como SUMA o PROMEDIO.
# 
# ### Desarrollo
# Las fórmulas empiezan con `=`: `SUMA`, `PROMEDIO`, `MAX`, `MIN`, `CONTAR`, `CONTARA`, `REDONDEAR`, `SI`, `Y`, `O`. Referencias relativas (`B2`), absolutas (`$B$2`) y mixtas; `F4` alterna. Arrastrar el cuadrito azul copia la fórmula. Los **rangos con nombre** (*Datos → Rangos con nombre*) hacen las fórmulas legibles.
# 
# ```
# =SUMA(B2:B6)
# =SI(PROMEDIO(B2:D2)>=14; "Aprobado"; "No")
# ```
# 
# ### Sintaxis clave
# 
# ```
# =SUMA(B2:B6)
# =PROMEDIO()
# =SI()
# $B$2
# rangos con nombre
# ```
# 


v = [120, 80, 150, 95, 200]
print("=SUMA(B2:B6)     →", sum(v))
print("=PROMEDIO(B2:B6) →", sum(v)/len(v))
print("=SI(B2>100,\"alto\",\"bajo\") →", ["alto" if x > 100 else "bajo" for x in v])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =SUMA(B2:B6)     → 645
# =PROMEDIO(B2:B6) → 129.0
# =SI(B2>100,"alto","bajo") → ['alto', 'bajo', 'alto', 'bajo', 'alto']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace F4?
# 2. ¿Qué es un rango con nombre?
# 3. ¿Con qué inicia una fórmula?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Alterna entre referencias relativas y absolutas
# 2. Un nombre para un rango de celdas
# 3. Con =
# 
# </details>
# 
# ### Pregunta de práctica
# Para copiar una fórmula a varias filas se…
# - A) Imprime
# - B) Escribe de nuevo
# - C) Arrastra el cuadrito de la esquina
# - D) Usa macros
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Autorrelleno.
# 
# </details>

# ## GS1.3 · Formato, filtros y vistas de filtro
# 
# ### Explicado fácil
# Ordena y filtra sin molestar a nadie: las vistas de filtro son solo para ti.
# 
# ### Desarrollo
# Formato de número, moneda, fecha, % y personalizado; ajuste de texto; bordes. Ordenar rango (*Datos → Ordenar rango*) y **filtros**. Las **vistas de filtro** son filtros personales que **no afectan** a otros colaboradores. Inmovilizar filas/columnas mantiene los encabezados a la vista. Protege rangos que otros no deben editar (*Datos → Proteger hojas y rangos*).
# 
# ### Sintaxis clave
# 
# ```
# Crear un filtro
# Vista de filtro
# Inmovilizar
# Tabla
# proteger rango
# ```
# 


import pandas as pd
df = pd.DataFrame({"Producto": ["A","B","C","D"], "Estado": ["Activo","Inactivo","Activo","Activo"], "Stock": [30, 0, 12, 5]})
print("Vista de filtro (solo para mí): Estado = Activo, Stock ≥ 10\n", df[(df.Estado=="Activo") & (df.Stock>=10)].to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Vista de filtro (solo para mí): Estado = Activo, Stock ≥ 10
#  Producto Estado  Stock
#        A Activo     30
#        C Activo     12
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué inmovilizar filas?
# 2. ¿Qué es una tabla en Sheets?
# 3. ¿Cómo proteger celdas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para mantener visibles los encabezados
# 2. Un rango con filtros, tipos y vistas integradas
# 3. Con Datos > Proteger hojas y rangos
# 
# </details>
# 
# ### Pregunta de práctica
# Una vista de filtro…
# - A) Borra datos
# - B) Filtra solo para ti, sin afectar a otros
# - C) Protege la hoja
# - D) Filtra para todos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cada colaborador puede tener la suya.
# 
# </details>

# ## GS1.4 · Compartir, comentarios y control de versiones
# 
# ### Explicado fácil
# Compartes un enlace y trabajan juntos; si alguien rompe algo, regresas a la versión anterior.
# 
# ### Desarrollo
# Botón **Compartir**: permisos de lector, comentador o editor, por correo o enlace, o a toda la organización. **Comentarios** con `@menciones` asignan tareas; el modo *Sugerencias* propone cambios. El **Historial de versiones** (*Archivo → Historial de versiones*) muestra quién cambió qué y permite restaurar una versión anterior. Regla: da el permiso mínimo necesario.
# 
# #### 💬 Conversación de estudio: «Sheets en equipo»
# 
# **Coordinadora Marta:** En Sheets, varias personas editan al mismo tiempo y se dejan comentarios para resolver dudas.
# 
# **Asistente Joel:** ¿Y si alguien rompe algo?
# 
# **Marta:** Volvemos a una versión anterior con el historial. Y las vistas de filtro permiten filtrar sin cambiar lo que ven los demás.
# 
# **Joel:** Se parece a Excel, pero está en la nube.
# 
# ### Sintaxis clave
# 
# ```
# Compartir
# lector / comentador / editor
# historial de versiones
# @mención
# ```
# 


perm = {"Lector": "solo ver", "Comentador": "ver y comentar", "Editor": "ver, comentar y modificar"}
for k, v in perm.items(): print(f"{k:11s} → {v}")
print("Regla: da siempre el permiso mínimo necesario.")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Lector      → solo ver
# Comentador  → ver y comentar
# Editor      → ver, comentar y modificar
# Regla: da siempre el permiso mínimo necesario.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo recuperar una versión anterior?
# 2. ¿Qué hace una @mención?
# 3. ¿Es seguro publicar datos personales en la web?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con el historial de versiones
# 2. Notifica a una persona en un comentario
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# El permiso que solo permite ver es…
# - A) Editor
# - B) Propietario
# - C) Comentador
# - D) Lector
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. No modifica ni comenta.
# 
# </details>

# # Bloque GS2

# ## GS2.1 · SI, BUSCARV, BUSCARX y SUMAR.SI.CONJUNTO en Sheets
# 
# ### Explicado fácil
# Las mismas ideas de Excel: condicionar, buscar y sumar con condiciones.
# 
# ### Desarrollo
# ```
# =SI.CONJUNTO(B2>=18;"A"; B2>=14;"B"; VERDADERO;"C")
# =BUSCARV(A2; Productos!A:C; 3; FALSO)
# =SUMAR.SI.CONJUNTO(Ventas; Ciudad; "Quito"; Mes; "Ene")
# =FILTER(A2:C; C2:C>100)
# =SORT(UNIQUE(B2:B))
# ```
# 
# `BUSCARV` necesita `FALSO` para coincidencia exacta. `FILTER`, `SORT` y `UNIQUE` devuelven rangos que se derraman. `INDICE` + `COINCIDIR` mira a la izquierda.
# 
# ### Sintaxis clave
# 
# ```
# =BUSCARX()
# =SUMAR.SI.CONJUNTO()
# =FILTER()
# =SORT()
# =UNIQUE()
# ```
# 


import pandas as pd
v = pd.DataFrame({"Ciudad": ["Quito","Cuenca","Quito","Quito"], "Monto": [100, 80, 150, 70]})
print('=SUMAR.SI.CONJUNTO(B:B, A:A, "Quito") →', v[v.Ciudad=="Quito"].Monto.sum())
print("=FILTER(A:B, B:B>90) →\n", v[v.Monto>90].to_string(index=False))
print("=UNIQUE(A:A) →", list(v.Ciudad.unique()))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =SUMAR.SI.CONJUNTO(B:B, A:A, "Quito") → 320
# =FILTER(A:B, B:B>90) →
#  Ciudad  Monto
#  Quito    100
#  Quito    150
# =UNIQUE(A:A) → ['Quito', 'Cuenca']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace FILTER?
# 2. ¿Qué usar si la clave está a la derecha?
# 3. ¿Qué es SI.ERROR?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve las filas que cumplen una condición
# 2. BUSCARX o INDICE + COINCIDIR
# 3. Reemplaza un error por un valor definido
# 
# </details>
# 
# ### Pregunta de práctica
# UNIQUE devuelve…
# - A) Los valores sin repetir
# - B) Un promedio
# - C) Un gráfico
# - D) El máximo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Lista de únicos.
# 
# </details>

# ## GS2.2 · ARRAYFORMULA: una fórmula para toda la columna
# 
# ### Explicado fácil
# En lugar de copiar una fórmula a mil filas, escribes una sola que se aplica a todas.
# 
# ### Desarrollo
# `ARRAYFORMULA` aplica una operación a un rango completo con **una sola fórmula**:
# 
# ```
# =ARRAYFORMULA(B2:B*C2:C)
# =ARRAYFORMULA(SI(B2:B=""; ""; B2:B*1,15))
# ```
# 
# Ventajas: una fórmula en lugar de miles, se aplica a filas nuevas y no hay que arrastrar. Funciones afines: `SPLIT`, `REGEXEXTRACT`, `MAP` con `LAMBDA`. Pon la fórmula en el encabezado para que cubra toda la columna.
# 
# ### Sintaxis clave
# 
# ```
# =ARRAYFORMULA(B2:B*C2:C)
# SPLIT
# REGEXEXTRACT
# MAP + LAMBDA
# ```
# 


precio = [10, 20, 30]; cant = [2, 1, 4]
print("=ARRAYFORMULA(B2:B*C2:C) →", [p*c for p, c in zip(precio, cant)])
print("=SPLIT(\"Ana,Luis,Eva\", \",\") →", "Ana,Luis,Eva".split(","))
print("=ARRAYFORMULA(SI(B2:B>15, \"caro\", \"barato\")) →", ["caro" if p > 15 else "barato" for p in precio])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =ARRAYFORMULA(B2:B*C2:C) → [20, 20, 120]
# =SPLIT("Ana,Luis,Eva", ",") → ['Ana', 'Luis', 'Eva']
# =ARRAYFORMULA(SI(B2:B>15, "caro", "barato")) → ['barato', 'caro', 'caro']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace SPLIT?
# 2. ¿Qué ventaja tiene sobre arrastrar?
# 3. ¿Qué bloquea el derrame?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Separa un texto en varias celdas
# 2. Se aplica sola a filas nuevas
# 3. Una celda ocupada en el camino
# 
# </details>
# 
# ### Pregunta de práctica
# ARRAYFORMULA sirve para…
# - A) Proteger celdas
# - B) Dibujar gráficos
# - C) Aplicar una fórmula a un rango entero
# - D) Cambiar el color
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Una fórmula, muchas filas.
# 
# </details>

# ## GS2.3 · QUERY: SQL dentro de Sheets
# 
# ### Explicado fácil
# Con QUERY puedes pedirle a la hoja: «dame las ventas de Quito, agrupadas por mes, de mayor a menor». Es como escribir SQL.
# 
# ### Desarrollo
# `QUERY` ejecuta SQL (lenguaje de consultas de Google) dentro de la hoja:
# 
# ```
# =QUERY(A1:D100; "select B, sum(D) where C = 'Quito' group by B order by sum(D) desc limit 5"; 1)
# ```
# 
# Cláusulas: `select`, `where`, `group by`, `pivot`, `order by`, `limit`, `label`, `format`. Las columnas se nombran con letras (`A`, `B`…) en rangos de hoja. El último argumento indica cuántas filas son encabezado. Es la función más potente de Sheets para resumir datos.
# 
# ### Sintaxis clave
# 
# ```
# select
# where
# group by
# order by
# limit
# label
# ```
# 


import pandas as pd
df = pd.DataFrame({"Mes": ["Ene","Ene","Feb","Feb","Ene"], "Ciudad": ["Quito","Cuenca","Quito","Quito","Quito"], "Monto": [100, 80, 150, 70, 30]})
print("=QUERY(A1:C6, \"select A, sum(C) where B='Quito' group by A order by sum(C) desc\", 1)")
print(df[df.Ciudad=="Quito"].groupby("Mes").Monto.sum().sort_values(ascending=False).to_string())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =QUERY(A1:C6, "select A, sum(C) where B='Quito' group by A order by sum(C) desc", 1)
# Mes
# Feb    220
# Ene    130
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo se llaman las columnas en QUERY?
# 2. ¿Qué hace group by?
# 3. ¿Para qué sirve el 1 final?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Col1, Col2… o A, B, C según el rango
# 2. Agrupa filas para agregar
# 3. Indica cuántas filas de encabezado hay
# 
# </details>
# 
# ### Pregunta de práctica
# QUERY usa un lenguaje parecido a…
# - A) VBA
# - B) HTML
# - C) SQL
# - D) Python
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. select / where / group by.
# 
# </details>

# ## GS2.4 · Tablas dinámicas, gráficos y segmentadores
# 
# ### Explicado fácil
# Resumes miles de filas arrastrando campos y obtienes un gráfico en segundos.
# 
# ### Desarrollo
# *Insertar → Tabla dinámica*: **Filas, Columnas, Valores** (suma, cuenta, promedio, % del total) y **Filtros**; agrupa fechas y crea campos calculados. **Explorar** sugiere análisis automáticos. Gráficos: columnas, líneas, circular, dispersión, mapas geográficos, medidores. Los **segmentadores** (*Datos → Agregar un segmentador*) filtran gráficos y tablas con botones.
# 
# ### Sintaxis clave
# 
# ```
# Tabla dinámica
# Filas
# Valores
# segmentador
# gráficos
# Explorar
# ```
# 


import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito","Cuenca","Quito","Guayaquil","Cuenca"], "Ventas": [100, 80, 150, 200, 90]})
print(df.groupby("Ciudad").Ventas.agg(["sum", "count", "mean"]).round(1).to_string())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#            sum  count   mean
# Ciudad                      
# Cuenca     170      2   85.0
# Guayaquil  200      1  200.0
# Quito      250      2  125.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hay en el área Valores?
# 2. ¿Qué es Explorar?
# 3. ¿Se pueden crear mapas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Los cálculos como suma, cuenta o promedio
# 2. Sugerencias automáticas de análisis
# 3. Sí, con gráficos de mapa geográfico
# 
# </details>
# 
# ### Pregunta de práctica
# Un segmentador sirve para…
# - A) Imprimir
# - B) Sumar
# - C) Filtrar con botones tablas y gráficos
# - D) Proteger
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Filtro visual interactivo.
# 
# </details>

# ## GS2.5 · Validación de datos y formato condicional
# 
# ### Explicado fácil
# Menús desplegables, casillas de verificación y colores automáticos hacen que los datos entren limpios.
# 
# ### Desarrollo
# **Validación:** lista desde un rango o elementos, números, fechas, **casillas de verificación**, fórmula personalizada; rechazar o advertir. Los **menús desplegables** con chips de color mejoran el estado de tareas. **Formato condicional:** escalas de color o reglas con fórmula propia:
# 
# ```
# =$C2="Pendiente"    → pinta la fila completa
# ```
# 
# #### 💬 Conversación de estudio: «Sheets intermedio»
# 
# **Analista Paola:** ARRAYFORMULA aplica una fórmula a toda la columna con una sola celda, y QUERY permite escribir consultas tipo SQL: =QUERY(A:C; "select A, sum(C) group by A").
# 
# **Compañero Luis:** ¿Y para resumir?
# 
# **Paola:** Tablas dinámicas con segmentadores, gráficos y validación de datos para evitar errores.
# 
# ### Sintaxis clave
# 
# ```
# Menú desplegable
# casilla
# formato condicional
# fórmula personalizada
# ```
# 


estados = ["Pendiente", "En curso", "Hecho"]
filas = ["Hecho", "En curso", "Hecho", "Pendiente"]
print("Hechas:", filas.count("Hecho"), "de", len(filas), f"→ {filas.count('Hecho')/len(filas):.0%} de avance")
print("Regla: =A2=\"Hecho\" → fondo verde")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hechas: 2 de 4 → 50% de avance
# Regla: =A2="Hecho" → fondo verde
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un menú desplegable?
# 2. ¿Cómo detectar duplicados?
# 3. ¿Qué permite la validación personalizada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una celda con opciones predefinidas
# 2. Con una regla de formato condicional con CONTAR.SI
# 3. Reglas con fórmulas
# 
# </details>
# 
# ### Pregunta de práctica
# Una casilla de verificación se inserta desde…
# - A) Datos > Filtro
# - B) Archivo
# - C) Ver
# - D) Insertar > Casilla
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Útil para tareas.
# 
# </details>

# # Bloque GS3

# ## GS3.1 · Importar datos: IMPORTRANGE, IMPORTXML, IMPORTHTML y GOOGLEFINANCE
# 
# ### Explicado fácil
# Tu hoja puede traer datos de otras hojas, de páginas web y hasta cotizaciones, y se actualiza sola.
# 
# ### Desarrollo
# ```
# =IMPORTRANGE("url_del_libro"; "Hoja1!A1:C")     // pide permitir acceso la primera vez
# =IMPORTHTML("https://…"; "table"; 1)
# =IMPORTXML("https://…"; "//h1")                   // XPath
# =GOOGLEFINANCE("NASDAQ:GOOGL"; "price")
# =GOOGLETRANSLATE(A2; "es"; "en")
# ```
# 
# Los datos se actualizan solos, pero dependen de que la fuente no cambie su estructura. Respeta los términos de uso de los sitios web.
# 
# ### Sintaxis clave
# 
# ```
# =IMPORTRANGE(url;rango)
# =IMPORTHTML
# =IMPORTXML
# =GOOGLEFINANCE
# =GOOGLETRANSLATE
# ```
# 


ejemplos = [
 ("=IMPORTRANGE(\"https://docs.google.com/spreadsheets/d/ID\", \"Ventas!A1:D\")", "trae el rango de otro libro"),
 ("=IMPORTHTML(\"https://…\", \"table\", 1)", "trae la primera tabla de una página"),
 ("=GOOGLEFINANCE(\"CURRENCY:USDEUR\")", "tipo de cambio dólar–euro"),
 ("=GOOGLETRANSLATE(A1, \"es\", \"en\")", "traduce el texto")]
for f, d in ejemplos: print(f, "→", d)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =IMPORTRANGE("https://docs.google.com/spreadsheets/d/ID", "Ventas!A1:D") → trae el rango de otro libro
# =IMPORTHTML("https://…", "table", 1) → trae la primera tabla de una página
# =GOOGLEFINANCE("CURRENCY:USDEUR") → tipo de cambio dólar–euro
# =GOOGLETRANSLATE(A1, "es", "en") → traduce el texto
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué trae IMPORTHTML?
# 2. ¿Qué trae GOOGLEFINANCE?
# 3. ¿Qué riesgo tiene extraer de páginas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Tablas o listas de una página web
# 2. Cotizaciones y tipos de cambio
# 3. Cambios en la página y términos de uso
# 
# </details>
# 
# ### Pregunta de práctica
# IMPORTRANGE sirve para…
# - A) Proteger celdas
# - B) Traer datos de otro libro de Sheets
# - C) Dibujar
# - D) Imprimir
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Conecta libros.
# 
# </details>

# ## GS3.2 · Apps Script: automatizar Sheets con JavaScript
# 
# ### Explicado fácil
# Apps Script es como VBA para Google: escribes pequeñas funciones en JavaScript que hacen tareas por ti, incluso de noche.
# 
# ### Desarrollo
# *Extensiones → Apps Script* abre un editor de JavaScript con servicios de Google.
# 
# ```javascript
# function onOpen() {
#   SpreadsheetApp.getUi().createMenu('Mi menú').addItem('Limpiar', 'limpiar').addToUi();
# }
# function limpiar() {
#   const hoja = SpreadsheetApp.getActiveSheet();
#   const rango = hoja.getRange('A2:A100');
#   const vals = rango.getValues().map(f => [String(f[0]).trim()]);
#   rango.setValues(vals);   // leer y escribir en bloque: mucho más rápido
# }
# ```
# 
# Con *triggers* se ejecuta por horario; `UrlFetchApp` consume APIs y `MailApp` envía correos.
# 
# ### Sintaxis clave
# 
# ```
# SpreadsheetApp
# getRange
# getValues
# triggers
# UrlFetchApp
# MailApp
# ```
# 


ejecutar("js", r'''function resaltarBajos() {
  const hoja = SpreadsheetApp.getActiveSheet();
  const datos = hoja.getRange('B2:B100').getValues();
  datos.forEach((fila, i) => {
    if (fila[0] < 100) hoja.getRange(i + 2, 2).setBackground('red');
  });
}
→ Se ejecuta a mano o con un disparador diario.
''')


# ### Ejercicios
# 1. ¿Qué lenguaje usa Apps Script?
# 2. ¿Por qué leer con getValues()?
# 3. ¿Dónde guardar secretos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. JavaScript
# 2. Es mucho más rápido que celda por celda
# 3. En PropertiesService, no en el código
# 
# </details>
# 
# ### Pregunta de práctica
# Para ejecutar un script cada día se usa…
# - A) Una tabla dinámica
# - B) Un gráfico
# - C) Una vista de filtro
# - D) Un disparador por tiempo
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Triggers.
# 
# </details>

# ## GS3.3 · Integraciones: Looker Studio, BigQuery, Formularios y APIs
# 
# ### Explicado fácil
# Sheets es la puerta de entrada: recibe respuestas de formularios y alimenta tableros.
# 
# ### Desarrollo
# **Formularios** guarda respuestas en Sheets; **Looker Studio** conecta la hoja para tableros interactivos; el conector de **BigQuery** analiza millones de filas con SQL y trae el resultado a la hoja. Se puede exportar a CSV/Excel y conectar con **Zapier** u otras herramientas. Flujo típico: Forms → Sheets → Looker Studio. Define cuál es la **fuente de verdad** para no tener copias contradictorias.
# 
# ### Sintaxis clave
# 
# ```
# Forms → Sheets → Looker Studio
# BigQuery
# Zapier
# fuente de verdad
# ```
# 


flujo = ["Formulario de Google", "Hoja con respuestas", "QUERY / limpieza", "Looker Studio (tablero)"]
print("  →  ".join(flujo))
print("Regla: datos crudos en una hoja, análisis en otra, presentación en un tablero.")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Formulario de Google  →  Hoja con respuestas  →  QUERY / limpieza  →  Looker Studio (tablero)
# Regla: datos crudos en una hoja, análisis en otra, presentación en un tablero.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué recibe las respuestas de Forms?
# 2. ¿Para qué sirve BigQuery conectado?
# 3. ¿Qué es una fuente de verdad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una hoja de Sheets
# 2. Para analizar millones de filas
# 3. Una única hoja con los datos oficiales
# 
# </details>
# 
# ### Pregunta de práctica
# Para un tablero interactivo con datos de Sheets se usa…
# - A) Word
# - B) Paint
# - C) Calculadora
# - D) Looker Studio
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Conector directo con Sheets.
# 
# </details>

# ## GS3.4 · Gobierno, seguridad y buenas prácticas de colaboración (visión senior)
# 
# ### Explicado fácil
# Cuando muchas personas usan la misma hoja, hay que ordenar, proteger y documentar.
# 
# ### Desarrollo
# **Estructura:** hoja «Léeme» con propósito y responsables, hoja de parámetros, datos crudos separados de cálculos, convenciones de nombres y colores. **Seguridad:** permisos mínimos, grupos en lugar de personas, proteger rangos, evitar enlaces abiertos al público, y respaldos periódicos. **Escalabilidad:** cuando los datos crecen, mover el almacenamiento a BigQuery y dejar la hoja como interfaz.
# 
# #### 💬 Conversación de estudio: «Sheets senior»
# 
# **Ingeniera Karen:** IMPORTRANGE trae datos de otro libro; Apps Script automatiza tareas con JavaScript.
# 
# **Compañero Daniel:** ¿Y para tableros?
# 
# **Karen:** Conectamos con Looker Studio o BigQuery. Y cuidamos permisos: quién puede ver, comentar o editar.
# 
# ### Sintaxis clave
# 
# ```
# Léeme
# permisos mínimos
# hoja de control
# respaldo
# BigQuery para grandes volúmenes
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Lista de verificación antes de compartir:
# [ ] Hoja «Léeme» con propósito y responsable
# [ ] Rangos con fórmulas protegidos
# [ ] Permisos mínimos y por grupo
# [ ] Hoja de control (totales cuadran)
# [ ] Sin datos personales públicos
# [ ] Copia de respaldo y nombre de versión
# ```

# ### Ejercicios
# 1. ¿Para qué sirve una hoja Léeme?
# 2. ¿Cuándo pasar a BigQuery?
# 3. ¿Es Sheets una base de datos transaccional?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para documentar el propósito y responsables
# 2. Cuando el volumen supera la capacidad de la hoja
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# Una buena práctica de seguridad es…
# - A) Compartir a cualquiera con el enlace
# - B) Editar sin respaldo
# - C) Usar la misma clave
# - D) Dar el permiso mínimo necesario
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Principio de mínimo privilegio.
# 
# </details>
