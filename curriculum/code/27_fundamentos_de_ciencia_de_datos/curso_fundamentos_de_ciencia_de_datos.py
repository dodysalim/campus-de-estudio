#!/usr/bin/env python
# coding: utf-8

# # Fundamentos de Ciencia de Datos
# 
# Qué es la ciencia de datos, el ciclo de un proyecto, tipos de datos, estadística descriptiva, primeros modelos, ética y ruta profesional.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **CD1**: 1. Qué es la ciencia de datos y para qué sirve; 2. El ciclo de un proyecto de datos; 3. Tipos de datos y de variables; 4. Datos, información y conocimiento
# - **CD2**: 1. Python y pandas para empezar; 2. Medidas de resumen: media, mediana y moda; 3. Visualización básica: elegir el gráfico correcto; 4. Correlación y relación entre variables
# - **CD3**: 1. Aprendizaje supervisado vs no supervisado; 2. Tu primer modelo y su evaluación; 3. Ética, privacidad y sesgo en los datos; 4. Ruta profesional: de cero a científico de datos senior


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


# # Bloque CD1

# ## CD1.1 · Qué es la ciencia de datos y para qué sirve
# 
# ### Explicado fácil
# Imagina un restaurante: tiene miles de comandas guardadas. La ciencia de datos es leer esas comandas para descubrir qué plato se vende más, a qué hora hay más gente y qué conviene preparar mañana.
# 
# ### Desarrollo
# La **ciencia de datos** combina estadística, programación y conocimiento del negocio para convertir datos en decisiones. Responde cuatro tipos de preguntas:
# 
# | Tipo | Pregunta | Ejemplo |
# |---|---|---|
# | Descriptivo | ¿Qué pasó? | Ventas del último mes |
# | Diagnóstico | ¿Por qué pasó? | ¿Por qué cayeron en Guayaquil? |
# | Predictivo | ¿Qué pasará? | Ventas del próximo trimestre |
# | Prescriptivo | ¿Qué hago? | Cuánto inventario pedir |
# 
# Roles: **analista** (describe y comunica), **científico de datos** (modela y predice) e **ingeniero de datos** (construye y mantiene los flujos de datos).
# 
# ### Fórmulas y reglas
# 
# - Descriptivo
# - Diagnóstico
# - Predictivo
# - Prescriptivo
# - analista / científico / ingeniero
# 

# ### Otro ejemplo
# 
# ```
# Ejemplo: tienda de ropa
# Descriptivo:   vendimos 1 200 camisas en octubre
# Diagnóstico:   subió 20 % porque hubo descuento
# Predictivo:    en noviembre venderemos ≈ 1 350
# Prescriptivo:  conviene reponer 400 camisas antes del 25
# ```

# ### Ejercicios
# 1. ¿Qué rol construye las tuberías de datos?
# 2. ¿Qué responde el análisis prescriptivo?
# 3. ¿Qué tres áreas combina la ciencia de datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ingeniero de datos
# 2. Qué acción tomar
# 3. Estadística, programación y conocimiento del negocio
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de pregunta es '¿qué venderemos el próximo mes?'
# - A) Descriptiva
# - B) Diagnóstica
# - C) Prescriptiva
# - D) Predictiva
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Mira hacia el futuro con base en datos pasados.
# 
# </details>

# ## CD1.2 · El ciclo de un proyecto de datos
# 
# ### Explicado fácil
# Cocinar bien exige pasos: saber qué quiere el comensal, comprar ingredientes, limpiarlos, cocinar, probar y servir. Un proyecto de datos también sigue pasos y a veces hay que volver atrás.
# 
# ### Desarrollo
# El ciclo estándar (**CRISP-DM**) tiene seis fases: (1) entender el negocio, (2) entender los datos, (3) **preparar los datos** (suele ocupar 60–80 % del tiempo), (4) modelar, (5) evaluar y (6) desplegar y monitorear.
# 
# Es **iterativo**: un mal resultado en la evaluación obliga a volver a preparar datos o incluso a replantear la pregunta. Un error frecuente es saltar a modelar sin haber definido qué decisión va a mejorar el modelo.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Negocio } \to \text{Datos } \to \text{Preparación } \to \text{Modelado } \to \text{Evaluación } \to \text{Despliegue}$$
# 

