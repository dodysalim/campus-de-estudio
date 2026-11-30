#!/usr/bin/env python
# coding: utf-8

# # Automatización e Ingeniería con IA
# 
# Qué automatizar, scripts y APIs, herramientas sin código, extracción y clasificación con IA, humano en el circuito, colas y arquitectura de aplicaciones con LLM.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **AU1**: 1. Qué conviene automatizar y cómo medir el ahorro; 2. Automatizar con Python: archivos, Excel y correos; 3. APIs, webhooks y formatos de datos; 4. Herramientas sin código: n8n, Zapier, Make y Power Automate
# - **AU2**: 1. Extracción de datos con reglas e IA; 2. Clasificación y enrutamiento inteligente; 3. Humano en el circuito y flujos de aprobación; 4. Procesos orientados a eventos y colas
# - **AU3**: 1. Arquitectura de una aplicación con LLM; 2. Costos, latencia y caché; 3. Pruebas, observabilidad y mejora continua; 4. Seguridad, privacidad y cumplimiento en aplicaciones de IA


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


# # Bloque AU1

# ## AU1.1 · Qué conviene automatizar y cómo medir el ahorro
# 
# ### Explicado fácil
# Si haces la misma tarea aburrida cada semana, esa es la primera candidata: una máquina nunca se cansa ni se equivoca por distracción.
# 
# ### Desarrollo
# Conviene automatizar tareas **repetitivas**, con **reglas claras**, datos digitales, **alto volumen** y bajo juicio humano. Prioriza con una matriz esfuerzo–impacto.
# 
# $$\text{Ahorro}=t_{\text{tarea}}\times\text{frecuencia}\times\text{costo/hora}-\text{costo de construir y mantener}$$
# 
# *Ejemplo:* una tarea de 10 min, 20 veces por semana, a \$12/h: $\frac{10}{60}\cdot20\cdot12=\$40$ por semana. Si construirla cuesta \$200, se recupera en 5 semanas. Considera también errores evitados y el mantenimiento: un proceso que cambia cada mes puede no valer la pena.
# 
# ### Sintaxis clave
# 
# ```
# repetitiva
# reglas claras
# alto volumen
# ahorro = tiempo × frecuencia × costo − costo de automatizar
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ejemplo: conciliar facturas
# • 30 min por día × 22 días = 11 h/mes
# • Costo de la hora: $12 → $132/mes
# • Automatizar: 16 h de desarrollo = $192 una vez + $20/mes mantenimiento
# • Recuperación: $192 / ($132 − $20) ≈ 1,7 meses
# ```

# ### Ejercicios
# 1. ¿Qué tarea es buena candidata?
# 2. ¿Qué incluye el cálculo del ahorro?
# 3. ¿Qué hacer con las excepciones?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Repetitiva, con reglas claras y alto volumen
# 2. Tiempo, frecuencia, costo y mantenimiento
# 3. Definirlas y escalar a una persona
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se hace antes de automatizar un proceso?
# - A) Nada
# - B) Comprar licencias
# - C) Simplificarlo y documentarlo
# - D) Contratar más personal
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Automatizar un mal proceso lo empeora.
# 
# </details>

# ## AU1.2 · Automatizar con Python: archivos, Excel y correos
# 
# ### Explicado fácil
# Con unas pocas líneas, Python renombra mil archivos, une hojas de Excel y envía un reporte cada lunes, sin que levantes un dedo.
# 
# ### Desarrollo
# Bibliotecas: `pathlib`/`shutil` (archivos), `pandas`/`openpyxl` (Excel/CSV), `requests` (APIs), `smtplib` (correo), `cron`/`schedule` (programación), `logging`.
# 
# ```python
# import argparse, logging, pandas as pd
# from pathlib import Path
# p = argparse.ArgumentParser(); p.add_argument("carpeta"); a = p.parse_args()
# logging.basicConfig(level=logging.INFO)
# for f in Path(a.carpeta).glob("*.csv"):
#     df = pd.read_csv(f)
#     logging.info("%s: %d filas", f.name, len(df))
# ```
# 
# Buenas prácticas: parámetros por línea de comandos, registros, manejo de errores, **secretos en variables de entorno** (nunca en el código) y programar con cron.
# 
# ### Sintaxis clave
# 
# ```
# pathlib
# pandas
# openpyxl
# requests
# argparse
# logging
# cron
# variables de entorno
# ```
# 


