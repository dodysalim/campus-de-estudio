#!/usr/bin/env python
# coding: utf-8

# # Machine Learning Engineering (MLOps)
# 
# Del cuaderno a producción: reproducibilidad, pruebas, seguimiento, orquestación, despliegue, monitoreo, costos y gobierno.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **ME1**: 1. De ML de laboratorio a ML en producción; 2. Estructura de proyecto, Git y entornos reproducibles; 3. Pruebas y calidad de código para ML
# - **ME2**: 1. Seguimiento de experimentos y registro de modelos; 2. Guardar y servir un modelo como API; 3. Orquestación de pipelines: Airflow, Prefect, Dagster; 4. CI/CD para modelos y despliegues seguros
# - **ME3**: 1. Monitoreo: deriva de datos y de concepto; 2. Almacén de características (feature store) y datos en tiempo real; 3. Costos, escalabilidad y rendimiento; 4. Gobierno, seguridad y arquitectura de una plataforma de ML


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


# # Bloque ME1

# ## ME1.1 · De ML de laboratorio a ML en producción
# 
# ### Explicado fácil
# Hacer un buen platillo en casa es una cosa; servir 1 000 comidas iguales cada noche en un restaurante es otra. Eso es la ingeniería de ML.
# 
# ### Desarrollo
# Un modelo es **una parte pequeña** de un sistema de ML: datos → características → entrenamiento → validación → despliegue → monitoreo → reentrenamiento. Problemas típicos de pasar del laboratorio a producción: cuadernos desordenados, resultados no reproducibles, **desajuste entre entrenamiento y servicio** (*training-serving skew*), datos que cambian (**deriva**) y falta de monitoreo. **MLOps** aplica prácticas de ingeniería (versionado, pruebas, automatización) para que el sistema sea confiable y repetible.
# 
# ### Fórmulas y reglas
# 
# ```
# datos → entrenamiento → validación → despliegue → monitoreo → reentrenamiento
# MLOps
# skew
# deriva
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ciclo de vida de un modelo en producción:
# 1. Recolectar y validar datos
# 2. Crear y almacenar características
# 3. Entrenar y registrar experimentos
# 4. Validar (métricas + pruebas)
# 5. Empaquetar y desplegar (API / lote / streaming)
# 6. Monitorear (calidad, deriva, latencia, costo)
# 7. Reentrenar cuando haga falta
# ```

# ### Ejercicios
# 1. ¿Qué es MLOps?
# 2. ¿Qué es la deriva de datos?
# 3. ¿Qué parte es el modelo dentro del sistema?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Aplicar prácticas de DevOps al ciclo de vida de ML
# 2. Cambio de las distribuciones con el tiempo
# 3. Una parte pequeña
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el training-serving skew?
# - A) Un error de GPU
# - B) Un tipo de modelo
# - C) Un gráfico
# - D) Diferencias entre cómo se preparan los datos al entrenar y al servir
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Produce predicciones distintas en producción.
# 
# </details>

# ## ME1.2 · Estructura de proyecto, Git y entornos reproducibles
# 
# ### Explicado fácil
# Una receta bien escrita que cualquiera puede repetir y obtener el mismo pastel: eso es reproducibilidad.
# 
# ### Desarrollo
# Estructura recomendada:
# 
# ```
# proyecto/
# ├── data/          # datos (no en Git: usar DVC)
# ├── notebooks/     # exploración
# ├── src/           # código importable
# ├── tests/
# ├── configs/
# ├── models/
# └── pyproject.toml
# ```
# 
# **Git** para código; **DVC** o lakeFS para datos y modelos grandes. Entornos con versiones fijas (`uv`, `conda`, `venv`), contenedores **Docker**, semillas aleatorias fijas y `pre-commit` (formato y análisis automático). Objetivo: que otra persona reproduzca tus resultados con un solo comando.
# 
# ### Fórmulas y reglas
# 
# ```
# src/
# tests/
# configs/
# Git + DVC
# uv/conda
# Docker
# semilla
# pre-commit
# ```
# 

