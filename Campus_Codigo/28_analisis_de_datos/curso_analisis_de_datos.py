#!/usr/bin/env python
# coding: utf-8

# # Análisis de Datos
# 
# Limpieza y preparación con pandas, estadística aplicada, pruebas A/B, series de tiempo, segmentación, KPIs y comunicación de resultados.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **AD1**: 1. Cargar y explorar un conjunto de datos (EDA); 2. Valores faltantes: detectar y tratar; 3. Duplicados, atípicos y errores de formato; 4. Transformar: crear variables, agrupar y unir tablas
# - **AD2**: 1. Muestreo y el teorema del límite central; 2. Intervalos de confianza; 3. Pruebas de hipótesis: p-valor y errores; 4. Pruebas A/B y diseño de experimentos
# - **AD3**: 1. Series de tiempo: tendencia, estacionalidad y media móvil; 2. Segmentación de clientes con RFM y k-means; 3. Indicadores (KPI) y métricas de negocio; 4. Contar la historia con datos y construir un tablero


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


# # Bloque AD1

# ## AD1.1 · Cargar y explorar un conjunto de datos (EDA)
# 
# ### Explicado fácil
# Antes de cocinar, abres la nevera y miras qué hay. El análisis exploratorio (EDA) es abrir la nevera de los datos: tamaño, tipos, faltantes y rarezas.
# 
# ### Desarrollo
# El **análisis exploratorio (EDA)** responde: ¿qué tengo? Revisa estructura (filas, columnas, tipos), calidad (faltantes, duplicados, atípicos) y distribuciones.
# 
# ```python
# df.shape; df.info(); df.describe()
# df["ciudad"].value_counts()
# df.isna().sum()          # faltantes por columna
# df.nunique(); df.sample(5)
# ```
# 
# Documenta hallazgos y preguntas **antes** de modelar. Un EDA cuidadoso evita meses de trabajo sobre datos defectuosos.
# 
# ### Sintaxis clave
# 
# ```
# shape
# info
# describe
# value_counts
# isna().sum()
# nunique
# sample
# ```
# 


import pandas as pd
df = pd.DataFrame({"ciudad":["Quito","Guayaquil","Quito","Cuenca","Quito"],"monto":[120.5,80.0,None,45.2,300.0]})
print(df.shape)
print(df.isna().sum().to_dict())
print(df["ciudad"].value_counts().to_dict())
print(df["monto"].describe().round(2).to_dict())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (5, 2)
# {'ciudad': 0, 'monto': 1}
# {'Quito': 3, 'Guayaquil': 1, 'Cuenca': 1}
# {'count': 4.0, 'mean': 136.43, 'std': 113.31, 'min': 45.2, '25%': 71.3, '50%': 100.25, '75%': 165.38, 'max': 300.0}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace value_counts()?
# 2. ¿Qué muestra df.info()?
# 3. ¿Para qué sirve el EDA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuenta la frecuencia de cada valor
# 2. Tipos y no nulos por columna
# 3. Para entender y verificar los datos antes de modelar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué devuelve df.isna().sum()?
# - A) Las sumas
# - B) Los duplicados
# - C) Los tipos
# - D) Los faltantes por columna
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Cuenta valores nulos de cada columna.
# 
# </details>

# ## AD1.2 · Valores faltantes: detectar y tratar
# 
# ### Explicado fácil
# Si a una encuesta le faltan respuestas, puedes ignorar esas filas, rellenar con un valor razonable o preguntar de nuevo. Cada opción tiene consecuencias.
# 
# ### Desarrollo
# Tipos de faltantes: **MCAR** (al azar), **MAR** (dependen de otras variables), **MNAR** (dependen del propio valor, por ejemplo, quien gana mucho no declara ingresos). Estrategias: eliminar (`dropna`), imputar con media, mediana o moda, imputar por grupo, interpolar series de tiempo o modelar la imputación (KNN).
# 
# ```python
# df["edad"] = df["edad"].fillna(df["edad"].median())
# df["ingreso"] = df.groupby("ciudad")["ingreso"].transform(lambda s: s.fillna(s.median()))
# df["falta_ingreso"] = df["ingreso"].isna()   # indicador de faltante
# ```
# 
# ### Sintaxis clave
# 
# ```
# dropna
# fillna
# imputación por mediana / grupo
# MCAR / MAR / MNAR
# indicador de faltante
# ```
# 