import pandas as pd, tempfile, pathlib
d = pathlib.Path(tempfile.mkdtemp())
for i,(c,m) in enumerate([("Quito",100),("Cuenca",50),("Quito",70)]):
    pd.DataFrame({"ciudad":[c],"monto":[m]}).to_csv(d/f"v{i}.csv", index=False)
todo = pd.concat(pd.read_csv(f) for f in sorted(d.glob("*.csv")))
print(todo.groupby("ciudad")["monto"].sum())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ciudad
# Cuenca     50
# Quito     170
# Name: monto, dtype: int64
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué librería llama APIs?
# 2. ¿Qué programa tareas en Linux?
# 3. ¿Qué se hace antes de modificar archivos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. requests
# 2. cron
# 3. Un respaldo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde se guardan las contraseñas en un script?
# - A) En el nombre del archivo
# - B) En variables de entorno o gestores de secretos
# - C) En un comentario
# - D) En el código
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Nunca en el código ni en el repositorio.
# 
# </details>

# ## AU1.3 · APIs, webhooks y formatos de datos
# 
# ### Explicado fácil
# Una API es como el mesero: tú pides con un formato acordado y la cocina (otro sistema) responde sin que veas lo que hay dentro. Un webhook es cuando la cocina te avisa sola.
# 
# ### Desarrollo
# **REST:** recursos con URL y métodos: `GET` leer, `POST` crear, `PUT/PATCH` actualizar, `DELETE` borrar. Códigos: 200 ok, 201 creado, 400 petición mala, 401/403 sin autorización, 404 no existe, **429 demasiadas peticiones**, 500 error del servidor.
# 
# ```python
# r = requests.get(url, headers={"Authorization": f"Bearer {token}"}, timeout=10)
# r.raise_for_status()
# datos = r.json()
# ```
# 
# Autenticación: claves de API u **OAuth2**. Un **webhook** invierte el sentido: el servicio te avisa cuando ocurre algo. Ante errores temporales, **reintento exponencial** (1 s, 2 s, 4 s…).
# 
# ### Sintaxis clave
# 
# ```
# GET / POST / PUT / DELETE
# 200 / 201 / 400 / 401 / 404 / 429 / 500
# OAuth2
# webhook
# reintento exponencial
# ```
# 


import json, time
def llamar(intento):
    return {"status":200,"datos":{"id":1}} if intento >= 3 else {"status":429}
for n in range(1,6):
    r = llamar(n)
    if r["status"] == 200:
        print("éxito en el intento", n, json.dumps(r["datos"])); break
    espera = 2 ** (n-1)
    print(f"429: reintento en {espera} s")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 429: reintento en 1 s
# 429: reintento en 2 s
# éxito en el intento 3 {"id": 1}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué método HTTP crea un recurso?
# 2. ¿Qué es un webhook?
# 3. ¿Qué es el retroceso exponencial?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. POST
# 2. Un aviso HTTP que envía un servicio cuando ocurre un evento
# 3. Esperar cada vez más entre reintentos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué código HTTP significa 'demasiadas peticiones'?
# - A) 500
# - B) 401
# - C) 429
# - D) 404
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Hay que esperar y reintentar.
# 
# </details>

# ## AU1.4 · Herramientas sin código: n8n, Zapier, Make y Power Automate
# 
# ### Explicado fácil
# Piezas de LEGO para conectar aplicaciones: 'cuando llegue un correo con factura, guarda el PDF en Drive y anótalo en la hoja'.
# 
# ### Desarrollo
# Un flujo tiene un **disparador** (correo, formulario, horario, webhook) y **acciones** encadenadas con condiciones y bucles. Herramientas: n8n, Zapier, Make, Power Automate. Ventajas: rapidez, bajo costo inicial, accesible para no programadores. Límites: costo por ejecución, depuración y versionado más difíciles, dependencia del proveedor. Incluye siempre **manejo de errores** (¿qué pasa si falla un paso?) y notificación al responsable.
# 
# #### 💬 Conversación de estudio: «¿Vale la pena automatizar?»
# 
# **Gerente Carolina:** Mi equipo pasa 10 horas semanales copiando datos de correos a Excel.
# 
# **Analista Julián:** Primero medimos: 10 h × 4 semanas × 12 USD/h son 480 USD al mes. Si la automatización cuesta 600 USD y ahorra el 80 %, se paga en pocos meses.
# 
# **Carolina:** ¿Con qué la hago?
# 
# **Julián:** Si el equipo programa, Python con pandas y correo; si no, n8n, Zapier o Power Automate. Para conectar sistemas usamos APIs o webhooks, con JSON como formato.
# 
# **Carolina:** ¿Y si falla?
# 
# **Julián:** Registramos errores y avisamos; ninguna automatización queda sin supervisión.
# 
# ### Fórmulas y reglas
# 
# ```
# disparador
# acciones
# condiciones
# n8n / Zapier / Make / Power Automate
# manejo de errores
# ```
# 

