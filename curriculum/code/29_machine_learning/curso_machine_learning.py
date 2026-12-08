#!/usr/bin/env python
# coding: utf-8

# # Machine Learning
# 
# Regresión, clasificación, métricas, validación, ensambles, boosting, clustering, PCA, desbalance, explicabilidad y redes neuronales.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **ML1**: 1. Regresión lineal; 2. Regresión logística y clasificación; 3. Métricas de clasificación; 4. Validación cruzada y sobreajuste
# - **ML2**: 1. Árboles de decisión y bosques aleatorios; 2. Gradient boosting (XGBoost, LightGBM); 3. KNN, SVM y Naive Bayes; 4. Ingeniería de variables y pipelines
# - **ML3**: 1. Clustering: k-means, jerárquico y DBSCAN; 2. Reducción de dimensiones: PCA; 3. Desbalance de clases y umbral de decisión; 4. Explicabilidad: importancia, SHAP y modelos interpretables; 5. Redes neuronales: de la neurona al aprendizaje profundo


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


# # Bloque ML1

# ## ML1.1 · Regresión lineal
# 
# ### Explicado fácil
# Es trazar la mejor línea recta entre los puntos para predecir: a más metros de construcción, más precio.
# 
# ### Desarrollo
# Modelo: $\hat{y}=\beta_0+\beta_1x_1+\dots+\beta_px_p$. Los coeficientes se ajustan minimizando el error cuadrático medio (mínimos cuadrados):
# 
# $$\text{MSE}=\frac1n\sum_{i=1}^{n}(y_i-\hat y_i)^2,\qquad R^2=1-\frac{SS_{res}}{SS_{tot}}$$
# 
# Supuestos: linealidad, independencia, varianza constante y errores aproximadamente normales. $\beta_1$ es el cambio esperado en $y$ por cada unidad de $x_1$ **manteniendo las demás fijas**.
# 
# ```python
# from sklearn.linear_model import LinearRegression, Ridge
# m = LinearRegression().fit(X_tr, y_tr)
# print(m.coef_, m.intercept_)
# ```
# 
# **Ridge** y **Lasso** penalizan coeficientes grandes para reducir el sobreajuste.
# 
# ### Sintaxis clave
# 
# ```
# ŷ = β₀ + β₁x
# MSE = (1/n)Σ(y−ŷ)²
# R² = 1 − SSres/SStot
# Ridge / Lasso
# ```
# 