import pandas as pd
df = pd.DataFrame({"depto":["A","A","B","B","B"],"sueldo":[500,None,700,None,800]})
df["sueldo_med"] = df["sueldo"].fillna(df["sueldo"].median())
df["sueldo_grupo"] = df["sueldo"].fillna(df.groupby("depto")["sueldo"].transform("median"))
print(df)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   depto  sueldo  sueldo_med  sueldo_grupo
# 0     A   500.0       500.0         500.0
# 1     A     NaN       700.0         500.0
# 2     B   700.0       700.0         700.0
# 3     B     NaN       700.0         750.0
# 4     B   800.0       800.0         800.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es MCAR?
# 2. ¿Qué es fuga de datos?
# 3. ¿Qué hace dropna?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Faltantes al azar completo
# 2. Usar información de prueba durante el entrenamiento
# 3. Elimina filas o columnas con nulos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué estrategia es más robusta con valores atípicos?
# - A) Poner cero
# - B) Imputar con la mediana
# - C) Duplicar filas
# - D) Imputar con la media
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La mediana no se afecta por extremos.
# 
# </details>

# ## AD1.3 · Duplicados, atípicos y errores de formato
# 
# ### Explicado fácil
# Dos clientes iguales con la misma factura inflan los ingresos; un sueldo de 99 999 999 arruina el promedio. Hay que detectarlos y decidir.
# 
# ### Desarrollo
# Duplicados: `df.duplicated()` y `drop_duplicates()`. **Atípicos:**
# 
# - Regla del IQR: fuera de $[\,Q_1-1{,}5\,\text{IQR},\;Q_3+1{,}5\,\text{IQR}\,]$.
# - z-score: $z=\dfrac{x-\mu}{\sigma}$, con $|z|>3$.
# 
# *Ejemplo:* si $Q_1=40$ y $Q_3=60$, el IQR es $20$ y el límite superior es $60+30=90$. Un atípico puede ser un error o un dato real valioso: **se investiga antes de borrar**. Formatos: `str.strip()`, `str.lower()`, `pd.to_datetime`, `pd.to_numeric(errors="coerce")`.
# 
# ### Sintaxis clave
# 
# ```
# duplicated
# IQR: Q1−1,5·IQR, Q3+1,5·IQR
# z = (x−μ)/σ
# str.strip
# to_datetime
# to_numeric
# ```
# 


import pandas as pd
s = pd.Series([10,12,11,13,12,95])
q1,q3 = s.quantile([.25,.75]); iqr = q3-q1
print("límites:", q1-1.5*iqr, q3+1.5*iqr)
print("atípicos:", s[(s<q1-1.5*iqr)|(s>q3+1.5*iqr)].tolist())
c = pd.Series([" Quito","quito ","QUITO"]).str.strip().str.title()
print(c.unique())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# límites: 9.0 15.0
# atípicos: [95]
# <StringArray>
# ['Quito']
# Length: 1, dtype: str
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué función elimina duplicados?
# 2. ¿Qué mide el z-score?
# 3. ¿Cómo pasar texto a fecha?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. drop_duplicates
# 2. Cuántas desviaciones se aleja un dato de la media
# 3. pd.to_datetime
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se debe hacer ante un atípico?
# - A) Duplicarlo
# - B) Borrarlo siempre
# - C) Investigarlo antes de decidir
# - D) Ignorarlo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Puede ser un error o un caso real valioso.
# 
# </details>