# ### Otro ejemplo
# 
# ```
# Flujo: facturas por correo
# Disparador: llega correo con adjunto PDF
# → extraer datos (IA / OCR)
# → validar total
# → si OK: guardar en Drive + registrar en Sheets
# → si falla: avisar por Slack a contabilidad
# ```

# ### Ejercicios
# 1. ¿Cuándo pasar de no-code a código?
# 2. ¿Qué debe tener todo flujo?
# 3. ¿Qué es n8n?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando el flujo se vuelve complejo o crítico
# 2. Manejo de errores con notificación
# 3. Una herramienta de automatización de flujos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué inicia un flujo automático?
# - A) Una contraseña
# - B) Un gráfico
# - C) Un modelo
# - D) Un disparador (trigger)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Un evento, un horario o un webhook.
# 
# </details>

# # Bloque AU2

# ## AU2.1 · Extracción de datos con reglas e IA
# 
# ### Explicado fácil
# Para leer una factura puedes usar reglas ('busca la palabra TOTAL') o un modelo que entiende el documento. Las reglas son baratas y predecibles; la IA es flexible.
# 
# ### Desarrollo
# Enfoque escalonado: **expresiones regulares** y plantillas cuando el formato es fijo → **OCR** (Tesseract o servicios en la nube) para imágenes → **modelo de lenguaje** para formatos variables, devolviendo JSON validado.
# 
# ```python
# import re
# m = re.search(r"Total:\s*\$?([\d.,]+)", texto)
# ```
# 
# **Siempre valida:** que las sumas cuadren, las fechas sean válidas y los formatos correctos. Guarda un nivel de **confianza** y manda a revisión humana lo dudoso.
# 
# ### Sintaxis clave
# 
# ```
# regex
# OCR
# extracción con LLM
# JSON validado
# confianza
# revisión humana
# ```
# 


import re
texto = "Factura No. 001-002-000123  Fecha: 2026-10-05  Subtotal 100.00  IVA 15.00  TOTAL 115.00"
num = re.search(r"No\.\s*([\d-]+)", texto).group(1)
fecha = re.search(r"Fecha:\s*(\d{4}-\d{2}-\d{2})", texto).group(1)
sub,iva,tot = (float(re.search(p+r"\s*([\d.]+)", texto).group(1)) for p in ("Subtotal","IVA","TOTAL"))
print(num, fecha, "validación:", round(sub+iva,2) == tot)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 001-002-000123 2026-10-05 validación: True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué enfoque se prueba primero?
# 2. ¿Qué se valida tras extraer?
# 3. ¿Por qué guardar la fuente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reglas simples cuando el formato es fijo
# 2. Sumas, fechas, formatos y rangos
# 3. Para auditoría y reproducción
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se hace con extracciones de baja confianza?
# - A) Se borran
# - B) Se envían a revisión humana
# - C) Se duplican
# - D) Se aceptan igual
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Humano en el circuito.
# 
# </details>

# ## AU2.2 · Clasificación y enrutamiento inteligente
# 
# ### Explicado fácil
# Como un recepcionista que lee cada mensaje y lo envía al área correcta: soporte, ventas o facturación.
# 
# ### Desarrollo
# Opciones: un clasificador clásico (TF-IDF + regresión logística: rápido y barato), embeddings + vecino más cercano, o un LLM con prompt y ejemplos (flexible, más costoso). Se mide con precisión/recall **por categoría** y matriz de confusión. Usa un **umbral de confianza** y una categoría «otro» que va a revisión humana; los casos corregidos alimentan el **ciclo de mejora**.
# 
# ### Sintaxis clave
# 
# ```
# TF-IDF + logística
# embeddings
# LLM con ejemplos
# umbral de confianza
# categoría 'otro'
# ciclo de mejora
# ```
# 


