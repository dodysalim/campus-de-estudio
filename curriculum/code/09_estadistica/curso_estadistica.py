#!/usr/bin/env python
# coding: utf-8

# # Estadística
# 
# Descriptiva, probabilidad y Bayes, distribuciones, intervalos de confianza, pruebas de hipótesis, chi-cuadrado, ANOVA, regresión, estadística bayesiana, bootstrap y diseño de estudios.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **ES1**: 1. Población, muestra y tipos de datos; 2. Tablas de frecuencia y medidas de tendencia central; 3. Medidas de dispersión y forma; 4. Probabilidad básica y reglas; 5. Teorema de Bayes
# - **ES2**: 1. Variables aleatorias, esperanza y varianza; 2. Distribuciones discretas: binomial y Poisson; 3. La distribución normal y el teorema del límite central; 4. Intervalos de confianza; 5. Pruebas de hipótesis: z, t y proporciones
# - **ES3**: 1. Chi-cuadrado: asociación entre variables categóricas; 2. ANOVA y comparaciones múltiples; 3. Regresión lineal, múltiple y diagnóstico; 4. Estadística bayesiana; 5. Bootstrap, pruebas no paramétricas y muestras pequeñas; 6. Estadística aplicada: diseño de estudios y práctica profesional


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


# # Bloque ES1

# ## ES1.1 · Población, muestra y tipos de datos
# 
# ### Idea intuitiva
# Para saber si una sopa tiene sal no te la tomas toda: pruebas una cucharada. La sopa es la población y la cucharada es la muestra.
# 
# ### Desarrollo
# **Definiciones.** La **población** son todos los elementos de interés; la **muestra**, un subconjunto. Un **parámetro** describe la población ($\mu,\ \sigma,\ p$); un **estadístico** describe la muestra ($\bar x,\ s,\ \hat p$) y se usa para estimar el parámetro.
# 
# **Tipos de variables.** Cualitativas (nominal, ordinal) y cuantitativas (discreta, continua).
# 
# **Muestreo.** *Probabilístico* (aleatorio simple, estratificado, por conglomerados, sistemático) o *no probabilístico* (por conveniencia). Una buena muestra es **representativa**; hay **sesgo** si algunos elementos tienen mayor probabilidad de ser elegidos.
# 
# **Ejemplo resuelto.** Población de $100\,000$ estaturas con $\mu\approx170$ cm; una muestra aleatoria de $100$ da $\bar x\approx169{,}4$: cercana al parámetro, pero no idéntica (variabilidad de muestreo).
# 
# ### Conceptos clave
# 
# - parámetro (μ, σ) vs estadístico (x̄, s)
# - muestreo aleatorio / estratificado
# - sesgo
# 