# ### Otro ejemplo
# 
# ```
# proyecto/
# ├── data/ (versionado con DVC)
# ├── notebooks/ 01_eda.ipynb
# ├── src/
# │   ├── features.py
# │   ├── train.py
# │   └── predict.py
# ├── tests/ test_features.py
# ├── configs/ train.yaml
# ├── Dockerfile
# └── pyproject.toml
# ```

# ### Ejercicios
# 1. ¿Por qué fijar versiones de paquetes?
# 2. ¿Dónde va el código de producción?
# 3. ¿Para qué sirve la semilla aleatoria?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para reproducir resultados
# 2. En módulos (src/), no en cuadernos
# 3. Para obtener los mismos resultados
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve DVC?
# - A) Cifrar
# - B) Compilar código
# - C) Versionar datos y modelos grandes
# - D) Dibujar gráficos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Git no maneja bien archivos grandes.
# 
# </details>

# ## ME1.3 · Pruebas y calidad de código para ML
# 
# ### Explicado fácil
# No solo se prueba que el programa corra, sino que los datos y el modelo se comporten bien.
# 
# ### Desarrollo
# Tres capas de pruebas:
# 
# 1. **Código:** pruebas unitarias (`pytest`) de las funciones de características.
# 2. **Datos:** esquema, rangos, nulos, unicidad (Great Expectations, Pandera).
# 3. **Modelo:** rendimiento mínimo, **invariancia** ante cambios irrelevantes y pruebas **direccionales** (a más ingreso, el riesgo no debería subir).
# 
# ```python
# def test_ratio():
#     assert ratio(10, 0) == 0          # no debe romperse con cero
# ```
# 
# Todo corre automáticamente en CI en cada cambio.
# 
# #### 💬 Conversación de estudio: «Del cuaderno al código»
# 
# **Líder Marta:** Tu cuaderno de Jupyter funciona, pero nadie más puede reproducirlo.
# 
# **Ingeniero Luis:** Entonces lo organizo en módulos, con Git y un entorno que fije las versiones de las librerías.
# 
# **Marta:** ¿Y cómo sabes que no se rompe?
# 
# **Luis:** Con pruebas automáticas para las funciones de datos y de entrenamiento, y con revisión de código antes de integrar.
# 
# **Marta:** Así otra persona puede repetir tu resultado y, si algo cambia, sabemos por qué.
# 
# ### Sintaxis clave
# 
# ```
# pytest
# pruebas de datos
# Great Expectations / Pandera
# pruebas de comportamiento
# CI
# ```
# 


import pandas as pd
def validar(df):
    errores = []
    if df["edad"].lt(0).any(): errores.append("edad negativa")
    if df["id"].duplicated().any(): errores.append("id duplicado")
    if df["monto"].isna().mean() > 0.2: errores.append("demasiados faltantes")
    return errores
d = pd.DataFrame({"id":[1,2,2],"edad":[30,-1,40],"monto":[10,None,None]})
print(validar(d))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['edad negativa', 'id duplicado', 'demasiados faltantes']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una prueba direccional?
# 2. ¿Qué herramienta valida DataFrames?
# 3. ¿Cuándo corren las pruebas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Comprobar que un cambio en una variable mueve la predicción en el sentido esperado
# 2. Pandera o Great Expectations
# 3. En cada cambio, vía CI
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué verifica una prueba de datos?
# - A) Velocidad de red
# - B) Colores
# - C) Versión de Python
# - D) Que los datos cumplan reglas de esquema y calidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Previene fallos por datos corruptos.
# 
# </details>

# # Bloque ME2

# ## ME2.1 · Seguimiento de experimentos y registro de modelos
# 
# ### Explicado fácil
# Si no anotas qué ingredientes y tiempos usaste, nunca repetirás el mejor pastel. MLflow es tu libreta de cocina.
# 
# ### Desarrollo
# Por cada experimento se registra: **parámetros, métricas, versión de datos y de código, y artefactos** (modelo, gráficos). Herramientas: MLflow, Weights & Biases, Neptune.
# 
# ```python
# import mlflow
# with mlflow.start_run():
#     mlflow.log_param("max_depth", 6)
#     mlflow.log_metric("f1", 0.81)
#     mlflow.sklearn.log_model(modelo, "modelo")
# ```
# 
# El **registro de modelos** guarda versiones con etapas (*staging*, producción, archivado) y permite revertir. Sin registro, nadie sabe qué modelo está en producción.
# 
# ### Sintaxis clave
# 
# ```
# MLflow
# parámetros
# métricas
# artefactos
# model registry
# staging / producción
# ```
# 