import numpy as np
from sklearn.linear_model import LinearRegression
m2 = np.array([[50],[70],[90],[110],[130]])
precio = np.array([60,80,105,120,148])
r = LinearRegression().fit(m2, precio)
print("pendiente:", round(r.coef_[0],3), "intercepto:", round(r.intercept_,2))
print("predicción 100 m²:", round(r.predict([[100]])[0],1), " R²:", round(r.score(m2, precio),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# pendiente: 1.08 intercepto: 5.4
# predicción 100 m²: 113.4  R²: 0.994
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué indica R²?
# 2. ¿Qué hace Lasso?
# 3. ¿Cómo se interpreta β₁?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La proporción de variación explicada
# 2. Penaliza coeficientes y puede llevarlos a cero
# 3. Cambio en y por unidad de x
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué minimiza la regresión lineal por mínimos cuadrados?
# - A) La suma de errores al cuadrado
# - B) La suma de errores absolutos
# - C) El número de variables
# - D) La varianza de X
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Errores al cuadrado.
# 
# </details>

# ## ML1.2 · Regresión logística y clasificación
# 
# ### Explicado fácil
# Para decir si un correo es spam, el modelo no da un número cualquiera: da una probabilidad entre 0 y 1 y la compara con un umbral.
# 
# ### Desarrollo
# La regresión logística modela una probabilidad con la sigmoide:
# 
# $$p=\frac{1}{1+e^{-z}},\qquad z=\beta_0+\beta_1x_1+\cdots$$
# 
# Se decide la clase con un umbral (0,5 por defecto, ajustable según costos). Los coeficientes cambian el **log-odds**, donde $\text{odds}=\dfrac{p}{1-p}$; $e^{\beta}$ es el cociente de odds. Si $z=0$, $p=0{,}5$; si $z=2$, $p\approx0{,}88$. Se entrena minimizando la *log-loss*; para varias clases se usa *softmax*.
# 
# ### Sintaxis clave
# 
# ```
# p = 1/(1+e^−z)
# odds = p/(1−p)
# log-loss
# umbral
# softmax
# ```
# 


import numpy as np
from sklearn.linear_model import LogisticRegression
horas = np.array([[1],[2],[3],[4],[5],[6],[7],[8]])
pasa = np.array([0,0,0,0,1,1,1,1])
m = LogisticRegression().fit(horas, pasa)
print("P(pasa | 4 h) =", round(m.predict_proba([[4]])[0,1],3))
print("P(pasa | 6 h) =", round(m.predict_proba([[6]])[0,1],3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(pasa | 4 h) = 0.358
# P(pasa | 6 h) = 0.853
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el umbral?
# 2. ¿Qué es un odds ratio?
# 3. ¿Qué función de pérdida usa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El valor de probabilidad que separa las clases
# 2. e elevado al coeficiente
# 3. Entropía cruzada (log-loss)
# 
# </details>
# 
# ### Pregunta de práctica
# La función sigmoide convierte un valor en…
# - A) Una distancia
# - B) Una probabilidad entre 0 y 1
# - C) Un error
# - D) Un entero
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Salida acotada en (0,1).
# 
# </details>

# ## ML1.3 · Métricas de clasificación
# 
# ### Explicado fácil
# Un detector de fraude que dice 'no hay fraude' siempre acierta el 99,9 % si solo el 0,1 % es fraude… y no sirve de nada. La exactitud engaña con clases desbalanceadas.
# 
# ### Desarrollo
# Matriz de confusión: VP, FP, VN, FN.
# 
# $$\begin{gathered}\text{Exactitud}=\frac{VP+VN}{total},\qquad \text{Precisión}=\frac{VP}{VP+FP} \\ \text{Recall}=\frac{VP}{VP+FN},\qquad F_1=\frac{2PR}{P+R}\end{gathered}$$
# 
# *Ejemplo:* VP $=40$, FP $=10$, FN $=20$: precisión $=0{,}80$, recall $=0{,}67$, $F_1\approx0{,}73$. ROC-AUC mide la separación entre clases; con clases muy desbalanceadas es más informativa la **PR-AUC**. La exactitud engaña: un modelo que dice «no hay fraude» siempre acierta 99 % si el fraude es 1 %.
# 
# ### Sintaxis clave
# 
# ```
# Precisión = VP/(VP+FP)
# Recall = VP/(VP+FN)
# F1 = 2PR/(P+R)
# ROC-AUC
# PR-AUC
# ```
# 


from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score
y = [1,0,0,1,1,0,0,0,1,0]
p = [1,0,1,1,0,0,0,0,1,0]
print(confusion_matrix(y,p))
print("precisión", precision_score(y,p), "recall", recall_score(y,p), "F1", round(f1_score(y,p),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [[5 1]
#  [1 3]]
# precisión 0.75 recall 0.75 F1 0.75
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Por qué la exactitud engaña con clases desbalanceadas?
# 2. ¿Qué es F1?
# 3. ¿Qué mide AUC?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Porque predecir siempre la clase mayoritaria da una exactitud alta
# 2. La media armónica de precisión y recall
# 3. La capacidad de separar clases en todos los umbrales
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué métrica prioriza detectar todos los positivos reales?
# - A) Especificidad
# - B) Precisión
# - C) Recall
# - D) Exactitud
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Recall = VP/(VP+FN).
# 
# </details>

# ## ML1.4 · Validación cruzada y sobreajuste
# 
# ### Explicado fácil
# Un solo examen puede salir bien por suerte. Varios exámenes con distintas preguntas dan una idea más fiable de cuánto sabes.
# 
# ### Desarrollo
# **Validación cruzada k-fold:** se divide en $k$ partes, se entrena con $k-1$ y se prueba con la restante, rotando; se promedia. Variantes: **estratificada** (clases desbalanceadas), **por grupos** (entidades repetidas, como el mismo cliente) y **temporal** (series).
# 
# ```python
# from sklearn.model_selection import cross_val_score, GridSearchCV
# cross_val_score(modelo, X, y, cv=5, scoring="f1").mean()
# ```
# 
# Compromiso **sesgo–varianza**: un modelo simple subajusta, uno complejo sobreajusta. Reserva un **conjunto de prueba final** que no se toque durante el ajuste de hiperparámetros.
# 
# #### 💬 Conversación de estudio: «Predecir un número y una clase»
# 
# **Científica Natalia:** Quieres predecir el precio de una casa según su área. ¿Qué modelo usas?
# 
# **Practicante Esteban:** Regresión lineal. Y si quiero saber si un cliente se irá o no, regresión logística, que da una probabilidad.
# 
# **Natalia:** ¿Basta con la exactitud?
# 
# **Esteban:** No: con clases desbalanceadas miro precisión, exhaustividad y F1.
# 
# **Natalia:** ¿Y cómo sabes que no se sobreajustó?
# 
# **Esteban:** Valido con datos que no vio, por ejemplo con validación cruzada.
# 
# ### Sintaxis clave
# 
# ```
# k-fold
# estratificada
# por grupos
# sesgo–varianza
# GridSearchCV
# conjunto de prueba final
# ```
# 


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
X,y = load_breast_cancer(return_X_y=True)
m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
s = cross_val_score(m, X, y, cv=5)
print(s.round(3), "media:", round(s.mean(),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [0.982 0.982 0.974 0.974 0.991] media: 0.981
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace k-fold?
# 2. ¿Cuándo usar validación temporal?
# 3. ¿Cuándo se usa el conjunto de prueba?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Rota qué parte se usa para validar
# 2. En series de tiempo
# 3. Una sola vez, al final
# 
# </details>
# 
# ### Pregunta de práctica
# El sobreajuste se ve cuando…
# - A) Entrenamiento alto y validación bajo
# - B) Entrenamiento bajo y validación bajo
# - C) Ambos son altos
# - D) Faltan datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Memoriza el entrenamiento y generaliza mal.
# 
# </details>

# # Bloque ML2

# ## ML2.1 · Árboles de decisión y bosques aleatorios
# 
# ### Explicado fácil
# Un árbol es un juego de 20 preguntas: '¿ingreso mayor de 800? ¿edad menor de 30?' hasta llegar a una decisión. Un bosque es votar entre muchos árboles distintos.
# 
# ### Desarrollo
# Un **árbol de decisión** divide los datos con reglas que reducen la impureza, por ejemplo Gini:
# 
# $$G=1-\sum_i p_i^2$$
# 
# Con dos clases 50/50, $G=0{,}5$; con un nodo puro, $G=0$. Es interpretable pero sobreajusta; se controla con `max_depth` y `min_samples_leaf`. El **bosque aleatorio** promedia muchos árboles entrenados con muestras *bootstrap* y subconjuntos de variables (*bagging*), lo que reduce la varianza. Ofrece importancia de variables.
# 
# ### Sintaxis clave
# 
# ```
# Gini = 1 − Σpᵢ²
# max_depth
# bagging
# bootstrap
# importancia de variables
# ```
# 


from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
X,y = load_wine(return_X_y=True)
rf = RandomForestClassifier(n_estimators=100, random_state=0)
print("exactitud CV:", round(cross_val_score(rf, X, y, cv=5).mean(),3))
rf.fit(X,y); print("variable más importante:", rf.feature_importances_.argmax())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# exactitud CV: 0.983
# variable más importante: 12
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide Gini?
# 2. ¿Cómo se limita el sobreajuste de un árbol?
# 3. ¿Qué es bootstrap?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La impureza de un nodo
# 2. Con max_depth y min_samples_leaf
# 3. Muestreo con reemplazo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué reduce un bosque aleatorio respecto a un solo árbol?
# - A) La cantidad de variables
# - B) El sesgo
# - C) La varianza
# - D) El tamaño de datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Promediar árboles estabiliza.
# 
# </details>

# ## ML2.2 · Gradient boosting (XGBoost, LightGBM)
# 
# ### Explicado fácil
# Un equipo donde cada nuevo miembro se concentra en corregir los errores del anterior: así van mejorando paso a paso.
# 
# ### Desarrollo
# **Boosting** entrena árboles pequeños en secuencia; cada uno corrige el error residual del conjunto:
# 
# $$F_m(x)=F_{m-1}(x)+\eta\,h_m(x)$$
# 
# con $\eta$ la tasa de aprendizaje. Hiperparámetros clave: `n_estimators`, `learning_rate`, `max_depth`, `subsample`, regularización. Usa **early stopping** con un conjunto de validación. XGBoost, LightGBM y CatBoost suelen ser los mejores modelos para datos **tabulares**. Una tasa pequeña con más árboles generaliza mejor que una grande.
# 
# ### Sintaxis clave
# 
# ```
# F_m = F_{m-1} + η·h_m(residuo)
# learning_rate
# early stopping
# XGBoost / LightGBM / CatBoost
# ```
# 


from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
X,y = load_breast_cancer(return_X_y=True)
Xe,Xp,ye,yp = train_test_split(X,y,test_size=.25,random_state=1)
m = HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, early_stopping=True, random_state=0).fit(Xe,ye)
print("iteraciones usadas:", m.n_iter_, " exactitud:", round(m.score(Xp,yp),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# iteraciones usadas: 99  exactitud: 0.951
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es early stopping?
# 2. ¿Qué controla learning_rate?
# 3. ¿Dónde brilla el boosting?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Detener el entrenamiento cuando la validación deja de mejorar
# 2. Cuánto aporta cada árbol
# 3. En datos tabulares
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué entrena cada nuevo árbol en boosting?
# - A) Una muestra aleatoria
# - B) El error residual del modelo actual
# - C) Los atípicos
# - D) Los datos originales sin cambios
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Corrige los errores previos.
# 
# </details>

# ## ML2.3 · KNN, SVM y Naive Bayes
# 
# ### Explicado fácil
# KNN: 'dime con quién andas y te diré quién eres': clasifica según los vecinos más cercanos. SVM: busca la calle más ancha que separe las clases.
# 
# ### Desarrollo
# - **KNN:** clasifica por mayoría de los $k$ vecinos más cercanos; sensible a la escala (estandarizar) y lento con muchos datos.
# - **SVM:** hiperplano de **máximo margen**; con *kernels* (RBF, polinomial) separa datos no lineales; $C$ controla la tolerancia a errores.
# - **Naive Bayes:** $P(c\mid x)\propto P(c)\prod_i P(x_i\mid c)$; rápido y sorprendentemente bueno en texto.
# 
# Elige por tamaño de datos, necesidad de interpretar y costo de predicción; siempre compáralos con un modelo base simple.
# 
# ### Sintaxis clave
# 
# ```
# KNN (k, distancia)
# SVM (margen, kernel, C)
# Naive Bayes: P(c|x) ∝ P(c)ΠP(xᵢ|c)
# ```
# 


from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
X,y = load_iris(return_X_y=True)
for n,m in [("KNN",KNeighborsClassifier(5)),("SVM",SVC()),("NB",GaussianNB())]:
    print(n, round(cross_val_score(make_pipeline(StandardScaler(),m),X,y,cv=5).mean(),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# KNN 0.96
# SVM 0.967
# NB 0.953
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace un kernel en SVM?
# 2. ¿Qué asume Naive Bayes?
# 3. ¿Qué controla C en SVM?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Permite separar datos no lineales
# 2. Independencia entre variables
# 3. La tolerancia a errores de clasificación
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Por qué hay que estandarizar con KNN?
# - A) Porque es un árbol
# - B) Porque es lento
# - C) Porque usa texto
# - D) Porque usa distancias
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Las escalas afectan las distancias.
# 
# </details>

# ## ML2.4 · Ingeniería de variables y pipelines
# 
# ### Explicado fácil
# Los modelos comen números. Preparar bien la comida (variables) vale más que cambiar de cocinero (algoritmo).
# 
# ### Desarrollo
# Numéricas: escalar (`StandardScaler`), transformar asimetrías (log), discretizar. Categóricas: *one-hot*, ordinal, por frecuencia o por objetivo (cuidando la fuga). Fechas: mes, día de la semana, estacionalidad cíclica. Texto: TF-IDF.
# 
# ```python
# from sklearn.pipeline import Pipeline
# from sklearn.compose import ColumnTransformer
# prep = ColumnTransformer([("num", StandardScaler(), num_cols),
#                           ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)])
# pipe = Pipeline([("prep", prep), ("modelo", LogisticRegression())])
# ```
# 
# **Fuga de datos:** usar información que no existiría al predecir (o ajustar el escalador con todo el conjunto). El `Pipeline` evita la fuga porque ajusta solo con el entrenamiento.
# 
# #### 💬 Conversación de estudio: «Modelos de árboles»
# 
# **Ingeniero Pablo:** Un árbol de decisión parte los datos con preguntas sí/no. ¿Qué problema tiene uno solo?
# 
# **Becaria Lidia:** Se sobreajusta con facilidad.
# 
# **Pablo:** Un bosque aleatorio promedia muchos árboles entrenados con muestras distintas. ¿Y el boosting?
# 
# **Lidia:** Construye árboles en secuencia, cada uno corrigiendo los errores del anterior; XGBoost y LightGBM son rápidos.
# 
# **Pablo:** Y antes del modelo, la ingeniería de variables, dentro de un pipeline, para evitar fugas de información.
# 
# ### Sintaxis clave
# 
# ```
# StandardScaler
# OneHotEncoder
# ColumnTransformer
# Pipeline
# TF-IDF
# fuga de datos
# ```
# 


import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
d = pd.DataFrame({"edad":[22,35,58,41,29,63],"ciudad":["Quito","Cuenca","Quito","Guayaquil","Cuenca","Quito"],"compra":[0,1,1,0,0,1]})
prep = ColumnTransformer([("n",StandardScaler(),["edad"]),("c",OneHotEncoder(),["ciudad"])])
m = Pipeline([("prep",prep),("clf",LogisticRegression())]).fit(d[["edad","ciudad"]], d["compra"])
print(m.predict(pd.DataFrame({"edad":[50],"ciudad":["Quito"]})))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace OneHotEncoder?
# 2. ¿Qué es fuga de datos?
# 3. ¿Para qué sirve TF-IDF?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Convierte categorías en columnas 0/1
# 2. Que información de prueba influya en el entrenamiento
# 3. Para representar texto numéricamente
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Por qué usar Pipeline?
# - A) Para acelerar el hardware
# - B) Para ver gráficos
# - C) Para guardar CSV
# - D) Para evitar fuga de datos y repetir el mismo procesamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Procesamiento reproducible.
# 
# </details>

# # Bloque ML3

# ## ML3.1 · Clustering: k-means, jerárquico y DBSCAN
# 
# ### Explicado fácil
# Es ordenar la ropa sin etiquetas: por parecido de color, talla y tela. Cada método define 'parecido' a su manera.
# 
# ### Desarrollo
# **k-means:** centroides, $k$ fijo, grupos esféricos. **Jerárquico aglomerativo:** dendrograma y cortes. **DBSCAN:** grupos por densidad (`eps`, `min_samples`), detecta atípicos y no requiere $k$. Evaluación sin etiquetas: **silueta** ($-1$ a $1$; cerca de 1 es mejor) y Davies-Bouldin, más la utilidad para el negocio. Siempre estandariza las variables antes de agrupar.
# 
# ### Sintaxis clave
# 
# ```
# k-means
# jerárquico
# DBSCAN (eps, min_samples)
# silueta ∈ [−1,1]
# ```
# 


import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score
rng = np.random.default_rng(0)
X = np.vstack([rng.normal(0,.5,(30,2)), rng.normal(4,.5,(30,2)), rng.normal([0,4],.5,(30,2))])
for k in (2,3,4):
    print(k, round(silhouette_score(X, KMeans(k,n_init=10,random_state=0).fit_predict(X), random_state=0),3))
print("DBSCAN grupos:", len(set(DBSCAN(eps=.8,min_samples=5).fit_predict(X)) - {-1}))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 2 0.6
# 3 0.776
# 4 0.657
# DBSCAN grupos: 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué mide la silueta?
# 2. ¿Qué muestra un dendrograma?
# 3. ¿Por qué estandarizar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Qué tan bien separados están los grupos
# 2. La jerarquía de uniones
# 3. Para que las escalas no distorsionen distancias
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué algoritmo detecta atípicos y no necesita k?
# - A) KNN
# - B) k-means
# - C) DBSCAN
# - D) Regresión
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se basa en densidad.
# 
# </details>

# ## ML3.2 · Reducción de dimensiones: PCA
# 
# ### Explicado fácil
# Resumir una película de dos horas en un tráiler de 2 minutos que conserva lo esencial: PCA conserva la mayor variación posible con menos variables.
# 
# ### Desarrollo
# **PCA** proyecta los datos sobre ejes ortogonales (componentes principales) que capturan la mayor varianza: son los autovectores de la matriz de covarianza $\Sigma$, ordenados por autovalor. Se estandarizan las variables. La **varianza explicada** acumulada guía cuántos componentes conservar (por ejemplo, 95 %).
# 
# ```python
# from sklearn.decomposition import PCA
# pca = PCA(n_components=0.95).fit(X_estandarizado)
# print(pca.explained_variance_ratio_.cumsum())
# ```
# 
# Para visualizar estructuras no lineales se usan t-SNE o UMAP (no sirven para medir distancias).
# 
# ### Sintaxis clave
# 
# ```
# componentes = autovectores de Σ
# varianza explicada
# t-SNE / UMAP
# ```
# 


from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
X,_ = load_wine(return_X_y=True)
p = PCA(random_state=0).fit(StandardScaler().fit_transform(X))
print("varianza explicada acumulada:", p.explained_variance_ratio_.cumsum().round(3)[:4])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# varianza explicada acumulada: [0.362 0.554 0.665 0.736]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué se usa PCA?
# 2. ¿Qué es la varianza explicada?
# 3. ¿UMAP sirve para modelar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para reducir dimensiones y visualizar
# 2. La parte de la variación que captura cada componente
# 3. Principalmente para visualizar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué captura el primer componente principal?
# - A) La mayor varianza
# - B) La menor varianza
# - C) La media
# - D) Los atípicos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Dirección de máxima variación.
# 
# </details>

# ## ML3.3 · Desbalance de clases y umbral de decisión
# 
# ### Explicado fácil
# Si solo 1 de cada 1000 transacciones es fraude, el modelo aprende que decir 'no fraude' es lo más cómodo. Hay que corregirlo.
# 
# ### Desarrollo
# Técnicas: pesos de clase (`class_weight="balanced"`), submuestreo de la mayoritaria, sobremuestreo (**SMOTE**, solo sobre entrenamiento) y, sobre todo, **elegir el umbral** según el costo de FN y FP. Evalúa con PR-AUC, recall y precisión, no con exactitud. Si necesitas probabilidades reales, **calibra** el modelo. Ejemplo: si perder un fraude cuesta 100 y una falsa alarma cuesta 1, conviene un umbral bajo.
# 
# ### Sintaxis clave
# 
# ```
# class_weight
# SMOTE
# PR-AUC
# calibración
# umbral por costo
# ```
# 


import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score
rng = np.random.default_rng(0)
X = np.vstack([rng.normal(0,1,(950,2)), rng.normal(2,1,(50,2))]); y = np.array([0]*950+[1]*50)
for w in (None,"balanced"):
    p = LogisticRegression(class_weight=w).fit(X,y).predict(X)
    print(w, "recall", round(recall_score(y,p),2), "precisión", round(precision_score(y,p),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# None recall 0.62 precisión 0.84
# balanced recall 0.92 precisión 0.37
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace class_weight='balanced'?
# 2. ¿Qué métrica es mejor con desbalance?
# 3. ¿De qué depende el umbral ideal?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Penaliza más los errores de la clase minoritaria
# 2. PR-AUC o recall/precisión
# 3. Del costo de los falsos positivos y negativos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuándo se aplica SMOTE?
# - A) Solo al conjunto de entrenamiento
# - B) Antes de dividir los datos
# - C) Solo en prueba
# - D) Nunca
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Evita fuga de datos.
# 
# </details>

# ## ML3.4 · Explicabilidad: importancia, SHAP y modelos interpretables
# 
# ### Explicado fácil
# Un modelo que rechaza un crédito debe poder decir por qué. Si no se puede explicar, no se puede confiar ni auditar.
# 
# ### Desarrollo
# **Global:** importancia por permutación (cuánto empeora el modelo al desordenar una variable) y dependencia parcial. **Local:** **SHAP** (valores de Shapley: contribución de cada variable a una predicción concreta) y LIME. Modelos interpretables por diseño: regresión, árboles pequeños, reglas, GAM. Advertencias: la importancia no implica causalidad, y variables correlacionadas se reparten el crédito.
# 
# ### Sintaxis clave
# 
# ```
# permutation importance
# SHAP
# LIME
# dependencia parcial
# interpretable por diseño
# ```
# 


from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
X,y = load_breast_cancer(return_X_y=True)
Xe,Xp,ye,yp = train_test_split(X,y,random_state=0)
m = RandomForestClassifier(100,random_state=0).fit(Xe,ye)
r = permutation_importance(m,Xp,yp,n_repeats=5,random_state=0)
print("variables más importantes (índices):", r.importances_mean.argsort()[::-1][:3])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# variables más importantes (índices): [20 27 23]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Importancia implica causalidad?
# 2. ¿Qué es un modelo interpretable por diseño?
# 3. ¿Qué es la importancia por permutación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. Uno cuya lógica se entiende directamente
# 3. La caída de rendimiento al barajar una variable
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué explican los valores SHAP?
# - A) La memoria
# - B) La contribución de cada variable a una predicción
# - C) El error total
# - D) El tiempo de entrenamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Atribución local.
# 
# </details>

# ## ML3.5 · Redes neuronales: de la neurona al aprendizaje profundo
# 
# ### Explicado fácil
# Una neurona artificial suma señales con pesos y decide si 'se enciende'. Muchas neuronas en capas aprenden patrones complejos, como reconocer un gato.
# 
# ### Desarrollo
# Una neurona calcula $z=\mathbf{w}\cdot\mathbf{x}+b$ y aplica una activación $a=\sigma(z)$ (ReLU $=\max(0,z)$, sigmoide, tanh). Capas apiladas forman una red; se entrena con **retropropagación** y **descenso de gradiente** (SGD, Adam), minimizando una pérdida:
# 
# $$w\leftarrow w-\eta\,\frac{\partial L}{\partial w}$$
# 
# Hiperparámetros: capas, neuronas, tasa de aprendizaje, tamaño de lote. Para evitar sobreajuste: *dropout*, regularización y parada temprana. Arquitecturas: **CNN** (imágenes), **RNN** (secuencias) y **Transformer** (texto y más). Con pocos datos tabulares, un modelo de árboles suele superar a una red.
# 
# #### 💬 Conversación de estudio: «Agrupar y explicar»
# 
# **Científico Rodrigo:** Sin etiquetas, k-means agrupa los puntos por cercanía; hay que elegir k.
# 
# **Analista Silvia:** ¿Y para visualizar muchas variables?
# 
# **Rodrigo:** PCA reduce dimensiones conservando la mayor varianza. Si solo el 1 % son fraudes, hay desbalance y conviene ajustar el umbral.
# 
# **Silvia:** ¿Cómo explicas al jefe una predicción?
# 
# **Rodrigo:** Con la importancia de variables y valores SHAP. Y una red neuronal aprende representaciones por capas.
# 
# ### Sintaxis clave
# 
# ```
# z = w·x + b
# ReLU(z) = max(0,z)
# retropropagación
# descenso de gradiente
# dropout
# CNN / RNN / Transformer
# ```
# 


import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.datasets import make_moons
X,y = make_moons(400, noise=.2, random_state=0)
m = MLPClassifier((16,16), max_iter=800, random_state=0).fit(X[:300],y[:300])
print("exactitud en prueba:", round(m.score(X[300:],y[300:]),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# exactitud en prueba: 0.97
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace la función de activación?
# 2. ¿Qué arquitectura se usa en imágenes?
# 3. ¿Qué es dropout?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Introduce no linealidad
# 2. CNN
# 3. Apagar neuronas al azar para reducir el sobreajuste
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué algoritmo ajusta los pesos de una red?
# - A) PCA
# - B) Retropropagación con descenso de gradiente
# - C) Bootstrap
# - D) Clustering
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Calcula gradientes capa por capa.
# 
# </details>