import numpy as np
rng = np.random.default_rng(0)
poblacion = rng.normal(170, 10, 100000)          # estaturas
muestra = rng.choice(poblacion, 100, replace=False)
print("parámetro μ =", round(poblacion.mean(),2), "  estadístico x̄ =", round(muestra.mean(),2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# parámetro μ = 169.99   estadístico x̄ = 169.37
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el sesgo de selección?
# 2. ¿Ejemplo de variable ordinal?
# 3. ¿Qué muestreo divide por grupos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una muestra no representativa
# 2. Nivel de satisfacción
# 3. Estratificado
# 
# </details>
# 
# ### Problema de autoevaluación
# x̄ (media muestral) es un…
# - A) Sesgo
# - B) Parámetro
# - C) Estadístico
# - D) Constante
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Describe la muestra.
# 
# </details>

# ## ES1.2 · Tablas de frecuencia y medidas de tendencia central
# 
# ### Idea intuitiva
# Una tabla de frecuencias cuenta cuántas veces ocurre cada valor. La media, la mediana y la moda son tres formas de decir 'lo típico'.
# 
# ### Desarrollo
# **Medidas de tendencia central.** Media $\bar x=\dfrac{\sum x_i}n$; media ponderada $\dfrac{\sum w_ix_i}{\sum w_i}$; mediana (valor central); moda (más frecuente); media geométrica $\left(\prod x_i\right)^{1/n}$ (para crecimientos) y armónica (para promedios de tasas). La media es sensible a extremos; la mediana no.
# 
# **Forma.** Simétrica ($\bar x\approx$ mediana), sesgada a la derecha ($\bar x>$ mediana) o a la izquierda ($\bar x<$ mediana).
# 
# **Ejemplo resuelto.** Datos $4,5,5,6,7,7,7,9,10,40$: media $=\frac{100}{10}=10$; mediana $=7$; moda $=7$. El valor atípico $40$ arrastra la media por encima de la mediana (sesgo a la derecha). Crecimientos $1{,}10;\ 1{,}05;\ 1{,}20$: media geométrica $=(1{,}386)^{1/3}\approx1{,}1149$.
# 
# ### Conceptos clave
# 
# - x̄ $= \frac{\sum x}{n}$
# - media ponderada
# - mediana
# - moda
# - media geométrica $= \left(\prod x\right)^{\frac{1}{n}}$
# 


import numpy as np, collections
datos = [4,5,5,6,7,7,7,9,10,40]
print("frecuencias:", dict(collections.Counter(datos)))
print("media:", np.mean(datos), " mediana:", np.median(datos), " moda:", collections.Counter(datos).most_common(1)[0][0])
crec = [1.10, 1.05, 1.20]
print("crecimiento medio (geométrica):", round(np.prod(crec)**(1/3),4))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# frecuencias: {4: 1, 5: 2, 6: 1, 7: 3, 9: 1, 10: 1, 40: 1}
# media: 10.0  mediana: 7.0  moda: 7
# crecimiento medio (geométrica): 1.1149
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué media se usa para crecimientos?
# 2. ¿Cómo es una distribución sesgada a la derecha?
# 3. ¿Qué es frecuencia relativa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La geométrica
# 2. Media mayor que la mediana
# 3. La proporción de veces que aparece un valor
# 
# </details>
# 
# ### Problema de autoevaluación
# Con valores extremos muy altos, la medida más representativa es…
# - A) La varianza
# - B) La media
# - C) La mediana
# - D) El máximo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. No se distorsiona.
# 
# </details>

# ## ES1.3 · Medidas de dispersión y forma
# 
# ### Idea intuitiva
# Dos ciudades pueden tener $20 ^\circ C$ de promedio, pero una varía entre 19 y 21 y la otra entre 5 y 35. La dispersión cuenta esa diferencia.
# 
# ### Desarrollo
# **Medidas de dispersión.**
# 
# $$s^2=\frac{\sum(x_i-\bar x)^2}{n-1},\qquad s=\sqrt{s^2},\qquad \mathrm{CV}=\frac s{\bar x},\qquad \mathrm{IQR}=Q_3-Q_1,\qquad z=\frac{x-\bar x}{s}.$$
# 
# **Regla empírica** (datos normales): $\approx68\%$, $95\%$, $99{,}7\%$ en $\bar x\pm1s,\pm2s,\pm3s$. **Chebyshev** (cualquier distribución): al menos $1-\frac1{k^2}$ de los datos está a menos de $k$ desviaciones. El diagrama de caja detecta atípicos.
# 
# **Ejemplo resuelto.** A $=(19,20,20,21,20)$ y B $=(5,12,20,28,35)$ tienen media $20$, pero $s_A=0{,}71$ ($\mathrm{CV}=3{,}5\%$) y $s_B=12{,}02$ ($\mathrm{CV}=60{,}1\%$): B es mucho más disperso. Un CI de $130$ con $\mu=100$, $\sigma=15$ tiene $z=2$.
# 
# ### Conceptos clave
# 
# - $s^{2} = \frac{\sum \left(x - \bar{x}\right)^{2}}{n - 1}$
# - CV = s/x̄
# - z = (x−x̄)/s
# - 68–95–99,7
# - Chebyshev $1 - \frac{1}{k^{2}}$
# 


import numpy as np
A = np.array([19,20,20,21,20]); B = np.array([5,12,20,28,35])
for n,d in (("A",A),("B",B)):
    print(n, "media", d.mean(), "s =", round(d.std(ddof=1),2), "CV =", round(d.std(ddof=1)/d.mean()*100,1), "%")
z = (130-100)/15; print("z de CI 130 (μ=100, σ=15):", z)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A media 20.0 s = 0.71 CV = 3.5 %
# B media 20.0 s = 12.02 CV = 60.1 %
# z de CI 130 (μ=100, σ=15): 2.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Por qué $n - 1$ en la varianza muestral?
# 2. ¿Qué dice la regla empírica?
# 3. ¿Qué es un puntaje z?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para corregir el sesgo del estimador
# 2. 68–95–99,7 % en $\pm 1, 2$ y 3 desviaciones
# 3. Cuántas desviaciones está un dato de la media
# 
# </details>
# 
# ### Problema de autoevaluación
# El coeficiente de variación sirve para…
# - A) Comparar dispersión entre conjuntos con escalas distintas
# - B) Calcular la mediana
# - C) Hallar la moda
# - D) Contar datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. CV = s/x̄.
# 
# </details>

# ## ES1.4 · Probabilidad básica y reglas
# 
# ### Idea intuitiva
# La probabilidad mide qué tan posible es algo, de 0 (imposible) a 1 (seguro). Se calcula contando casos favorables entre casos posibles.
# 
# ### Desarrollo
# **Definición y axiomas.** Con resultados equiprobables, $P(A)=\dfrac{\text{favorables}}{\text{posibles}}$. Axiomas de Kolmogórov: $0\le P\le1$; $P(\Omega)=1$; aditividad. Reglas:
# 
# $$\begin{gathered}P(A^c)=1-P(A),\qquad P(A\cup B)=P(A)+P(B)-P(A\cap B) \\ P(A\mid B)=\frac{P(A\cap B)}{P(B)} \\ \text{independientes: }P(A\cap B)=P(A)P(B).\end{gathered}$$
# 
# **Conteo.** Permutaciones $n!$ y $\frac{n!}{(n-r)!}$; combinaciones $\binom nr=\frac{n!}{r!(n-r)!}$.
# 
# **Ejemplo resuelto.** Dos dados suman $7$: $\frac6{36}=0{,}1667$. Al menos un $6$ en $3$ lanzamientos: $1-\left(\frac56\right)^3=0{,}4213$. Comités de $3$ entre $10$: $\binom{10}3=120$. Si $P(A\cap B)=0{,}12$ y $P(B)=0{,}30$: $P(A\mid B)=0{,}4$.
# 
# ### Conceptos clave
# 
# - P(A) = favorables/posibles
# - $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
# - P(A|B) $= \frac{P(A \cap B)}{P(B)}$
# - C(n,r) = n!/(r!(n−r)!)
# 


from math import comb, factorial
print("P(suma = 7 con dos dados) =", round(6/36,4))
print("P(al menos un 6 en 3 lanzamientos) =", round(1-(5/6)**3,4))
print("comités de 3 entre 10 personas:", comb(10,3), "  ordenar 5 libros:", factorial(5))
P_AyB, P_B = 0.12, 0.30
print("P(A|B) =", P_AyB/P_B)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(suma = 7 con dos dados) = 0.1667
# P(al menos un 6 en 3 lanzamientos) = 0.4213
# comités de 3 entre 10 personas: 120   ordenar 5 libros: 120
# P(A|B) = 0.4
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuánto es P(Aᶜ)?
# 2. ¿Cuándo importa el orden?
# 3. ¿Qué es probabilidad condicional?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $1 - P(A)$
# 2. En permutaciones
# 3. P(A ∩ B)/P(B)
# 
# </details>
# 
# ### Problema de autoevaluación
# Si A y B son independientes, P(A ∩ B) =
# - A) P(A)−P(B)
# - B) $P(A) \cdot P(B)$
# - C) 0
# - D) P(A)+P(B)
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Regla del producto.
# 
# </details>

# ## ES1.5 · Teorema de Bayes
# 
# ### Idea intuitiva
# Una prueba médica da positivo: ¿estás enfermo? Depende no solo de la prueba, sino de qué tan común es la enfermedad. Bayes combina ambas cosas.
# 
# ### Desarrollo
# **Teorema de Bayes.**
# 
# $$P(A\mid B)=\frac{P(B\mid A)\,P(A)}{P(B)},\qquad P(B)=\sum_iP(B\mid A_i)P(A_i).$$
# 
# $P(A)$ es la probabilidad **a priori**, $P(B\mid A)$ la **verosimilitud** y $P(A\mid B)$ la **a posteriori**. Cuando la condición es rara, incluso pruebas buenas producen muchos falsos positivos (**falacia de la tasa base**).
# 
# **Ejemplo resuelto.** Prevalencia $1\%$, sensibilidad $95\%$, especificidad $90\%$:
# 
# $$P(+)=0{,}95\cdot0{,}01+0{,}10\cdot0{,}99=0{,}1085,\qquad P(\text{enfermo}\mid+)=\frac{0{,}0095}{0{,}1085}\approx0{,}088 .$$
# 
# Solo el $8{,}8\%$ de los positivos está enfermo. Usos: diagnóstico, filtros de spam, detección de fraude.
# 
# #### 💬 Conversación de estudio: «Describir y calcular probabilidades»
# 
# **Profesora Natalia:** Tengo las edades 20, 22, 22, 25, 31. ¿Media, mediana y moda?
# 
# **Alumno Cristian:** Media 24, mediana 22 y moda 22.
# 
# **Natalia:** ¿Y qué mide la desviación estándar?
# 
# **Cristian:** Cuánto se dispersan los datos respecto de la media.
# 
# **Natalia:** Y si 1 % de las personas tiene una enfermedad y la prueba acierta el 95 %, ¿una prueba positiva es un 95 % de estar enfermo?
# 
# **Cristian:** No: por Bayes depende de la prevalencia; la probabilidad real es mucho menor.
# 
# ### Conceptos clave
# 
# - P(A|B) = P(B|A)P(A)/P(B)
# - $P(B) = \sum P(B|A_{i})P(A_{i})$
# - a priori → a posteriori
# 


prev, sens, espec = 0.01, 0.95, 0.90        # prevalencia 1 %, sensibilidad, especificidad
P_pos = sens*prev + (1-espec)*(1-prev)
posterior = sens*prev/P_pos
print(f"P(positivo) = {P_pos:.4f}  →  P(enfermo | positivo) = {posterior:.3f}")
print("¡Solo", round(posterior*100,1), "% aunque la prueba sea 95 % sensible!")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(positivo) = 0.1085  →  P(enfermo | positivo) = 0.088
# ¡Solo 8.8 % aunque la prueba sea 95 % sensible!
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la probabilidad a priori?
# 2. ¿Qué es la probabilidad total?
# 3. ¿Para qué se usa en spam?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La creencia antes de ver evidencia
# 2. $\sum P(B|A_{i})P(A_{i})$
# 3. Naive Bayes
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la enfermedad es muy rara, un positivo…
# - A) No sirve
# - B) Puede ser un falso positivo con alta probabilidad
# - C) Es imposible
# - D) Confirma la enfermedad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tasa base baja.
# 
# </details>

# # Bloque ES2

# ## ES2.1 · Variables aleatorias, esperanza y varianza
# 
# ### Idea intuitiva
# Una variable aleatoria es un número que depende del azar: lo que sale en un dado, el tiempo que tarda un cliente. La esperanza es su promedio a largo plazo.
# 
# ### Desarrollo
# **Definiciones.** Una variable **discreta** tiene función de probabilidad $p(x)$; una **continua**, densidad $f(x)$ con área $1$.
# 
# $$E[X]=\sum xp(x),\qquad \operatorname{Var}(X)=E[X^2]-(E[X])^2,\qquad E[aX+b]=aE[X]+b,\qquad \operatorname{Var}(aX+b)=a^2\operatorname{Var}(X).$$
# 
# Además $E[X+Y]=E[X]+E[Y]$ siempre; $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$ si son independientes. La acumulada es $F(x)=P(X\le x)$.
# 
# **Ejemplo resuelto.** $x=0,1,2,3$ con $p=0{,}1;\,0{,}3;\,0{,}4;\,0{,}2$: $E=0{,}3+0{,}8+0{,}6=1{,}7$; $E[X^2]=0{,}3+1{,}6+1{,}8=3{,}7$; $\operatorname{Var}=3{,}7-2{,}89=0{,}81$, $\sigma=0{,}9$. Entonces $E[2X+5]=8{,}4$ y $\operatorname{Var}(2X+5)=4\cdot0{,}81=3{,}24$.
# 
# ### Conceptos clave
# 
# - E[X] $= \sum x p(x)$
# - Var $= E[X^{2}] - E\left[X\right]^{2}$
# - E[aX+b] = aE[X]+b
# - Var(aX+b) $= a^{2}\operatorname{Var}\left(X\right)$
# 


import numpy as np
x = np.array([0,1,2,3]); p = np.array([0.1,0.3,0.4,0.2])
E = (x*p).sum(); V = (x**2*p).sum() - E**2
print("E[X] =", round(E,2), " Var =", round(V,2), " σ =", round(V**.5,3))
print("E[2X+5] =", 2*E+5, " Var(2X+5) =", round(4*V,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# E[X] = 1.7  Var = 0.81  σ = 0.9
# E[2X+5] = 8.4  Var(2X+5) = 3.24
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la esperanza?
# 2. ¿Cuánto vale el área bajo $f(x)$?
# 3. ¿Qué es la función de distribución acumulada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El promedio ponderado por probabilidad
# 2. 1
# 3. P(X $\le x$)
# 
# </details>
# 
# ### Problema de autoevaluación
# Var(aX + b) =
# - A) Var(X)+b
# - B) $a^{2} \cdot \operatorname{Var}\left(X\right)$
# - C) $a^{2} + b$
# - D) $a \cdot \operatorname{Var}\left(X\right)$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La constante b no afecta.
# 
# </details>

# ## ES2.2 · Distribuciones discretas: binomial y Poisson
# 
# ### Idea intuitiva
# Binomial: cuántas caras salen en 10 monedas. Poisson: cuántas llamadas llegan a un call center en una hora.
# 
# ### Desarrollo
# **Binomial** $B(n,p)$: éxitos en $n$ ensayos independientes. **Poisson**$(\lambda)$: eventos en un intervalo con tasa media $\lambda$.
# 
# $$P(X=k)=\binom nkp^k(1-p)^{n-k},\ E=np,\ \operatorname{Var}=np(1-p);\qquad P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!},\ E=\operatorname{Var}=\lambda .$$
# 
# Otras: geométrica (ensayos hasta el primer éxito) e hipergeométrica (sin reemplazo). La binomial se aproxima por Poisson si $n$ es grande y $p$ pequeño, y por normal si $np\ge5$ y $n(1-p)\ge5$.
# 
# **Ejemplo resuelto.** $B(10;0{,}3)$: $P(X=3)=\binom{10}3(0{,}3)^3(0{,}7)^7=0{,}2668$. Poisson con $\lambda=4$: $P(X=0)=e^{-4}=0{,}0183$.
# 
# ### Conceptos clave
# 
# - $P(X = k) = C(n,k)p^{k}\left(1 - p\right)^{n-k}$
# - $E = np$
# - Poisson: $\frac{e^{- \lambda}\lambda ^{k}}{k}$!
# - E = Var $= \lambda$
# 


from scipy import stats
b = stats.binom(10, 0.3)
print("P(X=3) =", round(b.pmf(3),4), " P(X≤3) =", round(b.cdf(3),4), " E =", b.mean(), " σ =", round(b.std(),3))
p = stats.poisson(4)
print("Poisson λ=4: P(X=0) =", round(p.pmf(0),4), " P(X≥6) =", round(p.sf(5),4))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(X=3) = 0.2668  P(X≤3) = 0.6496  E = 3.0  σ = 1.449
# Poisson λ=4: P(X=0) = 0.0183  P(X≥6) = 0.2149
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuánto es la varianza de una Poisson?
# 2. ¿Qué condiciones tiene una binomial?
# 3. ¿Cuándo se aproxima por normal?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\lambda$
# 2. n ensayos independientes con p constante
# 3. Si np y $n(1 - p)$ son al menos 5
# 
# </details>
# 
# ### Problema de autoevaluación
# La Poisson modela…
# - A) Medidas continuas
# - B) El número de eventos en un intervalo
# - C) Proporciones
# - D) El tiempo entre eventos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Conteos con tasa $\lambda$.
# 
# </details>

# ## ES2.3 · La distribución normal y el teorema del límite central
# 
# ### Idea intuitiva
# La campana de Gauss aparece en estaturas, errores de medida y sumas de muchas cosas pequeñas. El teorema del límite central explica por qué.
# 
# ### Desarrollo
# **Normal.** $X\sim N(\mu,\sigma^2)$ es simétrica en forma de campana; se estandariza con $Z=\dfrac{X-\mu}{\sigma}\sim N(0,1)$. Percentil clave: $z_{0{,}975}=1{,}96$.
# 
# **Teorema del límite central.** La media de $n$ observaciones independientes con media $\mu$ y varianza $\sigma^2$ es aproximadamente
# 
# $$\bar X\sim N\!\left(\mu,\frac{\sigma^2}n\right)$$
# 
# cuando $n$ crece ($n\ge30$ como guía), sea cual sea la distribución original. Otras continuas: uniforme, exponencial ($E=\frac1\lambda$, tiempos de espera), log-normal.
# 
# **Ejemplo resuelto.** Estaturas $N(170,10^2)$: $P(160<X<185)=\Phi(1{,}5)-\Phi(-1)\approx0{,}7745$; percentil $90$: $170+1{,}28\cdot10\approx182{,}8$ cm. Media de $36$ personas: $\sigma_{\bar X}=\frac{10}{6}$, $P(\bar X>173)=P(Z>1{,}8)=0{,}0359$.
# 
# ### Conceptos clave
# 
# - $Z = \frac{X - \mu}{\sigma }$
# - X̄ ~ $N(\mu , \frac{\sigma ^{2}}{n})$
# - 68–95–99,7
# - exponencial: $E = \frac{1}{\lambda }$
# 


from scipy import stats
X = stats.norm(170, 10)
print("P(160 < X < 185) =", round(X.cdf(185)-X.cdf(160),4))
print("percentil 90 de estatura:", round(X.ppf(0.9),1), "cm")
print("z = ", (185-170)/10, " | P(Z>1.5) =", round(stats.norm.sf(1.5),4))
m = stats.norm(170, 10/36**.5); print("media de 36 personas > 173:", round(m.sf(173),4))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(160 < X < 185) = 0.7745
# percentil 90 de estatura: 182.8 cm
# z =  1.5  | P(Z>1.5) = 0.0668
# media de 36 personas > 173: 0.0359
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es estandarizar?
# 2. ¿Cuánto vale z para 95 % bilateral?
# 3. ¿Cómo es la desviación de la media muestral?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Restar la media y dividir por la desviación
# 2. 1,96
# 3. $\frac{\sigma }{\sqrt{n}}$
# 
# </details>
# 
# ### Problema de autoevaluación
# El teorema del límite central dice que la media muestral tiende a…
# - A) Una exponencial
# - B) Una distribución normal
# - C) Una constante
# - D) Una uniforme
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Con n grande.
# 
# </details>

# ## ES2.4 · Intervalos de confianza
# 
# ### Idea intuitiva
# En vez de afirmar 'el promedio es 72', dices 'estoy 95 % seguro de que está entre 69 y 75'. Es honesto sobre la incertidumbre.
# 
# ### Desarrollo
# **Intervalos de confianza.**
# 
# $$\text{media (}\sigma\text{ desconocida): }\bar x\pm t_{\alpha/2,\,n-1}\frac s{\sqrt n},\qquad \text{proporción: }\hat p\pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}n}.$$
# 
# Margen de error $E=z\frac\sigma{\sqrt n}$ y tamaño de muestra $n=\left(\frac{z\sigma}{E}\right)^2$.
# 
# **Interpretación.** El $95\%$ de los intervalos construidos con este método contiene el parámetro; **no** significa «hay $95\%$ de probabilidad de que $\mu$ esté en este intervalo». Más confianza $\Rightarrow$ intervalo más ancho; más $n\Rightarrow$ más estrecho.
# 
# **Ejemplo resuelto.** Encuesta con $\hat p=0{,}54$, $n=1000$: $E=1{,}96\sqrt{\frac{0{,}54\cdot0{,}46}{1000}}\approx3{,}1\%$. Para $\pm3\%$ con $95\%$ (peor caso $p=0{,}5$): $n=\left(\frac{1{,}96}{0{,}03}\right)^2\cdot0{,}25\approx1068$.
# 
# ### Conceptos clave
# 
# - x̄ $\pm t \cdot \frac{s}{\sqrt{n}}$
# - p̂ $\pm z\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$
# - $n = \left(\frac{z\sigma }{E}\right)^{2}$
# - IC más ancho con más confianza
# 


import numpy as np
from scipy import stats
x = np.array([72,75,68,71,74,70,73,69,76,72])
print("IC 95 % para μ:", [round(float(v),2) for v in stats.t.interval(0.95, len(x)-1, x.mean(), stats.sem(x))])
p, n = 0.54, 1000
E = 1.96*(p*(1-p)/n)**.5
print(f"encuesta: {p:.0%} ± {E:.1%}")
print("n necesario para ±3 % con 95 %:", int(np.ceil((1.96/0.03)**2*0.25)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# IC 95 % para μ: [70.15, 73.85]
# encuesta: 54% ± 3.1%
# n necesario para ±3 % con 95 %: 1068
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué distribución se usa con $\sigma$ desconocida?
# 2. ¿Cómo se calcula el tamaño de muestra?
# 3. ¿Es correcta la interpretación 'hay 95 % de probabilidad de que $\mu$ esté dentro'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. t de Student
# 2. $n = \left(\frac{z\sigma }{E}\right)^{2}$
# 3. No; se refiere al método
# 
# </details>
# 
# ### Problema de autoevaluación
# Al aumentar el tamaño de muestra, el intervalo de confianza…
# - A) No cambia
# - B) Se estrecha
# - C) Desaparece
# - D) Se ensancha
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Menor error estándar.
# 
# </details>

# ## ES2.5 · Pruebas de hipótesis: z, t y proporciones
# 
# ### Idea intuitiva
# Pruebas de hipótesis es un juicio: partes de 'no hay efecto' y solo lo rechazas si los datos serían muy raros bajo esa suposición.
# 
# ### Desarrollo
# **Pasos.** (1) $H_0$ y $H_1$; (2) nivel $\alpha$; (3) estadístico de prueba; (4) valor $p$ o región crítica; (5) decisión en contexto.
# 
# $$t=\frac{\bar x-\mu_0}{s/\sqrt n},\qquad z=\frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}} .$$
# 
# Dos muestras: $t$ de Welch (varianzas distintas) o pareada. **Error tipo I** ($\alpha$): rechazar $H_0$ siendo cierta; **tipo II** ($\beta$): no rechazarla siendo falsa; potencia $1-\beta$. El **valor $p$** es la probabilidad de resultados al menos tan extremos si $H_0$ fuera cierta. «No rechazar $H_0$» no prueba que sea verdadera; conviene reportar el tamaño del efecto.
# 
# **Ejemplo resuelto.** Con datos de media $\approx51{,}45$ y $H_0:\mu=50$ resulta $t=3{,}75$, $p=0{,}0072<0{,}05$: se rechaza $H_0$.
# 
# #### 💬 Conversación de estudio: «Distribuciones e inferencia»
# 
# **Analista Julia:** Lanzas una moneda 10 veces. ¿Qué distribución describe el número de caras?
# 
# **Estudiante Daniel:** La binomial, con n = 10 y p = 0,5. Y para eventos raros por unidad de tiempo, como llamadas por hora, la de Poisson.
# 
# **Julia:** ¿Por qué es tan importante la distribución normal?
# 
# **Daniel:** Por el teorema del límite central: los promedios de muestras grandes se distribuyen aproximadamente normal, aunque los datos no lo sean.
# 
# **Julia:** ¿Y qué hacemos con eso?
# 
# **Daniel:** Construimos intervalos de confianza para estimar un parámetro y pruebas de hipótesis con z o t para decidir si una diferencia es real. Con muestras pequeñas y varianza desconocida usamos t.
# 
# ### Conceptos clave
# 
# - $t = \frac{\bar{x} - \mu _{0}}{\frac{s}{\sqrt{n}}}$
# - $z = \frac{\hat{p} - p_{0}}{\sqrt{\frac{p_{0}(1 - p_{0})}{n}}}$
# - p < α → rechazar $H_{0}$
# - potencia $= 1 - \beta$
# 


import numpy as np
from scipy import stats
x = np.array([51.2,49.8,52.5,50.9,53.1,51.7,52.0,50.4])
t, p = stats.ttest_1samp(x, 50)
print(f"H0: μ=50 → t={t:.2f}, p={p:.4f}", "→ rechazar H0" if p<0.05 else "→ no rechazar")
a, b = [12,14,13,15,16], [17,18,16,19,20]
t2, p2 = stats.ttest_ind(a, b, equal_var=False); print(f"dos muestras: t={t2:.2f}, p={p2:.4f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# H0: μ=50 → t=3.75, p=0.0072 → rechazar H0
# dos muestras: t=-4.00, p=0.0039
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el valor p?
# 2. ¿Qué es la potencia?
# 3. ¿'No rechazar $H_{0}'$ prueba que es cierta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La probabilidad de datos tan extremos si $H_{0}$ fuera cierta
# 2. 1 − probabilidad de error tipo II
# 3. No
# 
# </details>
# 
# ### Problema de autoevaluación
# Si p < α, entonces…
# - A) Se acepta $H_{0}$
# - B) No se concluye nada
# - C) Se aumenta n
# - D) Se rechaza $H_{0}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Evidencia contra $H_{0}$.
# 
# </details>

# # Bloque ES3

# ## ES3.1 · Chi-cuadrado: asociación entre variables categóricas
# 
# ### Idea intuitiva
# ¿Fumar y enfermedad pulmonar están relacionados? Se compara lo observado en una tabla con lo que se esperaría si no hubiera relación.
# 
# ### Desarrollo
# **Prueba de independencia.**
# 
# $$\chi^2=\sum\frac{(O-E)^2}{E},\qquad E=\frac{\text{total fila}\times\text{total columna}}{N},\qquad gl=(f-1)(c-1).$$
# 
# *Bondad de ajuste:* compara frecuencias observadas con las de un modelo. Condición: $E\ge5$ (si no, prueba exacta de Fisher). Mide **asociación**, no causalidad; la V de Cramér mide la fuerza.
# 
# **Ejemplo resuelto.** Tabla $\begin{pmatrix}30&20\\25&75\end{pmatrix}$ (grupo × compró): esperados $18{,}3;\,31{,}7;\,36{,}7;\,63{,}3$; $\chi^2=16{,}11$ con $1$ g.l., $p=0{,}0001$: hay asociación. $V=\sqrt{16{,}11/150}\approx0{,}33$ (moderada).
# 
# ### Conceptos clave
# 
# - $\chi ^{2} = \frac{\sum \left(O - E\right)^{2}}{E}$
# - gl = (f−1)(c−1)
# - E = (total fila × total col)/N
# 


import numpy as np
from scipy import stats
tabla = np.array([[30, 20],[25, 75]])       # filas: grupo A/B; columnas: compró / no compró
chi2, p, gl, esp = stats.chi2_contingency(tabla)
print(f"χ² = {chi2:.2f}  gl = {gl}  p = {p:.4f}")
print("esperados:", esp.round(1).tolist())
v = (chi2/tabla.sum())**.5; print("V de Cramér ≈", round(v,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# χ² = 16.11  gl = 1  p = 0.0001
# esperados: [[18.3, 31.7], [36.7, 63.3]]
# V de Cramér ≈ 0.33
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuántos gl tiene una tabla $2 \times 2$?
# 2. ¿Qué condición se exige?
# 3. ¿Qué alternativa hay con muestras pequeñas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1
# 2. Esperados de al menos 5
# 3. La prueba exacta de Fisher
# 
# </details>
# 
# ### Problema de autoevaluación
# El chi-cuadrado de independencia evalúa…
# - A) Asociación entre dos variables categóricas
# - B) Diferencia de medias
# - C) Correlación lineal
# - D) Normalidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Compara observado y esperado.
# 
# </details>

# ## ES3.2 · ANOVA y comparaciones múltiples
# 
# ### Idea intuitiva
# Para comparar tres o más grupos (tres métodos de enseñanza) no haces muchas pruebas t: ANOVA los compara a la vez para no inflar el error.
# 
# ### Desarrollo
# **ANOVA de un factor.** $H_0$: todas las medias son iguales. Estadístico
# 
# $$F=\frac{CM_{\text{entre}}}{CM_{\text{dentro}}}.$$
# 
# Supuestos: independencia, normalidad de residuos, varianzas iguales (Levene). Si $F$ es significativo se hacen **comparaciones post hoc** (Tukey, Bonferroni). Alternativa no paramétrica: Kruskal–Wallis.
# 
# **Problema de las pruebas múltiples.** Con $m$ comparaciones a $\alpha=0{,}05$, la probabilidad de al menos un falso positivo es $1-(1-\alpha)^m$; para $m=10$, $\approx40\%$.
# 
# **Ejemplo resuelto.** Grupos A, B, C: $F=28{,}43$, $p\approx0{,}00003$. Tukey: A–B $p=0{,}0004$, A–C $p=0{,}22$, B–C $p<0{,}0001$: B difiere de A y de C; A y C no.
# 
# ### Conceptos clave
# 
# - F = CM_entre/CM_dentro
# - post hoc: Tukey / Bonferroni
# - Kruskal–Wallis
# - $1 - \left(1 - \alpha\right)^{m}$
# 


import numpy as np
from scipy import stats
A = [78,82,75,80,79]; B = [85,88,84,90,87]; C = [76,74,79,77,75]
F, p = stats.f_oneway(A,B,C); print(f"ANOVA: F = {F:.2f}, p = {p:.6f}")
pv = stats.tukey_hsd(A,B,C).pvalue
for i,j,n in ((0,1,"A–B"),(0,2,"A–C"),(1,2,"B–C")): print("Tukey", n, "p =", round(float(pv[i,j]),4))
print("P(≥1 falso positivo en 10 pruebas):", round(1-0.95**10,3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ANOVA: F = 28.43, p = 0.000028
# Tukey A–B p = 0.0004
# Tukey A–C p = 0.2193
# Tukey B–C p = 0.0
# P(≥1 falso positivo en 10 pruebas): 0.401
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué compara F?
# 2. ¿Qué se hace tras un ANOVA significativo?
# 3. ¿Alternativa no paramétrica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La variación entre grupos con la variación dentro
# 2. Pruebas post hoc
# 3. Kruskal–Wallis
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Por qué no hacer muchas pruebas t en vez de ANOVA?
# - A) Es ilegal
# - B) Es más lento
# - C) Infla el error tipo I
# - D) No funciona
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Aumenta la probabilidad de falsos positivos.
# 
# </details>

# ## ES3.3 · Regresión lineal, múltiple y diagnóstico
# 
# ### Idea intuitiva
# La regresión explica una variable con otras. Los diagnósticos revisan si el modelo es confiable o si hay trampas escondidas.
# 
# ### Desarrollo
# **Modelo.** $y=\beta_0+\beta_1x_1+\cdots+\varepsilon$, con mínimos cuadrados $\hat{\boldsymbol\beta}=(X^\top X)^{-1}X^\top\mathbf y$. $R^2$ es la proporción de variación explicada; $R^2$ ajustado penaliza variables inútiles. Pruebas $t$ por coeficiente y $F$ global.
# 
# **Supuestos.** Linealidad, independencia, homocedasticidad y normalidad de residuos.
# 
# **Diagnóstico.** Gráfico de residuos, QQ-plot, *leverage* y distancia de Cook (puntos influyentes), **VIF** (multicolinealidad; $>10$ preocupa), Durbin–Watson (autocorrelación).
# 
# **Extensiones.** Variables categóricas (dummies), interacciones, polinomios, regularización, regresión logística y de Poisson (modelos lineales generalizados).
# 
# **Ejemplo.** Datos simulados con $y=3+2x+\varepsilon$ ajustan $\hat y=2{,}51+2{,}10x$ con $R^2=0{,}904$ y residuos de media $\approx0$.
# 
# ### Conceptos clave
# 
# - $\hat{\beta} = \left(X^{\top }X\right)^{-1}X^{\top }y$
# - $R^{2}$
# - $R^{2}$ ajustado
# - VIF
# - distancia de Cook
# - homocedasticidad
# 


import numpy as np
from scipy import stats
rng = np.random.default_rng(0)
x = rng.uniform(0,10,50); y = 3 + 2*x + rng.normal(0,2,50)
r = stats.linregress(x,y)
print(f"y = {r.intercept:.2f} + {r.slope:.2f}x   R² = {r.rvalue**2:.3f}   p(pendiente) = {r.pvalue:.1e}")
res = y - (r.intercept + r.slope*x)
print("media de residuos ≈", round(res.mean(),4), "  Shapiro p =", round(stats.shapiro(res).pvalue,3), "(>0.05: normalidad plausible)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# y = 2.51 + 2.10x   R² = 0.904   p(pendiente) = 4.0e-26
# media de residuos ≈ 0.0   Shapiro p = 0.428 (>0.05: normalidad plausible)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide el VIF?
# 2. ¿Qué identifica la distancia de Cook?
# 3. ¿Por qué $R^{2}$ ajustado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La multicolinealidad
# 2. Puntos influyentes
# 3. Penaliza variables que no aportan
# 
# </details>
# 
# ### Problema de autoevaluación
# La homocedasticidad significa que los residuos tienen…
# - A) Distribución uniforme
# - B) Media distinta
# - C) Varianza constante
# - D) Autocorrelación
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Misma dispersión para todo x.
# 
# </details>

# ## ES3.4 · Estadística bayesiana
# 
# ### Idea intuitiva
# En vez de partir de cero cada vez, una persona bayesiana empieza con una creencia (a priori), la actualiza con los datos y obtiene una creencia mejorada (a posteriori).
# 
# ### Desarrollo
# **Idea.** $p(\theta\mid\text{datos})\propto p(\text{datos}\mid\theta)\,p(\theta)$. **Caso conjugado:** moneda con prior $\mathrm{Beta}(a,b)$ y $k$ éxitos en $n$ ensayos $\Rightarrow$ posterior $\mathrm{Beta}(a+k,\ b+n-k)$. Un **intervalo creíble** del $95\%$ contiene a $\theta$ con probabilidad $95\%$ dado el modelo.
# 
# **Comparación.** La inferencia bayesiana asigna probabilidades a parámetros e incorpora información previa; se calcula con MCMC (Stan, PyMC). Ventajas: incertidumbre natural, jerarquías, muestras pequeñas; desventajas: elección del prior y costo computacional.
# 
# **Ejemplo resuelto (prueba A/B).** A: $120/1000$, B: $150/1000$, prior uniforme: posterior de A $=\mathrm{Beta}(121,881)$, intervalo creíble $\approx[0{,}101;\ 0{,}142]$; $P(\text{B mejor que A})\approx0{,}97$.
# 
# ### Conceptos clave
# 
# - $p(\theta |x) \propto p(x|\theta)p(\theta)$
# - Beta(a,b) + k éxitos → Beta(a+k, b+n−k)
# - intervalo creíble
# - MCMC
# 


import numpy as np
from scipy import stats
a, b = 1, 1                       # prior uniforme
kA, nA, kB, nB = 120, 1000, 150, 1000
pA, pB = stats.beta(a+kA, b+nA-kA), stats.beta(a+kB, b+nB-kB)
print("intervalo creíble 95 % A:", [round(float(v),4) for v in pA.interval(0.95)])
rng = np.random.default_rng(0)
print("P(B mejor que A) ≈", round((pB.rvs(100000,random_state=rng) > pA.rvs(100000,random_state=rng)).mean(),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# intervalo creíble 95 % A: [0.1013, 0.1416]
# P(B mejor que A) ≈ 0.974
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un intervalo creíble?
# 2. ¿Qué es una distribución conjugada?
# 3. ¿Qué es MCMC?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un intervalo con 95 % de probabilidad posterior para el parámetro
# 2. Un prior cuyo posterior tiene la misma familia
# 3. Un método de simulación para muestrear el posterior
# 
# </details>
# 
# ### Problema de autoevaluación
# En el enfoque bayesiano el posterior combina…
# - A) El p-valor
# - B) Solo los datos
# - C) La verosimilitud y el prior
# - D) Solo el prior
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Prior × verosimilitud.
# 
# </details>

# ## ES3.5 · Bootstrap, pruebas no paramétricas y muestras pequeñas
# 
# ### Idea intuitiva
# Si no conoces la distribución de tus datos, puedes 'remuestrearlos' miles de veces para ver cuánto varía lo que calculas.
# 
# ### Desarrollo
# **Bootstrap.** Se muestrea **con reemplazo** del conjunto original, se recalcula el estadístico miles de veces y la distribución resultante da el error estándar y un intervalo (por percentiles). Útil para medianas, razones y estadísticos complicados.
# 
# **Permutación.** Se reasignan etiquetas al azar para obtener la distribución nula.
# 
# **No paramétricas.** Mann–Whitney (dos grupos), Wilcoxon (pareadas), Kruskal–Wallis, Spearman: no asumen normalidad, pero pierden potencia si los supuestos paramétricos sí se cumplen.
# 
# **Ejemplo resuelto.** Para $12,15,9,30,14,11,13,45,10,16$ la mediana es $13{,}5$ y el intervalo bootstrap del $95\%$ es $\approx[11;\,22{,}5]$ (amplio por pocos datos y dos atípicos).
# 
# ### Conceptos clave
# 
# - bootstrap
# - intervalo percentil
# - prueba de permutación
# - Mann–Whitney
# - Wilcoxon
# - Spearman
# 


import numpy as np
rng = np.random.default_rng(0)
x = np.array([12,15,9,30,14,11,13,45,10,16])
med = [np.median(rng.choice(x, len(x))) for _ in range(5000)]
print("mediana:", np.median(x), " IC bootstrap 95 %:", np.percentile(med,[2.5,97.5]))
from scipy import stats
print("Mann–Whitney p =", round(stats.mannwhitneyu([1,2,3,4,5],[3,4,5,6,9]).pvalue,3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# mediana: 13.5  IC bootstrap 95 %: [11.  22.5]
# Mann–Whitney p = 0.114
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué prueba compara dos grupos sin asumir normalidad?
# 2. ¿Qué es una prueba de permutación?
# 3. ¿Qué estadístico se puede bootstrapear?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Mann–Whitney
# 2. Reasignar etiquetas al azar para obtener la distribución nula
# 3. Cualquiera, como la mediana
# 
# </details>
# 
# ### Problema de autoevaluación
# El bootstrap consiste en…
# - A) Duplicar la muestra
# - B) Remuestrear con reemplazo los datos observados
# - C) Cambiar la hipótesis
# - D) Eliminar datos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Estima la variabilidad del estadístico.
# 
# </details>

# ## ES3.6 · Estadística aplicada: diseño de estudios y práctica profesional
# 
# ### Idea intuitiva
# Las mejores técnicas no arreglan un mal diseño: primero se planifica cómo se recogerán los datos, después se analizan y por último se comunica con honestidad.
# 
# ### Desarrollo
# **Diseño.** Pregunta clara, población, variables, muestreo, **tamaño de muestra y potencia**, aleatorización, controles y ciego. Estudios *experimentales* (permiten causalidad) vs *observacionales* (confusores, sesgos).
# 
# **Análisis.** Plan pre-especificado; supuestos revisados; corrección por comparaciones múltiples (Bonferroni, FDR); tamaños de efecto con intervalos; sensibilidad a atípicos y datos faltantes.
# 
# **Errores comunes.** *p-hacking*, confundir significancia con importancia, correlación $\ne$ causalidad, paradoja de Simpson, sobreajuste, extrapolar.
# 
# **Comunicación.** Gráficos honestos, lenguaje claro, reproducibilidad (código y datos) y ética. En producción se usa control estadístico de procesos (cartas de control, índices $C_p$ y $C_{pk}$).
# 
# #### 💬 Conversación de estudio: «Modelos estadísticos»
# 
# **Investigadora Carmen:** Quiero comparar el rendimiento de tres métodos de enseñanza. ¿Hago tres pruebas t?
# 
# **Asistente Hugo:** Mejor un ANOVA: compara varias medias a la vez y evita inflar el error. Si sale significativo, hago comparaciones múltiples para ver cuáles difieren.
# 
# **Carmen:** ¿Y si quiero relacionar horas de estudio con nota?
# 
# **Hugo:** Regresión lineal, y reviso los supuestos mirando los residuos. Para dos variables categóricas, chi-cuadrado.
# 
# **Carmen:** ¿Y si la muestra es pequeña o no es normal?
# 
# **Hugo:** Bootstrap o pruebas no paramétricas. Y con estadística bayesiana actualizo una creencia previa con los datos.
# 
# ### Resultados y fórmulas
# 
# - plan pre-especificado
# - potencia
# - FDR
# - tamaño de efecto
# - Simpson
# - cartas de control
# $$\displaystyle \frac{Cp}{Cpk}$$
# 

# ### Otro ejemplo
# 
# Lista de verificación de un estudio:
# ☐ Pregunta, hipótesis y métrica definidas ANTES de ver los datos
# ☐ Tamaño de muestra calculado (potencia ≥ 80 %)
# ☐ Aleatorización y control de confusores
# ☐ Supuestos del método revisados
# ☐ Resultados con intervalos y tamaño de efecto
# ☐ Código y datos reproducibles

# ### Ejercicios propuestos
# 1. ¿Qué corrige el FDR?
# 2. ¿Qué mide Cpk?
# 3. ¿Qué debe hacerse antes de ver los datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La proporción de falsos descubrimientos en comparaciones múltiples
# 2. La capacidad real de un proceso respecto a especificaciones
# 3. Definir hipótesis y plan de análisis
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué es el p-hacking?
# - A) Reducir n
# - B) Probar muchos análisis hasta obtener p < 0,05
# - C) Usar bayesiana
# - D) Calcular p con software
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Infla los falsos positivos.
# 
# </details>