import json, time
registro = []
for lr in (0.01, 0.1):
    registro.append({"run": len(registro)+1, "params": {"lr": lr}, "metricas": {"auc": round(0.80 + lr, 3)}})
mejor = max(registro, key=lambda r: r["metricas"]["auc"])
print(json.dumps(mejor))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {"run": 2, "params": {"lr": 0.1}, "metricas": {"auc": 0.9}}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el model registry?
# 2. ¿Qué herramienta es popular para seguimiento?
# 3. ¿Qué es un artefacto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un catálogo versionado de modelos con etapas
# 2. MLflow
# 3. Un archivo producido, como el modelo o un gráfico
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué guarda un registro de experimentos?
# - A) Nada
# - B) Solo el código
# - C) Parámetros, métricas y artefactos
# - D) Solo los datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Para reproducir y comparar.
# 
# </details>

# ## ME2.2 · Guardar y servir un modelo como API
# 
# ### Explicado fácil
# Entrenar es cocinar; servir es abrir la ventanilla para que los clientes pidan. Una API recibe datos y devuelve la predicción.
# 
# ### Desarrollo
# Se serializa el **pipeline completo** (preprocesamiento + modelo) con `joblib` u ONNX. **Nunca cargues pickles de fuentes no confiables**: pueden ejecutar código.
# 
# ```python
# from fastapi import FastAPI
# from pydantic import BaseModel
# app = FastAPI()
# class Entrada(BaseModel): edad: int; ingreso: float
# @app.post("/v1/predecir")
# def predecir(x: Entrada):
#     return {"prob": float(pipe.predict_proba([[x.edad, x.ingreso]])[0, 1])}
# @app.get("/health")
# def health(): return {"ok": True}
# ```
# 
# Modos de servicio: *online* (por petición), *batch* (por lotes) y *streaming*. Contenedores, tiempos de espera y registros son parte de la API.
# 
# ### Sintaxis clave
# 
# ```
# joblib
# ONNX
# FastAPI
# Pydantic
# Docker
# /health
# online / batch / streaming
# ```
# 


import joblib, tempfile, os
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import numpy as np
X = np.array([[1],[2],[3],[4],[5],[6]]); y = np.array([0,0,0,1,1,1])
m = make_pipeline(StandardScaler(), LogisticRegression()).fit(X,y)
ruta = os.path.join(tempfile.mkdtemp(),"modelo.joblib"); joblib.dump(m, ruta)
cargado = joblib.load(ruta)
print(cargado.predict([[2.5],[5.5]]))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [0 1]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué framework sirve APIs en Python?
# 2. ¿Cuál es un riesgo de pickle?
# 3. ¿Qué es servicio por lotes?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. FastAPI
# 2. Ejecutar código malicioso al cargar archivos no confiables
# 3. Predecir muchos registros de forma programada
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se guarda para servir un modelo?
# - A) Solo el algoritmo
# - B) Solo los pesos sin escalador
# - C) El cuaderno
# - D) El pipeline completo con el preprocesamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Evita el training-serving skew.
# 
# </details>