# ### Otro ejemplo
# 
# ```
# 1. Negocio: reducir la cancelación de clientes
# 2. Datos: historial de compras y reclamos
# 3. Preparación: limpiar, unir tablas, crear variables
# 4. Modelado: predecir quién cancelará
# 5. Evaluación: ¿acierta lo suficiente?
# 6. Despliegue: lista semanal para el equipo comercial
# ```

# ### Ejercicios
# 1. ¿Cómo se llama el ciclo estándar de seis fases?
# 2. ¿Con qué empieza un proyecto?
# 3. ¿El ciclo es lineal o iterativo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. CRISP-DM
# 2. Con una pregunta de negocio medible
# 3. Iterativo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué fase suele consumir más tiempo?
# - A) Despliegue
# - B) Preparación de datos
# - C) Presentación
# - D) Modelado
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Limpiar y unir datos es lo más laborioso.
# 
# </details>

# ## CD1.3 · Tipos de datos y de variables
# 
# ### Explicado fácil
# No es lo mismo medir con una regla (estatura) que contar personas o preguntar el color favorito. El tipo de dato decide qué cuentas y gráficos tienen sentido.
# 
# ### Desarrollo
# **Cuantitativas:** continuas (estatura, peso: cualquier valor en un intervalo) y discretas (número de hijos: enteros). **Cualitativas:** nominales (ciudad, sin orden) y ordinales (nivel educativo, con orden).
# 
# Escalas de medida: nominal, ordinal, de **intervalo** (temperatura en °C: el cero es arbitrario) y de **razón** (peso: el cero es real y tiene sentido decir «el doble»). La escala determina qué operaciones y gráficos son válidos: promediar un código postal no tiene sentido.
# 
# ### Sintaxis clave
# 
# ```
# Cuantitativa (continua / discreta)
# Cualitativa (nominal / ordinal)
# escalas nominal, ordinal, intervalo, razón
# ```
# 


import pandas as pd
df = pd.DataFrame({"edad":[23,31,45],"ciudad":["Quito","Cuenca","Quito"],"nivel":["medio","alto","bajo"]})
df["ciudad"] = df["ciudad"].astype("category")
df["nivel"] = pd.Categorical(df["nivel"], categories=["bajo","medio","alto"], ordered=True)
print(df.dtypes)
print(df["nivel"].max())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# edad         int64
# ciudad    category
# nivel     category
# dtype: object
# alto
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Ejemplo de variable discreta?
# 2. ¿Qué escala tiene cero absoluto?
# 3. ¿Un JSON es qué tipo de dato?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Número de hijos
# 2. De razón
# 3. Semiestructurado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿'Nivel educativo' (básico, medio, superior) es una variable…?
# - A) Continua
# - B) Ordinal
# - C) De razón
# - D) Nominal
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tiene categorías con orden natural.
# 
# </details>

# ## CD1.4 · Datos, información y conocimiento
# 
# ### Explicado fácil
# Un número suelto (37,5) es un dato. '37,5 °C de temperatura' es información. 'Tengo fiebre y debo ir al médico' es conocimiento.
# 
# ### Desarrollo
# **Dato:** hecho crudo sin contexto («37»). **Información:** dato con contexto («37 °C en el paciente»). **Conocimiento:** información interpretada para decidir («tiene fiebre → atención»). La pirámide **DIKW** añade la sabiduría.
# 
# Fuentes: bases de datos, CSV/Excel, APIs, páginas web, sensores. **Calidad de datos:** exactitud, completitud, consistencia, actualidad y unicidad. Datos de mala calidad producen conclusiones malas aunque el modelo sea excelente («basura entra, basura sale»).
# 
# #### 💬 Conversación de estudio: «¿Qué hace un científico de datos?»
# 
# **Estudiante Valentina:** Mi tío dice que la ciencia de datos es «adivinar el futuro».
# 
# **Profesor Alejandro:** Más bien es usar datos para responder preguntas y tomar mejores decisiones. Un proyecto sigue un ciclo: definir la pregunta, obtener datos, limpiarlos, analizarlos, modelar y comunicar.
# 
# **Valentina:** ¿Y qué tipos de datos hay?
# 
# **Alejandro:** Numéricos y categóricos. Dato es lo crudo, información es el dato con contexto, y conocimiento es lo que usas para decidir.
# 
# **Valentina:** Entonces empieza por la pregunta, no por la herramienta.
# 
# **Alejandro:** Así es.
# 
# ### Sintaxis clave
# 
# ```
# DIKW
# fuentes
# exactitud
# completitud
# consistencia
# actualidad
# unicidad
# ```
# 