from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
X = ["no me llega la factura","cobro doble en mi tarjeta","la app se cierra sola","no puedo iniciar sesión","quiero comprar 50 unidades","precio por mayor"]
y = ["facturación","facturación","técnico","técnico","ventas","ventas"]
m = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000)).fit(X,y)
msg = "se cobró dos veces mi factura"
p = m.predict_proba([msg])[0]
print(m.classes_[p.argmax()], round(p.max(),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# facturación 0.4
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué clasificador es rápido y barato?
# 2. ¿Para qué sirve una categoría 'otro'?
# 3. ¿Cómo mejora el sistema con el tiempo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. TF-IDF con regresión logística
# 2. Para casos que no encajan
# 3. Reentrenando con las correcciones humanas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se hace si la confianza es baja?
# - A) Se aumenta la temperatura
# - B) Se responde igual
# - C) Se deriva a un humano
# - D) Se ignora el mensaje
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Para evitar errores costosos.
# 
# </details>

# ## AU2.3 · Humano en el circuito y flujos de aprobación
# 
# ### Explicado fácil
# Un copiloto no pilota solo: la IA propone, la persona decide en lo importante.
# 
# ### Desarrollo
# El nivel de autonomía depende del **riesgo y el costo del error**: automatizar totalmente lo de bajo riesgo, pedir aprobación en riesgo medio y dejar lo crítico a una decisión humana. Una buena interfaz muestra la propuesta, la **evidencia** y permite corregir con un clic. Despliegue gradual: **sombra → sugerencia → automático**, con **muestreo de auditoría** continuo.
# 
# ### Sintaxis clave
# 
# ```
# autonomía por riesgo
# aprobación
# evidencia visible
# sombra → sugerencia → automático
# muestreo de auditoría
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Matriz de autonomía:
# Riesgo bajo (clasificar un correo)   → automático + auditoría 5 %
# Riesgo medio (responder al cliente) → IA redacta, persona aprueba
# Riesgo alto (reembolso > $500)      → decisión humana con resumen de la IA
# ```

# ### Ejercicios
# 1. ¿Qué es operar en 'sombra'?
# 2. ¿Qué se mide en un copiloto?
# 3. ¿Qué debe mostrar la interfaz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La IA decide pero no actúa; se compara con el humano
# 2. Aceptación, tiempo ahorrado y errores atrapados
# 3. La propuesta y su evidencia
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se decide el nivel de autonomía?
# - A) Según el tamaño del modelo
# - B) Según el riesgo y el costo del error
# - C) Según el color de la interfaz
# - D) Al azar
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. A mayor riesgo, más control humano.
# 
# </details>

# ## AU2.4 · Procesos orientados a eventos y colas
# 
# ### Explicado fácil
# En vez de preguntar cada minuto '¿llegó algo?', los sistemas se avisan solos y las tareas esperan su turno en una fila.
# 
# ### Desarrollo
# Una **cola** (RabbitMQ, SQS, Redis, Kafka) desacopla productores y consumidores: absorbe picos, permite reintentos y escalar trabajadores. Conceptos: mensajes, acuses (*ack*), reintentos, **cola de mensajes fallidos** (*dead-letter*) e **idempotencia** (procesar dos veces el mismo mensaje no duplica el efecto, por ejemplo usando un identificador único). En Python se usa Celery; para flujos masivos, Kafka.
# 
# #### 💬 Conversación de estudio: «Que la IA ayude, no que decida sola»
# 
# **Líder Andrea:** Llegan mil facturas al mes. ¿Podemos leerlas con IA?
# 
# **Ingeniero Pablo:** Sí: extraemos campos con reglas si el formato es fijo y con un modelo de lenguaje si varía. Luego clasificamos y enrutamos cada una al área.
# 
# **Andrea:** ¿Y si se equivoca?
# 
# **Pablo:** Por eso hay un humano en el circuito: lo dudoso o de monto alto pasa a aprobación manual. Además usamos colas y eventos: cada factura es un mensaje que se procesa sin bloquear lo demás.
# 
# **Andrea:** Entonces la IA propone y la persona valida lo importante.
# 
# **Pablo:** Exacto.
# 
# ### Sintaxis clave
# 
# ```
# cola
# productor / consumidor
# ack
# dead-letter
# idempotencia
# Celery
# Kafka
# ```
# 


from collections import deque
cola = deque(["pedido-1","pedido-2","pedido-3"]); hechos = set(); fallidos = []
while cola:
    m = cola.popleft()
    if m in hechos: continue
    if m == "pedido-2": fallidos.append(m); continue
    hechos.add(m)
print("procesados:", sorted(hechos), "| cola de fallidos:", fallidos)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# procesados: ['pedido-1', 'pedido-3'] | cola de fallidos: ['pedido-2']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ventaja da una cola?
# 2. ¿Qué es idempotencia?
# 3. ¿Qué herramienta ejecuta tareas en segundo plano en Python?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Absorber picos y desacoplar sistemas
# 2. Procesar dos veces no duplica efectos
# 3. Celery
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es una cola de mensajes fallidos (dead-letter)?
# - A) Un tipo de base
# - B) Donde van los mensajes que no pudieron procesarse tras varios reintentos
# - C) Una API
# - D) Una cola vacía
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Permite revisarlos sin perderlos.
# 
# </details>

# # Bloque AU3

# ## AU3.1 · Arquitectura de una aplicación con LLM
# 
# ### Explicado fácil
# El modelo es solo el motor: alrededor necesitas chasis, frenos, tablero y mecánico.
# 
# ### Desarrollo
# Componentes de una aplicación con LLM: interfaz, **API** (backend), orquestación del prompt, **recuperación (RAG)**, herramientas, memoria, validación de salidas, caché, observabilidad, evaluaciones y control de costos. Decisiones: proveedor y modelo (calidad, latencia, costo), **enrutamiento de modelos** (el pequeño para tareas fáciles, el grande para difíciles) y *fallback* ante fallos del proveedor.
# 
# ### Fórmulas y reglas
# 
# ```
# API
# orquestación
# RAG
# herramientas
# caché
# validación
# enrutamiento de modelos
# fallback
# observabilidad
# ```
# 

# ### Otro ejemplo
# 
# ```
# Petición → autenticación y límites
# → clasificador barato decide: ¿simple o compleja?
# → (compleja) recuperar contexto + modelo potente
# → validar JSON y políticas
# → responder en streaming
# → guardar traza, costo y feedback
# ```

# ### Ejercicios
# 1. ¿Para qué sirve un fallback?
# 2. ¿Qué se versiona además del código?
# 3. ¿Por qué un modo degradado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Tener una alternativa si falla el proveedor
# 2. Prompts y modelos
# 3. Para seguir funcionando de forma limitada ante fallos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el enrutamiento de modelos?
# - A) Un lenguaje
# - B) Cambiar de red
# - C) Elegir el modelo según la complejidad de la tarea
# - D) Un tipo de base de datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ahorra costo y latencia.
# 
# </details>

# ## AU3.2 · Costos, latencia y caché
# 
# ### Explicado fácil
# Cada pregunta al modelo cuesta dinero y tiempo. Un senior reduce ambos sin sacrificar calidad.
# 
# ### Desarrollo
# $$\text{Costo}=t_{\text{in}}\,p_{\text{in}}+t_{\text{out}}\,p_{\text{out}}$$
# 
# Palancas: prompts concisos, límites de salida, modelos pequeños para lo fácil, **caché** (exacta, semántica o de prefijos), procesamiento por lotes y *streaming* para mejorar la latencia percibida. Mide **costo por tarea resuelta**, no solo por llamada: un modelo barato que falla y obliga a reintentar puede salir más caro.
# 
# ### Sintaxis clave
# 
# ```
# costo = tokens_in·p_in + tokens_out·p_out
# caché semántica
# lotes
# streaming
# costo por tarea resuelta
# ```
# 


p_in, p_out = 0.50/1e6, 1.50/1e6   # dólares por token (ejemplo)
tin, tout, llamadas = 1200, 300, 50000
costo = llamadas*(tin*p_in + tout*p_out)
print("costo mensual sin caché: $", round(costo,2))
print("con 40 % de aciertos de caché: $", round(costo*0.6,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# costo mensual sin caché: $ 52.5
# con 40 % de aciertos de caché: $ 31.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué se mide para decidir?
# 2. ¿Qué es caché semántica?
# 3. ¿Cómo bajar la latencia percibida?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Costo por tarea resuelta
# 2. Reutilizar respuestas de preguntas parecidas
# 3. Con streaming
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palanca reduce costo sin llamar al modelo?
# - A) La caché de respuestas
# - B) Subir la temperatura
# - C) Alargar el prompt
# - D) Quitar validaciones
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Evita repetir llamadas idénticas o similares.
# 
# </details>

# ## AU3.3 · Pruebas, observabilidad y mejora continua
# 
# ### Explicado fácil
# Cada respuesta de la IA es un experimento; necesitas registros y exámenes para mejorar sin romper lo que ya funciona.
# 
# ### Desarrollo
# Registra **trazas completas**: entrada, contexto recuperado, llamadas a herramientas, salida, costo, latencia, versión de prompt y de modelo, protegiendo los datos sensibles. Paneles con calidad, fallos de formato, tasa de rechazos y retroalimentación de usuarios; alertas de calidad. Los casos fallidos se convierten en **conjunto de evaluación** y las pruebas corren en CI antes de cada cambio.
# 
# ### Fórmulas y reglas
# 
# ```
# trazas
# paneles
# feedback
# casos fallidos → conjunto de evaluación
# CI
# alertas de calidad
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ciclo de mejora continua:
# 1. Usuario marca 👎 → se guarda la traza
# 2. Se etiqueta la causa (recuperación, prompt, herramienta)
# 3. Se añade a la batería de evaluación
# 4. Se corrige y se ejecuta toda la batería
# 5. Despliegue gradual con monitoreo
# ```

# ### Ejercicios
# 1. ¿Qué se registra en una traza?
# 2. ¿Qué se protege en los registros?
# 3. ¿Cómo se despliega un cambio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Entrada, contexto, herramientas, salida, costo y versiones
# 2. Los datos sensibles
# 3. Gradualmente y con monitoreo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿A dónde van los casos fallidos reales?
# - A) Al conjunto de evaluación
# - B) A la papelera
# - C) Al marketing
# - D) A ninguna parte
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Para no repetir el error.
# 
# </details>

# ## AU3.4 · Seguridad, privacidad y cumplimiento en aplicaciones de IA
# 
# ### Explicado fácil
# Si el asistente puede leer toda la base de datos, un mensaje mal intencionado también podría hacerlo hablar.
# 
# ### Desarrollo
# Controles: **autorización a nivel de datos** (el modelo solo ve lo que el usuario puede ver), **minimización** y filtrado de datos personales antes de enviarlos a proveedores, contratos y regiones de datos, cifrado, límites de tasa, defensa contra **inyección de prompts**, políticas de retención y evaluación de impacto. Revisa con el área legal las obligaciones de protección de datos que apliquen.
# 
# #### 💬 Conversación de estudio: «Una aplicación con LLM en producción»
# 
# **Arquitecta Daniela:** Nuestro asistente responde bien pero cuesta caro y tarda 8 segundos.
# 
# **Ingeniero Sergio:** Revisemos costos y latencia: usamos un modelo pequeño para lo simple, recortamos el contexto y guardamos en caché las preguntas repetidas.
# 
# **Daniela:** ¿Y cómo sabemos que mejora?
# 
# **Sergio:** Con un conjunto de pruebas fijo y observabilidad: registramos entradas, salidas, tiempos y costos. Cada cambio se compara antes de publicarlo.
# 
# **Daniela:** ¿Y la privacidad?
# 
# **Sergio:** No enviamos datos personales innecesarios, controlamos accesos y nos protegemos de inyección de instrucciones.
# 
# ### Fórmulas y reglas
# 
# ```
# autorización a nivel de datos
# minimización
# cifrado
# inyección de prompts
# retención
# evaluación de impacto
# ```
# 

# ### Otro ejemplo
# 
# ```
# Regla de oro: el modelo hereda los permisos del usuario, nunca más.
# • Consulta SQL generada → ejecutarla con un usuario de solo lectura
# • Sin acceso a tablas con datos personales innecesarios
# • Confirmación humana antes de enviar correos o pagos
# ```

# ### Ejercicios
# 1. ¿Qué es minimización de datos?
# 2. ¿Cómo se limita una consulta SQL generada?
# 3. ¿Qué se confirma con un humano?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Enviar y guardar solo lo necesario
# 2. Con un usuario de solo lectura
# 3. Acciones sensibles como pagos o correos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué permisos debe tener el modelo al consultar datos?
# - A) Ninguno nunca
# - B) Los mismos del usuario, no más
# - C) Los del administrador
# - D) Todos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Mínimo privilegio.
# 
# </details>