# ## ME2.3 · Orquestación de pipelines: Airflow, Prefect, Dagster
# 
# ### Explicado fácil
# Como el director de una orquesta: indica quién toca, cuándo y en qué orden, y qué hacer si alguien falla.
# 
# ### Desarrollo
# Un pipeline es un **grafo acíclico dirigido (DAG)** de tareas: extraer → validar → transformar → entrenar → evaluar → registrar. Orquestadores: **Airflow**, Prefect, Dagster, Kubeflow. Aportan programación, reintentos, dependencias, *backfill* (reprocesar fechas pasadas), alertas y trazabilidad. Cada tarea debe ser **idempotente**: ejecutarla dos veces da el mismo resultado sin duplicar datos.
# 
# ### Sintaxis clave
# 
# ```
# DAG
# tareas
# dependencias
# reintentos
# backfill
# idempotencia
# Airflow / Prefect / Dagster
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# # Esquema de un DAG (Airflow)
# extraer >> validar >> transformar >> entrenar >> evaluar
# evaluar >> [registrar_modelo, notificar]
# # programación: @daily · reintentos: 3 · alerta si falla
# ```

# ### Ejercicios
# 1. ¿Qué significa idempotente?
# 2. ¿Qué es backfill?
# 3. ¿Qué orquestador es muy usado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que ejecutarlo varias veces da el mismo resultado
# 2. Ejecutar el pipeline para fechas pasadas
# 3. Airflow
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un DAG?
# - A) Un grafo de tareas con dependencias sin ciclos
# - B) Un tipo de modelo
# - C) Un archivo
# - D) Un gráfico de barras
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Directed Acyclic Graph.
# 
# </details>

# ## ME2.4 · CI/CD para modelos y despliegues seguros
# 
# ### Explicado fácil
# Antes de poner un modelo nuevo al público, lo pruebas con unos pocos clientes y, si algo sale mal, vuelves rápido al anterior.
# 
# ### Desarrollo
# **CI:** pruebas, linters y validaciones en cada cambio. **CD:** construir imagen, registrar modelo, desplegar y verificar. Estrategias seguras:
# 
# | Estrategia | Idea |
# |---|---|
# | **Sombra** (*shadow*) | El modelo nuevo predice pero no decide |
# | **Canary** | Un pequeño % del tráfico |
# | **A/B** | Comparar con métricas de negocio |
# | **Azul/verde** | Dos entornos y cambio instantáneo |
# 
# Define **criterios de promoción** antes (por ejemplo, F1 ≥ el modelo actual y latencia p95 < 200 ms) y ten siempre un *rollback* rápido.
# 
# #### 💬 Conversación de estudio: «Seguir y desplegar»
# 
# **Ingeniera Rosa:** Cada experimento se registra con sus parámetros, métricas y versión de datos.
# 
# **Dev Esteban:** ¿Y cuando el modelo está listo?
# 
# **Rosa:** Se guarda en un registro de modelos y se sirve como API. El entrenamiento se orquesta con Airflow, Prefect o Dagster, y se despliega con CI/CD y un despliegue gradual con vuelta atrás.
# 
# ### Fórmulas y reglas
# 
# ```
# CI / CD
# shadow
# canary
# A/B
# azul/verde
# rollback
# criterios de promoción
# ```
# 

# ### Otro ejemplo
# 
# ```
# Pipeline CI/CD de un modelo:
# 1. Commit → pruebas + lint
# 2. Entrenar con datos recientes
# 3. Comparar con el modelo en producción
# 4. Si mejora: registrar y desplegar en modo sombra
# 5. Canary 5 % → 25 % → 100 %
# 6. Monitoreo y rollback automático
# ```

# ### Ejercicios
# 1. ¿Qué es canary?
# 2. ¿Qué es rollback?
# 3. ¿Qué se verifica antes de promover?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Enviar un pequeño porcentaje de tráfico al modelo nuevo
# 2. Volver a la versión anterior
# 3. Rendimiento, sesgo, latencia y costo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un despliegue en sombra?
# - A) Una prueba unitaria
# - B) Un despliegue nocturno
# - C) El modelo nuevo predice sin influir en las decisiones
# - D) Un respaldo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Permite comparar sin riesgo.
# 
# </details>

# # Bloque ME3