import pandas as pd
d = pd.DataFrame({"id":[1,2,2,4],"edad":[25,None,31,-5]})
print("Filas duplicadas por id:", d["id"].duplicated().sum())
print("Edades faltantes:", d["edad"].isna().sum())
print("Edades inválidas:", (d["edad"] < 0).sum())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Filas duplicadas por id: 1
# Edades faltantes: 1
# Edades inválidas: 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un dato?
# 2. ¿Qué significa DIKW?
# 3. ¿Qué es la calidad de datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un hecho crudo sin contexto
# 2. Dato, información, conocimiento, sabiduría
# 3. Qué tan exactos, completos y consistentes son
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es un problema de completitud?
# - A) Un valor faltante
# - B) Un duplicado
# - C) Una edad negativa
# - D) Una fecha vieja
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Falta el dato.
# 
# </details>

# # Bloque CD2

# ## CD2.1 · Python y pandas para empezar
# 
# ### Explicado fácil
# pandas es una hoja de cálculo programable: la misma idea que Excel, pero capaz de manejar millones de filas y repetirse sola.
# 
# ### Desarrollo
# Pila estándar: **Python**, NumPy (cálculo numérico), **pandas** (tablas), Matplotlib/Seaborn (gráficos), scikit-learn (modelos) y Jupyter (cuadernos). En pandas, el `DataFrame` es la tabla y la `Series` una columna.
# 
# ```python
# import pandas as pd
# df = pd.read_csv("ventas.csv")
# print(df.shape)          # (filas, columnas)
# df.head()                # primeras filas
# df.info()                # tipos y nulos
# df.describe()            # resumen estadístico
# df.loc[df["ciudad"] == "Quito", "monto"]
# ```
# 
# ### Sintaxis clave
# 
# ```
# pd.read_csv
# head
# info
# describe
# shape
# loc / iloc
# ```
# 