# ## AD1.4 · Transformar: crear variables, agrupar y unir tablas
# 
# ### Explicado fácil
# Con tablas de clientes y de pedidos, puedes responder cuánto compra cada ciudad: unes las tablas, agrupas y sumas.
# 
# ### Desarrollo
# **Ingeniería de variables:** ratios, diferencias, intervalos con `pd.cut`, componentes de fechas. **Agrupar:** `groupby` + `agg`. **Unir:** `merge` (`inner`, `left`, `right`, `outer`) con llaves; `concat` apila. **Reformar:** `pivot_table`, `melt`.
# 
# ```python
# res = df.groupby("ciudad").agg(ventas=("monto", "sum"), pedidos=("id", "count"))
# full = pedidos.merge(clientes, on="id_cliente", how="left")
# assert len(full) == len(pedidos)    # verificar que no se duplicaron filas
# ```
# 
# #### 💬 Conversación de estudio: «Datos sucios, decisiones sucias»
# 
# **Analista Sofía:** Me dieron un archivo de ventas de 50 000 filas. ¿Qué hago primero?
# 
# **Jefe Marcos:** Mirarlo antes de tocarlo: dimensiones, tipos de columnas y un resumen. Eso es el análisis exploratorio.
# 
# **Sofía:** Aquí hay 3 000 filas sin el precio. ¿Las borro?
# 
# **Marcos:** Depende. ¿Faltan al azar o siempre en una sola tienda? Si es un patrón, borrar sesga el análisis; quizá convenga imputar con la mediana o investigar el origen.
# 
# **Sofía:** También hay filas repetidas y un precio de 99 999.
# 
# **Marcos:** Los duplicados se eliminan; el valor extremo se revisa: puede ser un error de captura o una venta real. Ya limpio, creas variables como el mes y unes la tabla de productos.
# 
# **Sofía:** Entonces limpiar es tomar decisiones y documentarlas.
# 
# **Marcos:** Exacto: cada decisión se registra.
# 
# ### Sintaxis clave
# 
# ```
# groupby
# agg
# merge (how=)
# pivot_table
# melt
# pd.cut
# concat
# ```
# 


import pandas as pd
c = pd.DataFrame({"id":[1,2,3],"ciudad":["Quito","Cuenca","Quito"]})
p = pd.DataFrame({"cliente":[1,1,2,3,3],"monto":[10,20,5,40,60]})
m = p.merge(c, left_on="cliente", right_on="id", how="left")
print(m.groupby("ciudad")["monto"].agg(["sum","mean","count"]))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#         sum  mean  count
# ciudad                  
# Cuenca    5   5.0      1
# Quito   130  32.5      4
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace groupby?
# 2. ¿Qué hace pd.cut?
# 3. ¿Para qué sirve pivot_table?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Agrupa filas por una variable para resumir
# 2. Convierte números en intervalos
# 3. Resumir en forma de tabla dinámica
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de merge conserva todas las filas de la tabla izquierda?
# - A) inner
# - B) outer
# - C) cross
# - D) left
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. left conserva la izquierda aunque no haya coincidencia.
# 
# </details>

# # Bloque AD2

# ## AD2.1 · Muestreo y el teorema del límite central
# 
# ### Explicado fácil
# No hace falta probar toda la sopa para saber si tiene sal: una cucharada bien mezclada basta. Esa cucharada es la muestra.
# 
# ### Desarrollo
# **Población** frente a **muestra**. Tipos de muestreo: aleatorio simple, estratificado, por conglomerados y sistemático. El **sesgo de selección** arruina la inferencia aunque la muestra sea enorme.
# 
# **Teorema del límite central:** las medias de muestras grandes siguen aproximadamente una distribución normal, sin importar la forma original, con error estándar
# 
# $$EE=\frac{\sigma}{\sqrt{n}}$$
# 
# Para reducir el error a la mitad hay que **cuadruplicar** la muestra. Con $\sigma=10$ y $n=100$, $EE=1$.
# 
# ### Sintaxis clave
# 
# ```
# EE = σ/√n
# TLC
# muestreo aleatorio / estratificado
# sesgo de selección
# ```
# 