# ## ME3.1 · Monitoreo: deriva de datos y de concepto
# 
# ### Explicado fácil
# El mundo cambia: un modelo entrenado antes de una pandemia no entiende los hábitos de compra de después. Hay que vigilar y reentrenar.
# 
# ### Desarrollo
# Tipos de cambio: **deriva de datos** (cambia la distribución de las entradas), **deriva de concepto** (cambia la relación entrada–objetivo) y de etiquetas. Detección: el **PSI**
# 
# $$\text{PSI}=\sum_i (a_i-e_i)\ln\frac{a_i}{e_i}$$
# 
# donde $a_i$ y $e_i$ son las proporciones actual y esperada en cada intervalo (regla práctica: $<0{,}1$ estable, $0{,}1$–$0{,}25$ vigilar, $>0{,}25$ cambio fuerte), y la prueba de Kolmogorov–Smirnov. Define alertas y una política de reentrenamiento (por horario o por disparador).
# 
# ### Sintaxis clave
# 
# ```
# PSI = Σ (a−e)·ln(a/e)
# KS
# deriva de datos / concepto
# alertas
# reentrenar
# ```
# 


import numpy as np
def psi(esp, act, bins=5):
    cortes = np.quantile(esp, np.linspace(0,1,bins+1)); cortes[0],cortes[-1] = -np.inf, np.inf
    e = np.histogram(esp, cortes)[0]/len(esp); a = np.histogram(act, cortes)[0]/len(act)
    e,a = np.clip(e,1e-4,None), np.clip(a,1e-4,None)
    return float(((a-e)*np.log(a/e)).sum())