import pandas as pd
ventas = pd.DataFrame({"mes":["ene","feb","mar","abr"],"unidades":[120,150,90,200],"precio":[10.0,10.0,11.5,11.5]})
ventas["ingreso"] = ventas["unidades"] * ventas["precio"]
print(ventas)
print(ventas["ingreso"].describe().round(1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#    mes  unidades  precio  ingreso
# 0  ene       120    10.0   1200.0
# 1  feb       150    10.0   1500.0
# 2  mar        90    11.5   1035.0
# 3  abr       200    11.5   2300.0
# count       4.0
# mean     1508.8
# std       561.5
# min      1035.0
# 25%      1158.8
# 50%      1350.0
# 75%      1700.0
# max      2300.0
# Name: ingreso, dtype: float64
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace df.head()?
# 2. ¿Qué es una Series?
# 3. ¿Qué librería hace gráficos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Muestra las primeras filas
# 2. Una columna de un DataFrame
# 3. Matplotlib
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un DataFrame?
# - A) Un modelo
# - B) Una tabla con filas y columnas
# - C) Una base de datos
# - D) Un gráfico
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es la estructura de tabla de pandas.
# 
# </details>

# ## CD2.2 · Medidas de resumen: media, mediana y moda
# 
# ### Explicado fácil
# Si en un bus viajan 9 estudiantes con 1 dólar y un millonario con 1 000 000, el 'promedio' dirá que todos son ricos. La mediana cuenta la historia real.
# 
# ### Desarrollo
# - **Media:** $\bar{x}=\dfrac{\sum x_i}{n}$; sensible a extremos.
# - **Mediana:** valor central ordenado; robusta.
# - **Moda:** valor más frecuente.
# - **Desviación estándar muestral:** $s=\sqrt{\dfrac{\sum (x_i-\bar{x})^2}{n-1}}$.
# - **IQR** $=Q_3-Q_1$.
# 
# *Ejemplo:* sueldos 400, 420, 450, 480, 3000. La media es $950$, pero la mediana es $450$: el valor extremo distorsiona la media, por eso para ingresos se reporta la mediana.
# 
# ### Sintaxis clave
# 
# ```
# media = Σx / n
# mediana
# moda
# s = √(Σ(x−x̄)²/(n−1))
# IQR = Q3 − Q1
# ```
# 


import numpy as np
sueldos = np.array([400,420,450,430,410,440,5000])
print("media:", round(sueldos.mean(),1))
print("mediana:", np.median(sueldos))
print("desv. estándar:", round(sueldos.std(ddof=1),1))
q1,q3 = np.percentile(sueldos,[25,75])
print("IQR:", q3-q1)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# media: 1078.6
# mediana: 430.0
# desv. estándar: 1729.3
# IQR: 30.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el IQR?
# 2. ¿Qué mide la desviación estándar?
# 3. ¿Qué es la moda?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Q3 − Q1
# 2. La dispersión respecto a la media
# 3. El valor más frecuente
# 
# </details>
# 
# ### Pregunta de práctica
# Con datos muy sesgados conviene resumir con…
# - A) El máximo
# - B) La mediana
# - C) La suma
# - D) La media
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La mediana no se distorsiona con extremos.
# 
# </details>

# ## CD2.3 · Visualización básica: elegir el gráfico correcto
# 
# ### Explicado fácil
# Cada pregunta tiene su gráfico: comparar (barras), ver evolución (líneas), ver cómo se reparten los datos (histograma), ver relación (puntos).
# 
# ### Desarrollo
# | Pregunta | Gráfico |
# |---|---|
# | Comparar categorías | Barras |
# | Tendencia en el tiempo | Líneas |
# | Distribución de una variable numérica | Histograma |
# | Mediana, cuartiles, atípicos | Caja (*boxplot*) |
# | Relación entre dos numéricas | Dispersión |
# 
# Evita gráficos 3D y circulares con muchas rebanadas. Ejes con unidades, título que diga la conclusión, y el eje de barras debe comenzar en cero.
# 
# ### Sintaxis clave
# 
# ```
# barras → comparar
# líneas → tendencia
# histograma → distribución
# dispersión → relación
# boxplot → atípicos
# ```
# 


import numpy as np
rng = np.random.default_rng(1)
edades = rng.normal(35, 8, 1000)
conteos, bordes = np.histogram(edades, bins=6)
for c, b in zip(conteos, bordes):
    print(f"{b:5.1f}  " + "█" * (c // 20))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   6.6  
#  16.3  ██████
#  26.1  █████████████████████
#  35.8  ██████████████████
#  45.5  ███
#  55.3  
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué se usa un boxplot?
# 2. ¿Qué gráfico sirve para tendencias?
# 3. ¿Por qué evitar ejes truncados?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para ver mediana, cuartiles y atípicos
# 2. El de líneas
# 3. Porque exageran las diferencias
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué gráfico muestra mejor la distribución de una variable?
# - A) Circular
# - B) Líneas
# - C) Embudo
# - D) Histograma
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Agrupa valores en intervalos.
# 
# </details>

# ## CD2.4 · Correlación y relación entre variables
# 
# ### Explicado fácil
# Más helados vendidos coincide con más ahogados en la playa. ¿Los helados ahogan? No: el calor aumenta ambos. Correlación no es causalidad.
# 
# ### Desarrollo
# El coeficiente de **Pearson** $r=\dfrac{\operatorname{cov}(X,Y)}{\sigma_X\sigma_Y}$ cumple $-1\le r\le 1$: cerca de $1$, relación lineal positiva; cerca de $-1$, negativa; cerca de $0$, sin relación **lineal**. **Spearman** usa rangos y mide relaciones monótonas.
# 
# **Correlación no implica causalidad:** puede deberse al azar, a una tercera variable (las ventas de helado y los ahogamientos suben en verano) o a causalidad inversa. Siempre grafica: el mismo $r$ puede esconder formas muy distintas.
# 
# #### 💬 Conversación de estudio: «Primeras herramientas»
# 
# **Alumno Camilo:** Tengo las notas de 30 estudiantes: 8, 9, 9, 7 y un 2.
# 
# **Tutora Sara:** Calcula la media y la mediana. ¿Cuál resiste mejor al 2?
# 
# **Camilo:** La mediana, porque la media baja por el dato extremo.
# 
# **Sara:** Bien. ¿Qué gráfico usarías para comparar el promedio por curso?
# 
# **Camilo:** Barras. Y para ver la relación entre horas de estudio y nota, dispersión.
# 
# **Sara:** Y recuerda: correlación no es causalidad.
# 
# ### Sintaxis clave
# 
# ```
# r = cov(X,Y)/(σx·σy)
# −1 ≤ r ≤ 1
# correlación ≠ causalidad
# ```
# 


import numpy as np
horas = np.array([1,2,3,4,5,6])
nota = np.array([52,58,63,70,74,81])
print("r =", round(np.corrcoef(horas, nota)[0,1], 3))
print("r² =", round(np.corrcoef(horas, nota)[0,1]**2, 3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# r = 0.998
# r² = 0.997
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Correlación implica causalidad?
# 2. ¿Qué es una variable confusora?
# 3. ¿Cómo se prueba causalidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. Una variable oculta que influye en ambas
# 3. Con experimentos controlados
# 
# </details>
# 
# ### Pregunta de práctica
# Si r = −0,9, la relación es…
# - A) Inexistente
# - B) Fuerte y positiva
# - C) Fuerte y negativa
# - D) Débil
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cercano a −1: cuando una sube, la otra baja.
# 
# </details>

# # Bloque CD3

# ## CD3.1 · Aprendizaje supervisado vs no supervisado
# 
# ### Explicado fácil
# Supervisado: aprendes con un profesor que te muestra ejemplos con respuesta. No supervisado: te dan fotos sin etiqueta y las agrupas por parecido.
# 
# ### Desarrollo
# - **Supervisado:** hay variable objetivo conocida. *Clasificación* (categoría: ¿spam?) y *regresión* (número: precio).
# - **No supervisado:** sin etiqueta; *clustering* y reducción de dimensiones.
# - **Por refuerzo:** un agente aprende por recompensas.
# 
# Flujo básico: separar **entrenamiento** y **prueba** (`train/test`) para medir cómo se comporta el modelo con datos que nunca vio.
# 
# ### Sintaxis clave
# 
# ```
# supervisado (clasificación, regresión)
# no supervisado (clustering)
# por refuerzo
# train/test
# ```
# 


from sklearn.cluster import KMeans
import numpy as np
X = np.array([[1,1],[1.5,2],[1,1.5],[8,8],[9,8.5],[8.5,9]])
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit(X)
print(km.labels_)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1 1 1 0 0 0]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una variable objetivo?
# 2. ¿Ejemplo de no supervisado?
# 3. ¿Para qué dividir en entrenamiento y prueba?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Lo que queremos predecir
# 2. Agrupar clientes sin etiquetas
# 3. Para medir con datos que el modelo no vio
# 
# </details>
# 
# ### Pregunta de práctica
# Predecir el precio de una casa es…
# - A) Regresión
# - B) Clasificación
# - C) Clustering
# - D) Refuerzo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La salida es un número.
# 
# </details>

# ## CD3.2 · Tu primer modelo y su evaluación
# 
# ### Explicado fácil
# Un examen de práctica sirve si no te sabes las respuestas de memoria. Por eso un modelo se evalúa con datos que no vio.
# 
# ### Desarrollo
# ```python
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error
# X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
# m = LinearRegression().fit(X_tr, y_tr)
# print(mean_absolute_error(y_te, m.predict(X_te)))
# ```
# 
# Regresión: MAE, RMSE, $R^2$. Clasificación: exactitud, precisión, sensibilidad (*recall*), F1 y matriz de confusión. **Sobreajuste:** el modelo memoriza el entrenamiento y falla con datos nuevos; se detecta comparando el error de entrenamiento con el de prueba.
# 
# ### Sintaxis clave
# 
# ```
# train_test_split
# fit
# predict
# accuracy
# precisión
# recall
# F1
# sobreajuste
# ```
# 


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
X, y = load_iris(return_X_y=True)
Xe, Xp, ye, yp = train_test_split(X, y, test_size=0.3, random_state=42)
m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xe, ye)
print("exactitud en prueba:", round(accuracy_score(yp, m.predict(Xp)), 3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# exactitud en prueba: 1.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide el recall?
# 2. ¿Qué función separa los datos?
# 3. ¿Qué es la matriz de confusión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Qué proporción de los positivos reales se detectó
# 2. train_test_split
# 3. Una tabla de aciertos y errores por clase
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el sobreajuste?
# - A) Un error de sintaxis
# - B) Un modelo muy simple
# - C) Memorizar los datos de entrenamiento y fallar con datos nuevos
# - D) Datos faltantes
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Alto en entrenamiento, bajo en prueba.
# 
# </details>

# ## CD3.3 · Ética, privacidad y sesgo en los datos
# 
# ### Explicado fácil
# Si enseñas a un modelo con decisiones injustas del pasado, aprenderá a ser injusto con eficiencia. Los datos reflejan a las personas… y sus prejuicios.
# 
# ### Desarrollo
# Riesgos: **sesgo en los datos** (muestras no representativas), **sesgo algorítmico** (peores resultados para ciertos grupos), cajas negras, privacidad y uso indebido. Buenas prácticas: minimizar datos personales, anonimizar, obtener **consentimiento**, documentar el origen y los límites de los datos, auditar el desempeño por grupos y cumplir la normativa (en Ecuador la LOPDP; en Europa el RGPD). Antes de construir un modelo pregunta: ¿a quién puede perjudicar si se equivoca?
# 
# ### Fórmulas y reglas
# 
# - sesgo
# - privacidad
# - consentimiento
# - anonimización
# - explicabilidad
# - auditoría
# - LOPDP / RGPD
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación ética:
# ☐ ¿Los datos representan a todos los grupos afectados?
# ☐ ¿Es necesario cada dato personal que recolectamos?
# ☐ ¿Medimos el error por grupo (género, edad, región)?
# ☐ ¿Podemos explicar la decisión a la persona afectada?
# ☐ ¿Hay una persona que revise las decisiones críticas?
# ```

# ### Ejercicios
# 1. ¿Qué es anonimizar?
# 2. ¿Por qué documentar los modelos?
# 3. ¿Qué ley protege los datos personales en Ecuador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Quitar o enmascarar la identidad de las personas
# 2. Para dar transparencia y trazabilidad
# 3. La Ley Orgánica de Protección de Datos Personales
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el sesgo algorítmico?
# - A) Lentitud
# - B) Resultados sistemáticamente peores o injustos para ciertos grupos
# - C) Falta de memoria
# - D) Errores de sintaxis
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Suele venir de datos sesgados.
# 
# </details>

# ## CD3.4 · Ruta profesional: de cero a científico de datos senior
# 
# ### Explicado fácil
# Aprender datos es como aprender a cocinar: primero técnicas básicas, luego recetas, luego crear tu propio menú.
# 
# ### Desarrollo
# Ruta sugerida: (1) matemáticas y estadística → (2) Python y SQL → (3) análisis y visualización → (4) aprendizaje automático → (5) ingeniería de datos y MLOps → (6) especialización (visión, texto, series de tiempo, IA generativa) → (7) comunicación y negocio.
# 
# Lo que distingue a un profesional senior no es conocer más algoritmos, sino **plantear bien el problema, validar con rigor y comunicar** de modo que otros actúen. Construye un portafolio con proyectos reales y documentados.
# 
# #### 💬 Conversación de estudio: «Aprender de los datos»
# 
# **Estudiante Gabriel:** ¿Qué diferencia hay entre aprendizaje supervisado y no supervisado?
# 
# **Profesora Irene:** En el supervisado hay respuestas conocidas, por ejemplo predecir si un cliente se va. En el no supervisado no hay etiqueta: agrupas clientes parecidos.
# 
# **Gabriel:** ¿Cómo sé si mi modelo es bueno?
# 
# **Irene:** Lo evalúas con datos que no vio al entrenar. Entrenar y probar con los mismos datos engaña.
# 
# **Gabriel:** ¿Y la ética?
# 
# **Irene:** Los datos pueden tener sesgos y datos personales: hay que pedir permiso, proteger la privacidad y revisar a quién perjudica el modelo.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{estadística } \to \frac{\text{Python}}{\mathrm{SQL}} \to \text{análisis } \to ML \to \text{MLOps } \to \text{especialización } \to \text{negocio}$$
# 

# ### Otro ejemplo
# 
# ```
# Plan de 12 meses (ejemplo):
# Meses 1-2: estadística, Python
# Meses 3-4: SQL, pandas, visualización
# Meses 5-7: aprendizaje automático
# Meses 8-9: proyecto de extremo a extremo con despliegue
# Meses 10-12: especialización y portafolio
# ```

# ### Ejercicios
# 1. ¿Qué herramienta de datos es base de casi todo?
# 2. ¿Qué debe tener un portafolio?
# 3. ¿Qué área viene tras dominar ML?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. SQL
# 2. Proyectos reales publicados con README
# 3. Ingeniería de datos y MLOps
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué habilidad distingue a un nivel senior?
# - A) Usar más librerías
# - B) Memorizar funciones
# - C) Definir problemas, guiar equipos y comunicar con negocio
# - D) Escribir más rápido
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Impacto y criterio, no solo técnica.
# 
# </details>