import numpy as np
rng = np.random.default_rng(0)
pobl = rng.exponential(10, 100000)
medias = [rng.choice(pobl, 50).mean() for _ in range(2000)]
print("media poblacional:", round(pobl.mean(),2))
print("media de medias:", round(np.mean(medias),2))
print("EE observado:", round(np.std(medias),2), "teórico:", round(pobl.std()/50**.5,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# media poblacional: 9.97
# media de medias: 9.96
# EE observado: 1.41 teórico: 1.42
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué dice el TLC?
# 2. ¿Qué es muestreo estratificado?
# 3. ¿Qué es sesgo de selección?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las medias muestrales tienden a una normal
# 2. Muestrear dentro de cada subgrupo
# 3. Una muestra que no representa a la población
# 
# </details>
# 
# ### Pregunta de práctica
# Al aumentar n, el error estándar…
# - A) Se vuelve cero
# - B) Aumenta
# - C) Disminuye
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. EE = σ/√n.
# 
# </details>

# ## AD2.2 · Intervalos de confianza
# 
# ### Explicado fácil
# En vez de decir 'el promedio es exactamente 72', dices 'estoy bastante seguro de que está entre 68 y 76'. Es más honesto.
# 
# ### Desarrollo
# Intervalo de confianza del 95 % para una media:
# 
# $$\bar{x}\pm t\cdot\frac{s}{\sqrt{n}}$$
# 
# Para una proporción: $\hat{p}\pm z\sqrt{\hat{p}(1-\hat{p})/n}$ con $z_{95\%}=1{,}96$.
# 
# *Ejemplo:* $\hat p=0{,}40$, $n=400$: $EE=\sqrt{0{,}4\cdot0{,}6/400}=0{,}0245$; margen $=1{,}96\cdot0{,}0245\approx0{,}048$; intervalo $\approx[35{,}2\,\%,\,44{,}8\,\%]$.
# 
# **Interpretación correcta:** si repitiéramos el muestreo muchas veces, el 95 % de los intervalos construidos contendría el valor verdadero. No es «95 % de probabilidad de que el parámetro esté en este intervalo».
# 
# ### Sintaxis clave
# 
# ```
# x̄ ± t·s/√n
# p̂ ± z·√(p̂(1−p̂)/n)
# z95 = 1,96
# ```
# 


import numpy as np
from scipy import stats
x = np.array([68,74,71,69,77,73,70,75])
m, ee = x.mean(), stats.sem(x)
print(stats.t.interval(0.95, len(x)-1, loc=m, scale=ee))
p, n = 0.42, 400
print(round(p-1.96*(p*(1-p)/n)**.5,3), round(p+1.96*(p*(1-p)/n)**.5,3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (np.float64(69.50260002658133), np.float64(74.74739997341867))
# 0.372 0.468
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué valor z corresponde a 95 %?
# 2. ¿De qué depende el ancho?
# 3. ¿Cuál es la interpretación correcta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1,96
# 2. De la variabilidad, el nivel de confianza y n
# 3. El método captura el valor verdadero en el 95 % de las repeticiones
# 
# </details>
# 
# ### Pregunta de práctica
# Un intervalo de confianza más ancho indica…
# - A) Más incertidumbre
# - B) Más certeza
# - C) Mejor modelo
# - D) Menos variación
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Abarca más valores posibles.
# 
# </details>

# ## AD2.3 · Pruebas de hipótesis: p-valor y errores
# 
# ### Explicado fácil
# Un juicio: se presume inocente (H₀) y se busca evidencia. El p-valor dice qué tan raras serían las pruebas si el acusado fuera inocente.
# 
# ### Desarrollo
# Se plantea $H_0$ (no hay efecto) y $H_1$. Se fija $\alpha$ (usualmente $0{,}05$). Si $p<\alpha$ se rechaza $H_0$.
# 
# | | $H_0$ verdadera | $H_0$ falsa |
# |---|---|---|
# | Rechazo | Error tipo I (falso positivo) | Acierto (potencia $=1-\beta$) |
# | No rechazo | Acierto | Error tipo II (falso negativo) |
# 
# El **p-valor** es la probabilidad de observar datos tan extremos **si $H_0$ fuera cierta**; no es la probabilidad de que $H_0$ sea cierta. Reporta también el **tamaño del efecto** (d de Cohen): con muestras enormes, diferencias triviales salen «significativas».
# 
# ### Sintaxis clave
# 
# ```
# H₀ / H₁
# α = 0,05
# p-valor
# error I y II
# potencia
# tamaño del efecto (d de Cohen)
# ```
# 


import numpy as np
from scipy import stats
a = np.array([12.1,11.8,12.5,12.0,11.9,12.3])
b = np.array([12.9,13.1,12.7,13.4,12.8,13.0])
t, p = stats.ttest_ind(a, b)
print("t =", round(t,2), " p =", round(p,5))
d = (b.mean()-a.mean())/np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2)
print("d de Cohen =", round(d,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# t = -6.01  p = 0.00013
# d de Cohen = 3.47
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el p-valor?
# 2. ¿Qué es la potencia?
# 3. ¿Qué es un falso negativo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La probabilidad de datos tan extremos si H₀ fuera cierta
# 2. La probabilidad de detectar un efecto real
# 3. Error tipo II
# 
# </details>
# 
# ### Pregunta de práctica
# Un error tipo I es…
# - A) Rechazar H₀ siendo verdadera
# - B) No detectar un efecto real
# - C) Un error de cálculo
# - D) Tener pocos datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Falso positivo.
# 
# </details>

# ## AD2.4 · Pruebas A/B y diseño de experimentos
# 
# ### Explicado fácil
# Para saber si un botón verde vende más que el azul, muestras cada versión a mitad de los visitantes al azar y comparas.
# 
# ### Desarrollo
# Una **prueba A/B** asigna usuarios **al azar** a control (A) y tratamiento (B). Se define de antemano: métrica principal, efecto mínimo detectable (MDE), tamaño de muestra (según MDE, $\alpha$ y potencia) y duración. Se analiza con prueba de proporciones o t.
# 
# Errores comunes: **mirar los resultados a medias y parar cuando sale significativo** (*peeking*), probar muchas métricas sin corregir (Bonferroni), usar muestras no aleatorias y no considerar efectos de novedad o estacionalidad.
# 
# #### 💬 Conversación de estudio: «¿Es real la diferencia?»
# 
# **Gerente Paula:** Con el botón verde vendimos 5,2 % y con el azul 4,8 %. ¿Dejamos el verde?
# 
# **Analista Iván:** Todavía no. Con una muestra pequeña la diferencia puede ser azar. Calculo un intervalo de confianza para cada tasa.
# 
# **Paula:** ¿Qué significa eso?
# 
# **Iván:** Un rango plausible para el valor real. Si los intervalos se traslapan mucho, no hay evidencia clara. Luego hago una prueba de hipótesis: el p-valor es la probabilidad de ver una diferencia así si en realidad no hubiera ninguna.
# 
# **Paula:** ¿Y si p es 0,30?
# 
# **Iván:** No se rechaza la hipótesis nula: no demostramos diferencia. Y para la próxima prueba A/B, calculamos el tamaño de muestra antes de empezar y no la detenemos apenas «se ve bien».
# 
# ### Sintaxis clave
# 
# ```
# aleatorización
# MDE
# tamaño de muestra
# prueba de proporciones
# peeking
# Bonferroni
# ```
# 


import numpy as np
from scipy import stats
A = (200, 4000)   # conversiones, visitantes
B = (260, 4000)
pA, pB = A[0]/A[1], B[0]/B[1]
p = (A[0]+B[0])/(A[1]+B[1])
z = (pB-pA)/np.sqrt(p*(1-p)*(1/A[1]+1/B[1]))
print("A:", pA, "B:", pB, "z =", round(z,2), "p =", round(2*(1-stats.norm.cdf(abs(z))),4))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A: 0.05 B: 0.065 z = 2.88 p = 0.004
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Por qué aleatorizar?
# 2. ¿Qué corrige Bonferroni?
# 3. ¿Qué se define antes de empezar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que los grupos sean comparables
# 2. Las comparaciones múltiples
# 3. Métrica, tamaño de muestra y duración
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el 'peeking' en una prueba A/B?
# - A) Un tipo de gráfico
# - B) Usar dos métricas
# - C) Mirar resultados antes de terminar y decidir prematuramente
# - D) Aleatorizar
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Infla los falsos positivos.
# 
# </details>

# # Bloque AD3

# ## AD3.1 · Series de tiempo: tendencia, estacionalidad y media móvil
# 
# ### Explicado fácil
# Las ventas de helados suben cada verano (estacionalidad), crecen año a año (tendencia) y tienen días raros (ruido). Separarlos ayuda a entender y predecir.
# 
# ### Desarrollo
# Componentes: **tendencia**, **estacionalidad**, ciclo y ruido.
# 
# ```python
# s = df.set_index("fecha")["ventas"]
# mensual = s.resample("M").sum()
# movil = mensual.rolling(3).mean()      # media móvil
# var = mensual.pct_change()             # variación porcentual
# ```
# 
# Se verifica la **estacionariedad** (media y varianza estables). Pronósticos simples: ingenuo, media móvil, suavizado exponencial. **La validación debe ser temporal**: nunca mezcles pasado y futuro al azar.
# 
# ### Sintaxis clave
# 
# ```
# tendencia
# estacionalidad
# rolling
# resample
# pct_change
# validación temporal
# ```
# 


import pandas as pd, numpy as np
idx = pd.date_range("2026-01-01", periods=12, freq="MS")
v = pd.Series([100,104,98,110,120,118,125,130,128,140,150,148], index=idx)
print(v.rolling(3).mean().round(1).tail(4).to_dict())
print((v.pct_change()*100).round(1).tail(3).tolist())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {Timestamp('2026-09-01 00:00:00'): 127.7, Timestamp('2026-10-01 00:00:00'): 132.7, Timestamp('2026-11-01 00:00:00'): 139.3, Timestamp('2026-12-01 00:00:00'): 146.0}
# [9.4, 7.1, -1.3]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace rolling(3).mean()?
# 2. ¿Qué es estacionalidad?
# 3. ¿Qué hace pct_change?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Calcula la media móvil de 3 periodos
# 2. Patrones que se repiten cada cierto periodo
# 3. Calcula la variación porcentual
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se valida un modelo de series de tiempo?
# - A) Sin datos de prueba
# - B) Entrenando con el pasado y probando con el futuro
# - C) Con la media
# - D) Con barajado aleatorio
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Respetar el orden temporal.
# 
# </details>

# ## AD3.2 · Segmentación de clientes con RFM y k-means
# 
# ### Explicado fácil
# No todos los clientes son iguales: unos compran seguido y mucho, otros desaparecieron. Agruparlos permite tratarlos diferente.
# 
# ### Desarrollo
# **RFM:** Recencia (días desde la última compra), Frecuencia (número de compras) y Monetario (gasto total). Se puntúa cada dimensión (por ejemplo, de 1 a 5) y se segmenta: campeones, leales, en riesgo, perdidos.
# 
# **K-means** agrupa por cercanía: se **estandarizan** las variables, se elige $k$ con el método del codo y la silueta y se **perfila** cada grupo (¿en qué se distingue?). Un segmento solo es útil si lleva a una acción distinta.
# 
# ### Sintaxis clave
# 
# ```
# RFM
# estandarizar
# k-means
# método del codo
# silueta
# perfilar segmentos
# ```
# 


import pandas as pd, numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
d = pd.DataFrame({"R":[5,10,300,280,7,15],"F":[20,15,1,2,18,12],"M":[900,700,40,60,850,600]})
X = StandardScaler().fit_transform(d)
d["seg"] = KMeans(2, n_init=10, random_state=0).fit_predict(X)
print(d.groupby("seg").mean().round(0))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#          R     F      M
# seg                    
# 0    290.0   2.0   50.0
# 1      9.0  16.0  762.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Por qué estandarizar antes de k-means?
# 2. ¿Cómo se elige k?
# 3. ¿Para qué sirve segmentar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para que ninguna variable domine por su escala
# 2. Con el método del codo o la silueta
# 3. Para aplicar acciones distintas a cada grupo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa la R de RFM?
# - A) Recencia
# - B) Regresión
# - C) Riesgo
# - D) Rango
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Qué tan reciente fue la última compra.
# 
# </details>

# ## AD3.3 · Indicadores (KPI) y métricas de negocio
# 
# ### Explicado fácil
# El tablero del auto muestra velocidad y combustible, no cada válvula del motor. Un KPI es una cifra que resume si vas bien.
# 
# ### Desarrollo
# Un buen KPI es medible, relevante, accionable y tiene meta. Ejemplos:
# 
# - Conversión $=\dfrac{\text{compras}}{\text{visitas}}$; *churn* $=\dfrac{\text{cancelados}}{\text{clientes}}$.
# - **CAC** (costo de adquirir un cliente) y **LTV** (valor de vida): conviene $\text{LTV}/\text{CAC}>3$.
# - NPS, ticket promedio, rotación de inventario, OEE (producción).
# 
# Distingue métricas de vanidad de las accionables. Cuidado con la **paradoja de Simpson**: una tendencia global puede invertirse al separar por grupos.
# 
# ### Sintaxis clave
# 
# ```
# conversión = compras/visitas
# churn = cancelados/clientes
# LTV
# CAC
# NPS
# paradoja de Simpson
# ```
# 


import pandas as pd
d = pd.DataFrame({"mes":["ene","feb","mar"],"visitas":[10000,12000,11000],"compras":[300,420,330],"ingresos":[15000,22000,17000]})
d["conversion_%"] = (d["compras"]/d["visitas"]*100).round(2)
d["ticket"] = (d["ingresos"]/d["compras"]).round(1)
print(d)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#    mes  visitas  compras  ingresos  conversion_%  ticket
# 0  ene    10000      300     15000           3.0    50.0
# 1  feb    12000      420     22000           3.5    52.4
# 2  mar    11000      330     17000           3.0    51.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el churn?
# 2. ¿Qué es el ticket promedio?
# 3. ¿Qué es la paradoja de Simpson?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El porcentaje de clientes que cancelan
# 2. Ingresos ÷ número de compras
# 3. Una tendencia que se invierte al separar por grupos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es una métrica de vanidad?
# - A) Una cifra que luce bien pero no guía decisiones
# - B) Un KPI financiero
# - C) Un ratio
# - D) Un error
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. No es accionable.
# 
# </details>

# ## AD3.4 · Contar la historia con datos y construir un tablero
# 
# ### Explicado fácil
# Un buen análisis no entrega 50 gráficos: entrega una historia con inicio (la pregunta), nudo (lo que encontraste) y desenlace (lo que hay que hacer).
# 
# ### Desarrollo
# Estructura: **pregunta → hallazgo clave → evidencia → recomendación**. Conoce a tu audiencia (gerente: decisiones; técnico: método). Un gráfico por mensaje, títulos que dicen la conclusión («Las ventas cayeron 12 % por la ciudad X»), jerarquía visual y mínima decoración. Un tablero muestra KPIs arriba y detalle abajo. Declara siempre **supuestos y límites** del análisis: la honestidad sobre la incertidumbre da credibilidad.
# 
# #### 💬 Conversación de estudio: «Del dato a la historia»
# 
# **Directora Elena:** Tenemos tres años de ventas mensuales. ¿Qué ves?
# 
# **Analista Mateo:** Una tendencia creciente y un pico en diciembre cada año: estacionalidad. Con una media móvil de 3 meses se ve más clara.
# 
# **Elena:** Y los clientes, ¿son todos iguales?
# 
# **Mateo:** No. Con RFM los ordeno por recencia, frecuencia y monto; y con k-means salen cuatro grupos, desde los fieles hasta los que casi se van.
# 
# **Elena:** ¿Qué indicadores pongo en el tablero?
# 
# **Mateo:** Pocos y accionables: ventas, margen, clientes activos y tasa de recompra, cada uno con su meta. Y una frase que diga qué decidir: «Reactivar al grupo que no compra hace 90 días».
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{pregunta } \to \text{hallazgo } \to \text{evidencia } \to \text{recomendación}$$
# - título-conclusión
# - dashboard
# - supuestos y límites
# 

# ### Otro ejemplo
# 
# ```
# Plantilla de informe de una página:
# 1. Pregunta: ¿por qué cayeron las ventas en septiembre?
# 2. Hallazgo: -12 %, concentrado en Guayaquil y en la categoría Hogar
# 3. Evidencia: gráfico de barras por ciudad y categoría
# 4. Recomendación: reponer inventario y reactivar la promoción
# 5. Límites: datos de 8 semanas; no incluye ventas en línea
# ```

# ### Ejercicios
# 1. ¿Qué estructura sigue una buena historia de datos?
# 2. ¿Qué va arriba en un dashboard?
# 3. ¿Qué se documenta siempre?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pregunta, hallazgo, evidencia y recomendación
# 2. Los KPIs principales
# 3. Supuestos, fuentes y limitaciones
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué debe decir el título de un gráfico en una presentación ejecutiva?
# - A) El tipo de gráfico
# - B) El nombre de la variable
# - C) La conclusión
# - D) La fuente
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El título cuenta la historia.
# 
# </details>