rng = np.random.default_rng(0)
base = rng.normal(50,10,5000)
print("sin cambio:", round(psi(base, rng.normal(50,10,5000)),3))
print("con cambio :", round(psi(base, rng.normal(60,12,5000)),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# sin cambio: 0.003
# con cambio : 0.669
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es la deriva de concepto?
# 2. ¿Qué prueba compara dos distribuciones?
# 3. ¿Qué más se monitorea además de la deriva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cambia la relación entre entradas y salida
# 2. Kolmogorov–Smirnov
# 3. Calidad, latencia, errores y equidad
# 
# </details>
# 
# ### Pregunta de práctica
# Un PSI mayor a 0,25 indica…
# - A) Más datos
# - B) Estabilidad
# - C) Un cambio importante en la distribución
# - D) Un error de código
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Sobre 0,25 se considera cambio significativo.
# 
# </details>

# ## ME3.2 · Almacén de características (feature store) y datos en tiempo real
# 
# ### Explicado fácil
# Una despensa compartida: todos los equipos usan los mismos ingredientes ya preparados, y la cocina de pruebas y la de producción usan exactamente los mismos.
# 
# ### Desarrollo
# Un **feature store** centraliza la definición, el cálculo y el servicio de características, con una tienda *offline* (historial para entrenar) y una *online* (baja latencia). Evita duplicar lógica y el *skew* entre entrenamiento y servicio, y garantiza consultas **point-in-time** (usar solo lo que se sabía en esa fecha, evitando fuga). Herramienta común: Feast. Para datos en tiempo real se usan colas como Kafka.
# 
# ### Fórmulas y reglas
# 
# ```
# offline / online store
# point-in-time
# Feast
# Kafka
# reutilización
# ```
# 

# ### Otro ejemplo
# 
# ```
# Consulta punto-en-el-tiempo (idea):
# Para cada evento con fecha t, unir solo las características calculadas con datos ≤ t.
# Si se usa información posterior a t → fuga del futuro.
# 
# Offline: millones de filas para entrenar
# Online: lectura en < 10 ms para servir
# ```

# ### Ejercicios
# 1. ¿Qué es el almacén online?
# 2. ¿Qué herramienta de código abierto es popular?
# 3. ¿Qué ventaja da centralizar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El que sirve características con baja latencia
# 2. Feast
# 3. Reutilización y consistencia
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué problema evita una consulta point-in-time?
# - A) Fuga de información del futuro
# - B) Falta de memoria
# - C) Lentitud de red
# - D) Errores de sintaxis
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Solo usa datos disponibles en ese momento.
# 
# </details>

# ## ME3.3 · Costos, escalabilidad y rendimiento
# 
# ### Explicado fácil
# Un modelo perfecto que cuesta más de lo que gana no sirve. Un senior piensa en dólares y milisegundos.
# 
# ### Desarrollo
# Optimización: **cuantización** y poda, **destilación** de conocimiento, ONNX/TensorRT, caché de predicciones, procesamiento por lotes, autoescalado, instancias *spot* y apagado de recursos inactivos. Mide **latencia** (p50/p95/p99), **rendimiento** (peticiones por segundo) y **costo por 1000 predicciones**. Define SLOs (por ejemplo, p95 < 200 ms) y optimiza solo lo que los incumple.
# 
# ### Sintaxis clave
# 
# ```
# latencia p95
# throughput
# cuantización
# destilación
# autoescalado
# SLO
# costo / 1000 predicciones
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Decisión de ingeniería (ejemplo):
# Modelo A: AUC 0,91 · 220 ms · $4,0 / 1000 predicciones
# Modelo B: AUC 0,90 · 25 ms · $0,3 / 1000 predicciones
# → Elegir B si el SLO es 100 ms; la diferencia de 0,01 AUC no justifica 13× el costo.
# ```

# ### Ejercicios
# 1. ¿Qué mide p95?
# 2. ¿Qué hace la cuantización?
# 3. ¿Cómo se decide entre modelos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El tiempo bajo el cual responde el 95 % de las peticiones
# 2. Usar números de menor precisión para acelerar
# 3. Equilibrando rendimiento, latencia y costo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es la destilación de modelos?
# - A) Borrar datos
# - B) Comprimir archivos
# - C) Un tipo de gráfico
# - D) Entrenar un modelo pequeño para imitar a uno grande
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Reduce costo y latencia.
# 
# </details>

# ## ME3.4 · Gobierno, seguridad y arquitectura de una plataforma de ML
# 
# ### Explicado fácil
# Cuando hay decenas de modelos, hace falta un reglamento: quién los crea, quién los aprueba y cómo se auditan.
# 
# ### Desarrollo
# **Gobierno:** inventario de modelos, fichas de modelo (*model cards*) y de datos, linaje, aprobaciones según el riesgo, auditoría y cumplimiento (protección de datos, regulación de IA). **Seguridad:** control de acceso por roles (RBAC), secretos en bóvedas, protección contra **envenenamiento de datos** y robo de modelos. **Arquitectura de plataforma:** datos → características → entrenamiento → registro → servicio → monitoreo. Operación: *runbooks* y *postmortems* sin culpables.
# 
# #### 💬 Conversación de estudio: «Cuando el mundo cambia»
# 
# **Arquitecta Paola:** Un modelo que hoy acierta puede fallar en seis meses. ¿Por qué?
# 
# **Ingeniero Camilo:** Por deriva de datos, si cambia la distribución de las entradas, o de concepto, si cambia la relación con el objetivo.
# 
# **Paola:** ¿Cómo lo detectamos?
# 
# **Camilo:** Monitoreando entradas y métricas. Un feature store comparte las mismas variables en entrenamiento y producción, y cuidamos costos, seguridad y gobierno.
# 
# ### Fórmulas y reglas
# 
# ```
# model card
# linaje
# RBAC
# secretos
# envenenamiento de datos
# plataforma
# runbook
# postmortem
# ```
# 

# ### Otro ejemplo
# 
# ```
# Ficha de modelo (resumen):
# • Propósito y usuarios · • Datos de entrenamiento y límites
# • Métricas por grupo · • Riesgos y mitigaciones
# • Dueño y contacto · • Fecha de reentrenamiento
# • Plan de retiro
# ```

# ### Ejercicios
# 1. ¿Qué es el linaje de datos?
# 2. ¿Qué es el envenenamiento de datos?
# 3. ¿Qué ayuda a que los equipos no reinventen?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El rastro de dónde vienen y cómo se transforman los datos
# 2. Manipular datos de entrenamiento para dañar el modelo
# 3. Una plataforma con plantillas compartidas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es una ficha de modelo?
# - A) Un documento que describe propósito, datos, métricas y límites
# - B) Un tipo de gráfico
# - C) Un archivo binario
# - D) Una tabla SQL
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Da transparencia y trazabilidad.
# 
# </details>
