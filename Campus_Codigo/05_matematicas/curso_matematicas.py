#!/usr/bin/env python
# coding: utf-8

# # Matemáticas
# 
# Desde contar manzanas hasta cálculo, álgebra lineal y estadística.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **A**: 1. Número, cantidad y sistemas de numeración; 2. Sistemas de base distinta de 10; 3. Suma y resta de números naturales; 4. Multiplicación y división; 5. Operaciones combinadas y signos de agrupación; 6. Potenciación y sus leyes; 7. Radicación y raíz cuadrada; 8. Divisibilidad y criterios; 9. Números primos y descomposición en factores; 10. Máximo común divisor; 11. Mínimo común múltiplo; 12. Fracciones: concepto, clases y simplificación; 13. Operaciones con fracciones; 14. Fracciones complejas; 15. Números decimales y fracción generatriz; 16. Operaciones con decimales; 17. Sistema métrico decimal y conversión de unidades; 18. Razones y proporciones; 19. Magnitudes proporcionales y reparto proporcional; 20. Regla de tres simple y compuesta; 21. Tanto por ciento; 22. Interés y descuento comercial; 23. Mezclas, aleaciones y promedios; 24. Problemas de móviles, tiempo y trabajo
# - **B**: 1. Preliminares: notación algebraica y valor numérico; 2. Suma y resta de polinomios; 3. Signos de agrupación; 4. Multiplicación algebraica; 5. División algebraica; 6. Productos notables; 7. Cocientes notables; 8. Teorema del residuo y división sintética; 9. Ecuaciones enteras de primer grado; 10. Problemas sobre ecuaciones de primer grado; 11. Factorización I: factor común y agrupación; 12. Factorización II: trinomio cuadrado perfecto y diferencia de cuadrados; 13. Factorización III: trinomio cuadrado perfecto por adición y sustracción; 14. Factorización IV: trinomios x² + bx + c y ax² + bx + c; 15. Factorización V: cubos, suma y diferencia de cubos y Ruffini; 16. Combinación de casos y estrategia de factorización; 17. MCD y MCM de expresiones algebraicas; 18. Fracciones algebraicas: simplificación y operaciones; 19. Fracciones complejas algebraicas; 20. Ecuaciones fraccionarias y literales; 21. Desigualdades e inecuaciones; 22. Funciones y gráficas lineales; 23. Sistemas de ecuaciones de 2 y 3 incógnitas; 24. Determinantes y problemas de sistemas; 25. Potenciación, binomio de Newton y triángulo de Pascal; 26. Teoría de exponentes; 27. Radicales: simplificación y operaciones; 28. Racionalización; 29. Cantidades imaginarias; 30. Ecuaciones de segundo grado: métodos y propiedades de las raíces; 31. Ecuaciones bicuadradas, irracionales y problemas de 2.º grado; 32. Progresiones y logaritmos
# - **1**: 1. Proposiciones y conectores lógicos; 2. Tablas de verdad; 3. Conjuntos y subconjuntos; 4. Operaciones con conjuntos y diagramas de Venn; 5. Conjuntos numéricos; 6. Propiedades de los números reales; 7. Jerarquía de operaciones y signos; 8. Fracciones, decimales y porcentajes; 9. Razones, proporciones y regla de tres; 10. MCM y MCD, divisibilidad y primos; 11. Potencias, exponentes y radicales; 12. Notación científica; 13. Intervalos de números reales; 14. Valor absoluto y distancia; 15. Factoriales, permutaciones y combinaciones; 16. Inducción y deducción; 17. Analogías y razonamiento cuantitativo
# - **2**: 1. Lenguaje y expresiones algebraicas; 2. Operaciones con polinomios; 3. Productos notables; 4. Factorización; 5. División de polinomios, Ruffini y teorema del residuo; 6. Ecuaciones de primer grado; 7. Ecuaciones de segundo grado; 8. Ecuaciones irracionales y con fracciones algebraicas; 9. Inecuaciones de primer y segundo grado; 10. Inecuaciones fraccionarias; 11. Sistemas de ecuaciones lineales; 12. Problemas verbales; 13. Sistemas de inecuaciones y programación lineal; 14. Problemas de optimización: transporte y dieta
# - **3**: 1. Concepto de función, dominio y recorrido; 2. Funciones lineales y afines; 3. Funciones definidas a trozos; 4. Funciones cuadráticas y parábolas; 5. Funciones potencia, raíz y valor absoluto; 6. Traslaciones de funciones; 7. Operaciones y composición de funciones; 8. Funciones inyectivas, sobreyectivas, biyectivas e inversa; 9. Funciones exponenciales; 10. Funciones logarítmicas; 11. Ecuaciones exponenciales y logarítmicas; 12. Modelos matemáticos con funciones
# - **4**: 1. Sucesiones y patrones; 2. Progresiones aritméticas; 3. Progresiones geométricas; 4. Series, binomio de Newton y recurrencias; 5. Interés simple y compuesto; 6. Modelos de crecimiento y decrecimiento
# - **5**: 1. Ángulos y unidades angulares; 2. Rectas, mediatriz, bisectriz y lugares geométricos; 3. Triángulos: clasificación, congruencia y semejanza; 4. Teorema de Pitágoras; 5. Perímetros, áreas y volúmenes; 6. Razones trigonométricas; 7. Ángulos de elevación y depresión; 8. Ley de senos y ley de cosenos; 9. Funciones y gráficas trigonométricas; 10. Identidades trigonométricas; 11. Vectores: módulo, dirección y operaciones; 12. Producto escalar y ángulo entre vectores; 13. Ecuación de la recta, distancia y punto medio; 14. Cónicas: circunferencia, parábola, elipse e hipérbola; 15. Vectores en 3D, producto vectorial, rectas y planos
# - **6**: 1. Noción de límite y límites laterales; 2. Indeterminaciones y técnicas; 3. Límites al infinito y asíntotas; 4. Continuidad; 5. Derivada: definición y tasa de variación; 6. Reglas de derivación; 7. Monotonía, máximos, mínimos e inflexión; 8. Velocidad, aceleración y optimización; 9. Integrales indefinidas (primitivas); 10. Métodos de integración; 11. Integral definida y teorema fundamental; 12. Aplicaciones físicas e integración numérica; 13. Cálculo multivariable
# - **7**: 1. Matrices: concepto, tipos e igualdad; 2. Suma, escalar y producto de matrices; 3. Matriz identidad, inversa y Gauss-Jordan; 4. Sistemas lineales y eliminación de Gauss; 5. Determinantes; 6. Espacios vectoriales, independencia, base y rango; 7. Valores y vectores propios, diagonalización; 8. Álgebra lineal en datos y machine learning
# - **8**: 1. Datos, tablas de frecuencia y gráficos; 2. Media, mediana y moda; 3. Varianza, desviación típica y cuartiles; 4. Experimentos aleatorios, espacio muestral y sucesos; 5. Probabilidad: regla de Laplace y axiomas; 6. Probabilidad condicionada e independencia; 7. Probabilidad total y teorema de Bayes; 8. Variables aleatorias, esperanza y varianza; 9. Distribuciones binomial, Bernoulli y Poisson; 10. Distribución normal; 11. Muestreo, inferencia e intervalos de confianza; 12. Pruebas de hipótesis y A/B testing; 13. Correlación y coeficiente de Pearson; 14. Regresión lineal y evaluación de predicciones; 15. Estadística bayesiana
# - **11**: 1. Números complejos; 2. Ecuaciones diferenciales ordinarias; 3. Sistemas de EDO, Laplace y Fourier; 4. Métodos numéricos y análisis de errores; 5. Optimización con restricciones; 6. Procesos estocásticos y cadenas de Markov; 7. Teoría de la información y entropía; 8. Matemática discreta y teoría de grafos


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


# # Bloque A

# ## A.1 · Número, cantidad y sistemas de numeración
# 
# ### Idea intuitiva
# Imagina que cuentas manzanas y las metes en cajas de 10. Cada caja llena es una «decena»; 10 cajas forman un «saco» (centena). En 347 hay 3 sacos, 4 cajas y 7 manzanas sueltas. Por eso la misma cifra vale distinto según el lugar que ocupa: el 3 de 347 vale 300, no 3.
# 
# ### Desarrollo
# **Definición.** Un *sistema de numeración* es un conjunto de símbolos y reglas para representar cantidades. El sistema **decimal** (base 10) es *posicional*: el valor de cada cifra depende del lugar que ocupa, y cada lugar vale diez veces el de su derecha.
# 
# $$\overline{a_n a_{n-1}\dots a_1 a_0}_{(10)} = a_n\cdot 10^{n} + a_{n-1}\cdot 10^{n-1}+\dots+a_1\cdot 10 + a_0 \qquad (0\le a_i\le 9)$$
# 
# **Desarrollo.** El sistema romano, en cambio, es *aditivo-sustractivo*: los símbolos $I=1,\ V=5,\ X=10,\ L=50,\ C=100,\ D=500,\ M=1000$ se suman, salvo cuando un símbolo menor precede a uno mayor, en cuyo caso se resta ($IV=4$, $IX=9$, $XC=90$, $CM=900$). No tiene cero ni posición, por eso es incómodo para calcular.
# 
# **Ejemplo resuelto.** Convertir $MCMXCIV$.
# 
# 1. Se separa en grupos: $M\,|\,CM\,|\,XC\,|\,IV$.
# 2. Se evalúa cada grupo: $M=1000$; $CM=1000-100=900$; $XC=100-10=90$; $IV=5-1=4$.
# 3. Se suma: $1000+900+90+4=1994$.
# 
# **Error frecuente.** Repetir un símbolo más de tres veces seguidas ($IIII$ en lugar de $IV$) o restar símbolos no permitidos ($VX$ no existe).
# 
# **Para pensar.** ¿Por qué la invención del cero hizo posible el cálculo escrito? Porque permite distinguir $105$ de $15$: sin símbolo para «ningún grupo de diez», la notación posicional es ambigua.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Valor posicional:}\ 4\,725 = 4 \cdot 1000 + 7 \cdot 100 + 2 \cdot 10 + 5$$
# 
# $$\displaystyle \text{Romanos:}\ \text{una letra menor } a \text{la izquierda resta } (IV = 4, XC = 90)$$
# 

# ### Otro ejemplo
# 
# MCMXCIV = 1000 + (1000 − 100) + (100 − 10) + (5 − 1) = 1994.

# ### Ejercicios propuestos
# 1. Escribe 2026 en números romanos.
# 2. ¿Qué número es XLVIII?
# 3. Descompón 30 508 en forma polinómica.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. MMXXVI
# 2. 48
# 3. $3 \cdot 10\,000 + 5 \cdot 100 + 8$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué valor tiene la cifra 6 en el número 365 214?
# - A) 6
# - B) 6000
# - C) 60 000
# - D) 600 000
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El 6 está en las decenas de mil: 60 000.
# 
# </details>

# ## A.2 · Sistemas de base distinta de 10
# 
# ### Idea intuitiva
# Ahora imagina que las cajas solo admiten 2 manzanas. Así cuentan las computadoras: con cajas de 2 (sistema binario). 5 manzanas $= 1$ caja de cuatro + 0 de dos + 1 suelta $= 101_{2}$. Cambiar de base es solo cambiar el tamaño de las cajas.
# 
# ### Desarrollo
# **Definición.** Un número natural $N$ se escribe en **base** $b\ge 2$ como una suma de potencias de $b$ con coeficientes (cifras) entre $0$ y $b-1$:
# 
# $$N=\sum_{k=0}^{n} a_k\, b^{k},\qquad 0\le a_k\le b-1 .$$
# 
# **Desarrollo.** *De base $b$ a base 10*: se aplica la fórmula anterior (valor posicional). *De base 10 a base $b$*: se divide $N$ repetidamente entre $b$ y se leen los **restos de abajo hacia arriba**. Esto funciona porque cada división separa la cifra menos significativa: $N=b\cdot q_1+a_0$, luego $q_1=b\cdot q_2+a_1$, etc.
# 
# **Ejemplo resuelto.** Pasar $45$ a base 2:
# 
# | División | Cociente | Resto |
# |---|---|---|
# | $45\div 2$ | $22$ | $1$ |
# | $22\div 2$ | $11$ | $0$ |
# | $11\div 2$ | $5$ | $1$ |
# | $5\div 2$ | $2$ | $1$ |
# | $2\div 2$ | $1$ | $0$ |
# | $1\div 2$ | $0$ | $1$ |
# 
# Leyendo los restos hacia arriba: $45=101101_{(2)}$. Comprobación: $2^5+2^3+2^2+2^0=32+8+4+1=45$ ✓.
# 
# **Atajo útil.** La base 16 (hexadecimal) agrupa cuatro bits: $1111_{(2)}=F_{(16)}$. Por eso los colores web como `#FF8800` son tres bytes en base 16.
# 
# **Error frecuente.** Leer los restos en el orden en que salen (de arriba hacia abajo) en vez de invertirlos.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(d_{n}...d_{1}d_{0}\right)_{b} = d_{n} \cdot b^{n} + ... + d_{1} \cdot b + d_{0}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 101101_{2} = 32 + 8 + 4 + 1 = 45$$
# 
# Para 45 a base 2: 45÷2 = 22 r1, 22÷2 = 11 r0, 11÷2 = 5 r1, 5÷2 = 2 r1, 2÷2 = 1 r0, 1 → 101101₂.

# ### Ejercicios propuestos
# 1. Convierte 25 a binario.
# 2. Convierte $212_{3}$ a base 10.
# 3. Convierte 100 a base 5.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $11001_{2}$
# 2. $2 \cdot 9 + 1 \cdot 3 + 2 = 23$
# 3. $400_{5}$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto vale $1101_{2}$ en base 10?
# - A) 11
# - B) 13
# - C) 15
# - D) 1101
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $8 + 4 + 0 + 1 = 13$.
# 
# </details>

# ## A.3 · Suma y resta de números naturales
# 
# ### Idea intuitiva
# Sumar es juntar: 5 peras + 3 peras $= 8$ peras. Restar es quitar o comparar: si tenías 8 peras y te comiste 3, quedan 5. Comprueba siempre al revés: lo que quedó (5) más lo que quitaste (3) debe darte lo que tenías (8).
# 
# ### Desarrollo
# **Definición.** La *suma* $a+b$ de naturales cuenta cuántos elementos hay al juntar dos colecciones disjuntas; la *resta* $a-b$ ($a\ge b$) es la operación inversa: el único natural $c$ tal que $b+c=a$.
# 
# **Propiedades de la suma.** Conmutativa $a+b=b+a$; asociativa $(a+b)+c=a+(b+c)$; elemento neutro $a+0=a$. **La resta no es conmutativa ni asociativa:** $5-3\neq 3-5$ (en $\mathbb N$ ni siquiera existe $3-5$).
# 
# **Algoritmo posicional.** Se alinean las cifras por orden de posición. En la suma se «lleva» cuando una columna pasa de $9$; en la resta se «presta» una decena de la columna siguiente.
# 
# **Ejemplo resuelto.** $8\,472-3\,958$:
# 
# - Unidades: $2<8$, se presta: $12-8=4$.
# - Decenas: queda $6$ (7 menos el préstamo): $6>5$, $6-5=1$.
# - Centenas: $4<9$, se presta: $14-9=5$.
# - Millares: queda $7$: $7-3=4$.
# 
# Resultado $4\,514$. **Prueba de la resta:** $4\,514+3\,958=8\,472$ ✓ (la suma verifica la resta porque son operaciones inversas).
# 
# **Error frecuente.** Olvidar restar el préstamo en la columna siguiente.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle M - S = D \Leftrightarrow D + S = M$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 8\,472 - 3\,958 = 4\,514$$
# 
# Prueba: 4 514 + 3 958 = 8 472 ✓.

# ### Ejercicios propuestos
# 1. Calcula $45\,307 + 9\,896 + 128$.
# 2. Calcula $10\,000 - 3\,487$.
# 3. Un número aumentado en 1 250 da 4 000. ¿Cuál es?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 55 331
# 2. 6 513
# 3. 2 750
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la diferencia es 245 y el sustraendo 378, ¿cuál es el minuendo?
# - A) 133
# - B) 523
# - C) 623
# - D) 633
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $M = D + S = 245 + 378 = 623$.
# 
# </details>

# ## A.4 · Multiplicación y división
# 
# ### Idea intuitiva
# Multiplicar es sumar rápido grupos iguales: 4 bolsas con 6 manzanas $= 6 + 6 + 6 + 6 = 24$. Dividir es repartir en partes iguales: 24 manzanas entre 5 niños $= 4$ para cada uno y sobran 4 (el residuo). El residuo siempre es menor que el número de niños; si no, alcanzaba para dar una más a cada uno.
# 
# ### Desarrollo
# **Definición.** La *multiplicación* $a\cdot b$ es una suma repetida: $a\cdot b=\underbrace{b+b+\dots+b}_{a\ \text{veces}}$. La *división entera* de $D$ entre $d\ne 0$ encuentra únicos naturales $q$ (cociente) y $r$ (resto) tales que
# 
# $$D=d\cdot q+r,\qquad 0\le r<d .$$
# 
# (Teorema de la división de Euclides: $q$ y $r$ existen y son únicos.)
# 
# **Propiedades.** La multiplicación es conmutativa, asociativa y **distributiva** respecto de la suma: $a(b+c)=ab+ac$. No existe división entre $0$.
# 
# **Ejemplo resuelto.** $347\div 12$. Buscamos el mayor $q$ con $12q\le 347$:
# 
# $$12\cdot 28=336\le 347<348=12\cdot 29\ \Rightarrow\ q=28,\ r=347-336=11 .$$
# 
# **Prueba:** $12\cdot 28+11=347$ ✓, y se cumple $0\le 11<12$.
# 
# **Aplicación.** El resto sirve para ciclos: ¿qué día de la semana será dentro de $100$ días? Como $100=7\cdot 14+2$, serán $2$ días después del actual.
# 
# **Error frecuente.** Dar un resto mayor o igual que el divisor: si $r\ge d$ el cociente se puede aumentar.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle D = d \cdot c + r, 0 \le r < d$$
# 

# ### Otro ejemplo
# 
# 347 ÷ 12: 12·28 = 336, residuo 11.
# 
# Prueba: 12·28 + 11 = 347 ✓.

# ### Ejercicios propuestos
# 1. Calcula $405 \times 207$.
# 2. Divide 9 875 entre 25.
# 3. ¿Cuál es el mayor residuo posible al dividir entre 8?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 83 835
# 2. 395 exacto
# 3. 7
# 
# </details>
# 
# ### Problema de autoevaluación
# En una división el divisor es 15, el cociente 23 y el residuo 9. ¿Cuál es el dividendo?
# - A) 345
# - B) 354
# - C) 336
# - D) 369
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $15 \cdot 23 + 9 = 345 + 9 = 354$.
# 
# </details>

# ## A.5 · Operaciones combinadas y signos de agrupación
# 
# ### Idea intuitiva
# Los paréntesis son como cajas dentro de cajas: primero abres la más pequeña de adentro. Sin paréntesis, el orden es: primero las potencias, luego multiplicar y dividir, y al final sumar y restar. Como al vestirte: primero la camiseta y después la chompa, no al revés.
# 
# ### Desarrollo
# **Definición.** En una expresión con varias operaciones se respeta la **jerarquía**: (1) signos de agrupación, de adentro hacia afuera; (2) potencias y raíces; (3) multiplicaciones y divisiones, de izquierda a derecha; (4) sumas y restas, de izquierda a derecha.
# 
# Los signos de agrupación son $(\ )$ paréntesis, $[\ ]$ corchetes y $\{\ \}$ llaves; se resuelven en ese orden, del más interno al más externo.
# 
# **Ejemplo resuelto.**
# 
# $$\begin{aligned}
# \{20-[3+2\cdot(8-5)]+4\} &= \{20-[3+2\cdot 3]+4\}\\
# &= \{20-[3+6]+4\}\\
# &= \{20-9+4\}\\
# &= 15 .
# \end{aligned}$$
# 
# **Por qué existe la jerarquía.** Sin una convención, $2+3\cdot 4$ tendría dos valores ($20$ ó $14$). La convención es que la multiplicación «une más fuerte» que la suma, porque $3\cdot 4$ es una abreviatura de $4+4+4$.
# 
# **Error frecuente.** Calcular de izquierda a derecha sin respetar la jerarquía: $2+3\cdot 4=14$, no $20$.
# 
# ### Resultados y fórmulas
# 
# - Orden: ( ) → [ ] → { }
# $$\displaystyle \text{potencias } \to \times \div \to + -$$
# 

# ### Otro ejemplo
# 
# {20 − [3 + 2·(8 − 5)] + 4} = {20 − [3 + 6] + 4} = {20 − 9 + 4} = 15.

# ### Ejercicios propuestos
# 1. Calcula $3 + 4 \cdot 5 - 18 \div 3$.
# 2. Calcula [(15 − 3)÷4 + 2]·3.
# 3. Calcula $2 \cdot \{5 + [8 - (6 - 4)]\}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 17
# 2. 15
# 3. 22
# 
# </details>
# 
# ### Problema de autoevaluación
# Calcula $50 - \{12 + [6 \cdot (9 - 7) - 4]\}$
# - A) 30
# - B) 34
# - C) 38
# - D) 22
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $9 - 7 = 2; 6 \cdot 2 - 4 = 8; 12 + 8 = 20; 50 - 20 = 30$.
# 
# </details>

# ## A.6 · Potenciación y sus leyes
# 
# ### Idea intuitiva
# Una potencia es una multiplicación repetida. $2^{3} = 2 \cdot 2 \cdot 2$: una bacteria se divide en 2, luego cada una en 2, luego otra vez: 8 bacterias. Si multiplicas potencias de la misma base, sumas los exponentes: es como juntar las «veces» que multiplicaste.
# 
# ### Desarrollo
# **Definición.** Para $n\in\mathbb N$, $a^n=\underbrace{a\cdot a\cdots a}_{n\ \text{veces}}$ ($a$ es la *base*, $n$ el *exponente*). Se define además $a^0=1$ si $a\ne0$.
# 
# **Leyes (con $a,b\ne 0$ y $m,n$ enteros):**
# 
# $$\begin{gathered}a^m\cdot a^n=a^{m+n},\qquad \frac{a^m}{a^n}=a^{m-n},\qquad (a^m)^n=a^{mn} \\ (ab)^n=a^nb^n,\qquad a^{-n}=\frac1{a^n}.\end{gathered}$$
# 
# **Justificación.** $a^m\cdot a^n$ tiene $m$ factores y luego $n$ factores: en total $m+n$. De ahí sale $a^0=1$: $a^m/a^m=a^{m-m}=a^0$ y a la vez vale $1$.
# 
# **Ejemplo resuelto (truco del $5$ final).** Para elevar al cuadrado un número que termina en $5$, $(10k+5)^2=100k(k+1)+25$. Con $35=10\cdot 3+5$: $k=3$, $100\cdot 3\cdot 4+25=1225$ ✓ (multiplicar $3\cdot 4=12$ y agregar $25$).
# 
# Y $2^5\cdot 2^3=2^{5+3}=2^8=256$.
# 
# **Error frecuente.** $(a+b)^2\neq a^2+b^2$: falta el doble producto, $(a+b)^2=a^2+2ab+b^2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{m} \cdot a^{n} = a^{m+n}$$
# 
# $$\displaystyle a^{m} \div a^{n} = a^{m-n}$$
# 
# $$\displaystyle \left(a^{m}\right)^{n} = a^{mn}$$
# 
# $$\displaystyle \left(a \cdot b\right)^{n} = a^{n}b^{n}$$
# 
# $$\displaystyle a^{0} = 1$$
# 

# ### Otro ejemplo
# 
# 35² = 1225 (3·4 = 12 y se agrega 25).
# 
# $$\displaystyle 2^{5} \cdot 2^{3} = 2^{8} = 256$$

# ### Ejercicios propuestos
# 1. Calcula $45^{2}$ con el truco del 5.
# 2. Simplifica $5^{7} \div 5^{5}$.
# 3. Calcula $2^{0} + 2^{1} + 2^{2} + 2^{3}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2025
# 2. 25
# 3. 15
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto es $\left(3^{2}\right)^{3} \div 3^{4}$?
# - A) 3
# - B) 9
# - C) 27
# - D) 81
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $3^{6} \div 3^{4} = 3^{2} = 9$.
# 
# </details>

# ## A.7 · Radicación y raíz cuadrada
# 
# ### Idea intuitiva
# La raíz cuadrada es la potencia al revés: ¿qué número multiplicado por sí mismo da 49? El 7. Piensa en baldosas: si tienes 49 baldosas cuadradas y quieres formar un cuadrado, cada lado tendrá 7 baldosas.
# 
# ### Desarrollo
# **Definición.** La *raíz $n$-ésima* de $a$ es el número $b$ tal que $b^n=a$. Para $n=2$: $\sqrt a=b\iff b^2=a$ con $b\ge0$.
# 
# **Propiedades ($a,b\ge0$).**
# 
# $$\sqrt{ab}=\sqrt a\sqrt b,\qquad \sqrt{\frac ab}=\frac{\sqrt a}{\sqrt b}\ (b>0),\qquad \sqrt[n]{a^m}=a^{m/n}.$$
# 
# **Ojo:** $\sqrt{a+b}\neq\sqrt a+\sqrt b$ (por ejemplo $\sqrt{9+16}=5\neq 3+4$).
# 
# **Ejemplo resuelto.** Simplificar $\sqrt{72}$: se extrae el mayor cuadrado perfecto que divide a $72$.
# 
# $$\sqrt{72}=\sqrt{36\cdot 2}=\sqrt{36}\,\sqrt2=6\sqrt2\approx 6(1{,}414)=8{,}49 .$$
# 
# **Cálculo de la raíz de $2025$.** Como $40^2=1600$ y $50^2=2500$, la raíz está entre $40$ y $50$; el número termina en $5$, así que su raíz termina en $5$: $45^2=2025$ ✓.
# 
# **Error frecuente.** Creer que $\sqrt{x^2}=x$; en realidad $\sqrt{x^2}=|x|$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$$
# 
# $$\displaystyle \sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}}$$
# 
# $$\displaystyle \sqrt[n]{a^{m}} = a^{\frac{m}{n}}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \sqrt{144} = 12$$
# 
# $$\displaystyle \sqrt{72} = \sqrt{36 \cdot 2} = 6\sqrt{2} \approx 8{,}49$$
# 
# $$\displaystyle \sqrt{2025} = 45$$

# ### Ejercicios propuestos
# 1. Calcula $\sqrt{1764}$.
# 2. Simplifica $\sqrt{48}$.
# 3. Calcula ∛343.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 42
# 2. $4\sqrt{3}$
# 3. 7
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Entre qué enteros consecutivos está $\sqrt{90}$?
# - A) 8 y 9
# - B) 9 y 10
# - C) 10 y 11
# - D) 7 y 8
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $9^{2} = 81 < 90 < 100 = 10^{2}$.
# 
# </details>

# ## A.8 · Divisibilidad y criterios
# 
# ### Idea intuitiva
# Divisible significa que se reparte sin que sobre nada. Los criterios son atajos para saberlo sin dividir: un número es divisible entre 2 si es par; entre 5 si termina en 0 o 5; entre 3 si al sumar sus cifras sale un múltiplo de 3 (123 → 1 + 2 + 3 = 6 ✓).
# 
# ### Desarrollo
# **Definición.** $a$ es **divisible** entre $b\neq0$ si existe un entero $k$ con $a=b\cdot k$. Los *criterios de divisibilidad* permiten decidirlo sin dividir.
# 
# | Entre | Criterio |
# |---|---|
# | $2$ | termina en cifra par |
# | $3$ | la suma de cifras es múltiplo de $3$ |
# | $4$ | las dos últimas cifras forman un múltiplo de $4$ |
# | $5$ | termina en $0$ ó $5$ |
# | $9$ | la suma de cifras es múltiplo de $9$ |
# | $11$ | (suma de cifras en posición impar) $-$ (suma en posición par) es múltiplo de $11$ |
# 
# **Por qué funciona el criterio del $3$ y del $9$.** Como $10\equiv 1\pmod 9$, resulta $10^k\equiv1$ y por tanto $N\equiv$ (suma de sus cifras) $\pmod 9$. Lo mismo vale para $3$.
# 
# **Ejemplo resuelto.** $N=7128$: suma de cifras $7+1+2+8=18$, múltiplo de $3$ y de $9$; las dos últimas cifras $28=4\cdot7$, luego divisible entre $4$; para $11$: $(8+1)-(2+7)=0$ ✓, divisible entre $11$.
# 

# ### Otro ejemplo
# 
# 7 128: suma de cifras 18 → divisible entre 3 y 9;
# 
# termina en 28 → entre 4.
# 
# Para 11: (8 + 1) − (2 + 7) = 0 → también entre 11.

# ### Ejercicios propuestos
# 1. ¿Es 5 346 divisible entre 6?
# 2. ¿Qué cifra va en 37_ para que sea divisible entre 3 y 5?
# 3. ¿Es 9 284 divisible entre 11?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sí: es par y 5+3+4+6 $= 18$
# 2. 5, porque 375 termina en 5 y 3+7+5 = 15 (370 no sirve: 3+7+0 $= 10$)
# 3. Sí: (4 + 2) − (8 + 9) = −11
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál de estos números es divisible entre 9?
# - A) 4 512
# - B) 7 335
# - C) 8 109
# - D) 2 071
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $8 + 1 + 0 + 9 = 18$, múltiplo de 9.
# 
# </details>

# ## A.9 · Números primos y descomposición en factores
# 
# ### Idea intuitiva
# Los números primos son como los ladrillos básicos: no se pueden partir en piezas más pequeñas (solo entre 1 y sí mismos). Todos los demás números se construyen multiplicando primos: $12 = 2 \cdot 2 \cdot 3$, como una pared hecha de esos ladrillos.
# 
# ### Desarrollo
# **Definición.** Un natural $p>1$ es **primo** si solo tiene dos divisores: $1$ y $p$. Si tiene más, es **compuesto**.
# 
# **Teorema fundamental de la aritmética.** Todo natural $n>1$ se escribe de forma **única** (salvo el orden) como producto de primos:
# 
# $$n=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}.$$
# 
# **Consecuencia: contar divisores.** Cada divisor se forma eligiendo para cada primo un exponente entre $0$ y $\alpha_i$:
# 
# $$d(n)=(\alpha_1+1)(\alpha_2+1)\cdots(\alpha_k+1).$$
# 
# **Ejemplo resuelto.** $360=2^3\cdot3^2\cdot5$, por lo que $d(360)=(3+1)(2+1)(1+1)=24$ divisores.
# 
# **Criba de Eratóstenes.** Para hallar los primos hasta $N$ basta tachar los múltiplos de los primos $\le\sqrt N$. Por eso, para probar si $n$ es primo, solo se divide entre primos $p\le\sqrt n$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle N = p_{1}^{a}$$
# 
# $$\displaystyle p_{2}^{b}$$
# 
# $$\displaystyle ... \Rightarrow \text{número de divisores } = (a + 1)(b + 1)...$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 360 = 2^{3} \cdot 3^{2} \cdot 5$$
# 
# Tiene (3 + 1)(2 + 1)(1 + 1) = 24 divisores.

# ### Ejercicios propuestos
# 1. Descompón 1 260 en factores primos.
# 2. ¿Es 91 primo?
# 3. ¿Cuántos primos hay entre 1 y 30?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $2^{2} \cdot 3^{2} \cdot 5 \cdot 7$
# 2. No: 91 = 7·13
# 3. 10
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuántos divisores tiene $72 = 2^{3} \cdot 3^{2}$?
# - A) 6
# - B) 9
# - C) 12
# - D) 72
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. (3 + 1)(2 + 1) = 12.
# 
# </details>

# ## A.10 · Máximo común divisor
# 
# ### Idea intuitiva
# Tienes 12 peras y 18 manzanas y quieres armar canastas iguales, lo más grandes posible, sin que sobre fruta. ¿Cuántas canastas? 6, el número más grande que divide a 12 y a 18. Cada canasta lleva 2 peras y 3 manzanas. Eso es el MCD.
# 
# ### Desarrollo
# **Definición.** El **máximo común divisor** $\operatorname{MCD}(a,b)$ es el mayor entero que divide a ambos. Dos números son *primos entre sí* si su MCD es $1$.
# 
# **Método 1: factorización.** Se toman los primos comunes con el **menor** exponente.
# 
# **Método 2: algoritmo de Euclides.** Se apoya en la propiedad
# 
# $$\operatorname{MCD}(a,b)=\operatorname{MCD}(b,\ a \bmod b),$$
# 
# y se repite hasta que el resto sea $0$; el último divisor es el MCD. Funciona porque cualquier divisor común de $a$ y $b$ divide también a $a-qb=r$, y viceversa.
# 
# **Ejemplo resuelto.** $\operatorname{MCD}(84,126)$:
# 
# $$126=84\cdot1+42,\qquad 84=42\cdot2+0\ \Rightarrow\ \operatorname{MCD}=42 .$$
# 
# Por factorización: $84=2^2\cdot3\cdot7$ y $126=2\cdot3^2\cdot7$; comunes con menor exponente: $2\cdot3\cdot7=42$ ✓.
# 
# **Aplicación.** Cortar dos tiras de $84$ cm y $126$ cm en trozos iguales, lo más largos posible: cada trozo mide $42$ cm.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \mathrm{MCD} = \text{factores comunes con menor exponente}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \mathrm{MCD}(84, 126): 84 = 2^{2} \cdot 3 \cdot 7$$
# 
# $$\displaystyle 126 = 2 \cdot 3^{2} \cdot 7 \to \mathrm{MCD} = 2 \cdot 3 \cdot 7 = 42$$
# 
# Euclides: 126 ÷ 84 = 1 r42;
# 
# $$\displaystyle 84 \div 42 = 2 r0 \to 42$$

# ### Ejercicios propuestos
# 1. Calcula MCD(150, 225).
# 2. Calcula MCD(36, 60, 84).
# 3. Dos números son primos entre sí si su MCD es...
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 75
# 2. 12
# 3. 1
# 
# </details>
# 
# ### Problema de autoevaluación
# Se quieren cortar dos varillas de 48 cm y 72 cm en trozos iguales del mayor tamaño posible. ¿Cuánto mide cada trozo?
# - A) 12 cm
# - B) 24 cm
# - C) 36 cm
# - D) 144 cm
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. MCD(48, 72) $= 24$.
# 
# </details>

# ## A.11 · Mínimo común múltiplo
# 
# ### Idea intuitiva
# Un bus pasa cada 4 minutos y otro cada 6. Si salen juntos, ¿cuándo coinciden otra vez? A los 12 minutos: el primer número que está en las dos «tablas» (4, 8, 12… y 6, 12…). Eso es el MCM.
# 
# ### Desarrollo
# **Definición.** El **mínimo común múltiplo** $\operatorname{MCM}(a,b)$ es el menor entero positivo que es múltiplo de ambos.
# 
# **Método.** Con la factorización, se toman **todos** los primos (comunes y no comunes) con el **mayor** exponente. Además, para dos números:
# 
# $$\operatorname{MCM}(a,b)\cdot\operatorname{MCD}(a,b)=a\cdot b .$$
# 
# **Ejemplo resuelto.** $\operatorname{MCM}(12,18,30)$:
# 
# $$12=2^2\cdot3,\quad 18=2\cdot3^2,\quad 30=2\cdot3\cdot5\ \Rightarrow\ 2^2\cdot3^2\cdot5=180 .$$
# 
# Comprobación con la fórmula para dos números: $\operatorname{MCM}(12,18)=\frac{12\cdot18}{\operatorname{MCD}(12,18)}=\frac{216}{6}=36$.
# 
# **Aplicación.** Tres luces parpadean cada $12$, $18$ y $30$ segundos. Volverán a coincidir cada $180$ segundos.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \mathrm{MCM} = \text{todos los factores con mayor exponente}$$
# 
# $$\displaystyle \mathrm{MCD}(a,b) \cdot \mathrm{MCM}(a,b) = a \cdot b$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \mathrm{MCM}(12, 18, 30): 2^{2} \cdot 3, 2 \cdot 3^{2}, 2 \cdot 3 \cdot 5 \to 2^{2} \cdot 3^{2} \cdot 5 = 180$$

# ### Ejercicios propuestos
# 1. Calcula MCM(8, 12).
# 2. Calcula MCM(15, 20, 25).
# 3. Si MCD(a,b) $= 6$ y $a \cdot b = 432$, ¿cuánto vale MCM(a,b)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 24
# 2. 300
# 3. 72
# 
# </details>
# 
# ### Problema de autoevaluación
# Tres alarmas suenan cada 4, 6 y 10 minutos. Si sonaron juntas a las 8:00, ¿cuándo vuelven a coincidir?
# - A) 8:20
# - B) 8:30
# - C) 8:60
# - D) 9:00
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. MCM(4, 6, 10) = 60 minutos → 9:00.
# 
# </details>

# ## A.12 · Fracciones: concepto, clases y simplificación
# 
# ### Idea intuitiva
# Una fracción es un pedazo de algo entero. Si partes una pizza en 8 porciones y comes 3, comiste 3/8. Abajo va en cuántas partes la dividiste; arriba, cuántas tomaste. 2/4 y 1/2 son la misma cantidad de pizza: simplificar es usar los números más pequeños posibles.
# 
# ### Desarrollo
# **Definición.** Una **fracción** $\dfrac ab$ ($b\neq0$) representa $a$ partes de una unidad dividida en $b$ partes iguales. Es *propia* si $a<b$, *impropia* si $a\ge b$, y un *número mixto* es un entero más una fracción propia.
# 
# **Fracciones equivalentes.** Multiplicar o dividir numerador y denominador por el mismo número no cambia el valor:
# 
# $$\frac ab=\frac{a\cdot k}{b\cdot k}\quad (k\neq0).$$
# 
# **Simplificación.** Se divide numerador y denominador entre su $\operatorname{MCD}$; así se obtiene la fracción *irreducible*.
# 
# **Ejemplo resuelto.**
# 
# $$\frac{84}{126}=\frac{84\div42}{126\div42}=\frac23 ,\qquad \frac{17}{5}=3+\frac25=3\tfrac25 .$$
# 
# **Comparar fracciones.** $\dfrac ab<\dfrac cd\iff ad<cb$ (con $b,d>0$): se multiplican en cruz.
# 
# **Error frecuente.** Simplificar sumandos en vez de factores: $\dfrac{2+3}{2+5}\ne\dfrac{3}{5}$. Solo se cancelan **factores** comunes.
# 
# #### 💬 Conversación de estudio: «Tres amigos y el mínimo común múltiplo»
# 
# **Profesora Rosa:** Tres buses salen de una terminal: uno cada 12 minutos, otro cada 18 y otro cada 30. Salieron juntos a las 6:00. ¿Cuándo vuelven a coincidir?
# 
# **Alumno Joel:** Es el mínimo común múltiplo de 12, 18 y 30.
# 
# **Rosa:** Descompónlos en primos.
# 
# **Joel:** 12 = 2²·3; 18 = 2·3²; 30 = 2·3·5. Tomo cada primo con su mayor exponente: 2²·3²·5 = 180.
# 
# **Alumna Lucía:** Entonces vuelven a coincidir a los 180 minutos: a las 9:00.
# 
# **Rosa:** Y si quisiera repartir 36 y 60 caramelos en bolsas iguales sin sobrar, usaría el MCD, que es 12.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b} = \frac{a \cdot k}{b \cdot k}$$
# - Impropia a mixta: dividir; el cociente es el entero y el residuo el nuevo numerador
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{84}{126} = \frac{84 \div 42}{126 \div 42} = \frac{2}{3}$$
# 
# $$\displaystyle \frac{17}{5} = 3 \frac{2}{5}$$

# ### Ejercicios propuestos
# 1. Simplifica 72/96.
# 2. Convierte 4 3/7 a fracción impropia.
# 3. Ordena de menor a mayor: 2/3, 3/5, 5/8.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3/4
# 2. 31/7
# 3. 3/5 < 5/8 < 2/3
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es la fracción irreducible de 45/60?
# - A) 9/12
# - B) 3/4
# - C) 15/20
# - D) 5/6
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. MCD $= 15$: 45/15 $= 3$, 60/15 $= 4$.
# 
# </details>

# ## A.13 · Operaciones con fracciones
# 
# ### Idea intuitiva
# Para sumar fracciones las porciones deben ser del mismo tamaño: no puedes sumar medios con tercios directamente; los cambias a sextos (1/2 = 3/6, 1/3 = 2/6) y ahora sí: 5/6. Multiplicar es tomar «una parte de una parte»: la mitad de media pizza es 1/4.
# 
# ### Desarrollo
# **Definición.** Sean $\frac ab$ y $\frac cd$ fracciones con $b,d\neq0$. Se definen:
# 
# $$\frac ab\pm\frac cd=\frac{ad\pm bc}{bd},\qquad \frac ab\cdot\frac cd=\frac{ac}{bd},\qquad \frac ab\div\frac cd=\frac{ad}{bc}\ (c\neq0).$$
# 
# **Por qué se suma así.** Para sumar hay que expresar ambas fracciones con la misma unidad (denominador común): $\frac ab=\frac{ad}{bd}$ y $\frac cd=\frac{bc}{bd}$; entonces basta sumar numeradores. Se usa el $\operatorname{MCM}$ de $b$ y $d$ para trabajar con números más pequeños. La división equivale a multiplicar por el **inverso** del divisor porque $\frac cd\cdot\frac dc=1$.
# 
# **Ejemplo resuelto.** Calcular $\frac34+\frac56-\frac13$.
# 
# 1. $\operatorname{MCM}(4,6,3)=12$.
# 2. $\frac34=\frac9{12},\ \frac56=\frac{10}{12},\ \frac13=\frac4{12}$.
# 3. $\frac{9+10-4}{12}=\frac{15}{12}=\frac54$.
# 
# **Error frecuente.** Sumar numeradores con numeradores y denominadores con denominadores: $\frac12+\frac13\neq\frac25$; lo correcto es $\frac56$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b} \pm \frac{c}{d} = \frac{ad \pm bc}{bd}$$
# 
# $$\displaystyle (\frac{a}{b})(\frac{c}{d}) = \frac{ac}{bd}$$
# 
# $$\displaystyle (\frac{a}{b}) \div (\frac{c}{d}) = \frac{ad}{bc}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{3}{4} + \frac{5}{6} - \frac{1}{3} = \frac{9}{12} + \frac{10}{12} - \frac{4}{12} = \frac{15}{12} = \frac{5}{4}$$

# ### Ejercicios propuestos
# 1. Calcula 2 1/2 + 1 3/4.
# 2. Calcula 5/8 · 12/25.
# 3. Gasté 2/5 de mi dinero y luego 1/3 del resto. ¿Qué fracción me queda?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 4 1/4
# 2. 3/10
# 3. 2/5
# 
# </details>
# 
# ### Problema de autoevaluación
# Calcula (2/3 $\div$ 4/9) · 1/6
# - A) 1/4
# - B) 1/3
# - C) 3/2
# - D) 1/9
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 2/3 · 9/4 = 18/12 = 3/2; 3/2 · 1/6 = 3/12 = 1/4.
# 
# </details>

# ## A.14 · Fracciones complejas
# 
# ### Idea intuitiva
# Una fracción compleja es una fracción encima de otra, como una caja dentro de una caja. Resuelve primero lo de arriba y lo de abajo por separado hasta que cada uno sea una sola fracción, y luego divide.
# 
# ### Desarrollo
# **Definición.** Una **fracción compleja** es una fracción cuyo numerador, denominador o ambos contienen fracciones. Se reduce usando
# 
# $$\frac{\,a/b\,}{\,c/d\,}=\frac{a}{b}\cdot\frac{d}{c}=\frac{ad}{bc}.$$
# 
# **Método.** (1) Se simplifica el numerador a una sola fracción. (2) Se simplifica el denominador a una sola fracción. (3) Se divide aplicando la regla anterior.
# 
# **Ejemplo resuelto.**
# 
# $$\frac{1+\frac12}{1-\frac14}=\frac{\frac32}{\frac34}=\frac32\cdot\frac43=\frac{12}{6}=2 .$$
# 
# **Error frecuente.** Simplificar el $1$ del numerador con el $1$ del denominador: solo se pueden cancelar **factores**, no sumandos.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{\frac{a}{b}}{\frac{c}{d}} = \frac{ad}{bc}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{1 + \frac{1}{2}}{1 - \frac{1}{4}} = \frac{\frac{3}{2}}{\frac{3}{4}} = \frac{3}{2} \cdot \frac{4}{3} = 2$$

# ### Ejercicios propuestos
# 1. Simplifica 1/(1 + 1/3).
# 2. Simplifica (3 − 1/2)/(2 + 1/2).
# 3. Simplifica 1 + 1/(1 + 1/2).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3/4
# 2. 1
# 3. 5/3
# 
# </details>
# 
# ### Problema de autoevaluación
# Simplifica (2/3 + 1/6)/(5/12)
# - A) 2
# - B) 5/6
# - C) 1/2
# - D) 10/3
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 2/3 + 1/6 = 5/6; (5/6)/(5/12) = 12/6 $= 2$.
# 
# </details>

# ## A.15 · Números decimales y fracción generatriz
# 
# ### Idea intuitiva
# Un decimal es otra forma de escribir una fracción: 0,5 es la mitad (1/2), 0,25 es un cuarto. Algunos decimales se repiten sin fin, como 0,333…, que es 1/3: repartir 1 manzana entre 3 nunca da exacto, siempre sobra un poquito.
# 
# ### Desarrollo
# **Definición.** Un número decimal es **exacto** si tiene finitas cifras y **periódico** si un grupo de cifras (el *período*) se repite indefinidamente. La **fracción generatriz** es la fracción cuyo desarrollo decimal es ese número.
# 
# **Reglas.**
# 
# $$0{,}\overline{p}=\frac{p}{9\ldots9}\ \text{(tantos 9 como cifras tiene } p),\qquad 0{,}a\overline{p}=\frac{\overline{ap}-a}{9\ldots90\ldots0}.$$
# 
# **Demostración (caso puro).** Sea $x=0{,}\overline{45}$. Entonces $100x=45{,}\overline{45}$ y restando, $99x=45$, de donde $x=\frac{45}{99}=\frac5{11}$. El mismo truco (multiplicar por $10^k$ y restar) justifica todas las reglas.
# 
# **Ejemplo resuelto (mixto).** $2{,}1\overline{3}$: sea $x=2{,}1333\ldots$ Entonces $100x=213{,}33\ldots$ y $10x=21{,}33\ldots$; restando, $90x=192$, es decir $x=\frac{192}{90}=\frac{32}{15}$ ✓.
# 
# **Dato.** Una fracción irreducible $\frac ab$ tiene decimal exacto si y solo si los únicos primos de $b$ son $2$ y $5$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Puro:}\ \frac{\text{período}}{99...9} (\text{tantos } 9 \text{como cifras del período})$$
# - Mixto: (número sin coma − parte no periódica)/(9...90...0)
# 

# ### Otro ejemplo
# 
# 0,45̅ (45 se repite) = 45/99 = 5/11.
# 
# 2,13̅ (3 se repite) = 2 + (13 − 1)/90 = 2 + 2/15 = 32/15.

# ### Ejercicios propuestos
# 1. Generatriz de 0,125.
# 2. Generatriz de 0,27̅ (27 periódico).
# 3. Generatriz de 0,83̅ (solo el 3 periódico).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1/8
# 2. 3/11
# 3. 5/6
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es la fracción generatriz de 0,6̅ (6 periódico)?
# - A) 3/5
# - B) 6/10
# - C) 2/3
# - D) 1/6
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 6/9 = 2/3.
# 
# </details>

# ## A.16 · Operaciones con decimales
# 
# ### Idea intuitiva
# Con decimales trabajas igual que con dinero: \$3,25 + \$1,50 = \$4,75 (alineas los centavos). Multiplicar por 10 corre la coma un lugar a la derecha: 10 monedas de \$0,25 son \$2,50.
# 
# ### Desarrollo
# **Definición.** Los decimales se operan como enteros, ubicando bien la coma.
# 
# - **Suma y resta:** se alinean las comas.
# - **Multiplicación:** se multiplica sin comas y el resultado lleva tantos decimales como la suma de los de los factores.
# - **División:** se multiplican dividendo y divisor por la misma potencia de $10$ hasta que el divisor sea entero (no cambia el cociente: $\frac ab=\frac{10^k a}{10^k b}$).
# 
# **Ejemplo resuelto.**
# 
# $$\begin{gathered}3{,}25\cdot1{,}4: \\ 325\cdot14=4\,550,\ \text{con }2+1=3\text{ decimales}\Rightarrow 4{,}550 .\end{gathered}$$
# 
# $$7{,}5\div0{,}25=\frac{7{,}5\cdot100}{0{,}25\cdot100}=\frac{750}{25}=30 .$$
# 
# **Regla útil.** Multiplicar por $10^n$ corre la coma $n$ lugares a la derecha; dividir, a la izquierda.
# 

# ### Otro ejemplo
# 
# 3,25 · 1,4 = 4,550 (2 + 1 = 3 decimales).
# 
# $$\displaystyle 7{,}5 \div 0{,}25 = 750 \div 25 = 30$$

# ### Ejercicios propuestos
# 1. Calcula 12,5 − 3,78.
# 2. Calcula 0,25 · 0,04.
# 3. Calcula 4,8 $\div$ 1,6.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 8,72
# 2. 0,01
# 3. 3
# 
# </details>
# 
# ### Problema de autoevaluación
# Calcula 0,36 $\div$ 0,012
# - A) 3
# - B) 30
# - C) 0,3
# - D) 300
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $360 \div 12 = 30$.
# 
# </details>

# ## A.17 · Sistema métrico decimal y conversión de unidades
# 
# ### Idea intuitiva
# El sistema métrico va de 10 en 10, como monedas de 1, 10 y 100 centavos. 1 kilómetro son 1000 metros; 1 metro, 100 centímetros. Para convertir, piensa si la unidad nueva es más pequeña (necesitas más de ellas: multiplicas) o más grande (necesitas menos: divides).
# 
# ### Desarrollo
# **Definición.** El **sistema métrico decimal** usa unidades que se relacionan por potencias de $10$.
# 
# | Magnitud | Unidad base | Factor entre unidades consecutivas |
# |---|---|---|
# | Longitud | metro (m) | $10$ |
# | Masa | gramo (g) | $10$ |
# | Capacidad | litro (L) | $10$ |
# | Superficie | metro cuadrado ($\mathrm{m}^2$) | $10^2=100$ |
# | Volumen | metro cúbico ($\mathrm{m}^3$) | $10^3=1000$ |
# 
# Prefijos: $k=10^3$, $h=10^2$, $da=10$, $d=10^{-1}$, $c=10^{-2}$, $m=10^{-3}$.
# 
# **Equivalencias clave.** $1\,\mathrm{m}^3=1000\,\mathrm{L}$; $1\,\mathrm{dm}^3=1\,\mathrm{L}$; $1\,\mathrm{ha}=10\,000\,\mathrm{m}^2$; $1\,\mathrm t=1000\,\mathrm{kg}$; $1\,\mathrm h=3600\,\mathrm s$.
# 
# **Ejemplo resuelto.** $2{,}4\,\mathrm{m}^2$ a $\mathrm{cm}^2$: $1\,\mathrm m=100\,\mathrm{cm}\Rightarrow 1\,\mathrm m^2=100^2\,\mathrm{cm}^2$, luego $2{,}4\cdot10\,000=24\,000\,\mathrm{cm}^2$ ✓.
# 
# **Método de factores de conversión.** $54\,\frac{\mathrm{km}}{\mathrm h}\cdot\frac{1000\,\mathrm m}{1\,\mathrm{km}}\cdot\frac{1\,\mathrm h}{3600\,\mathrm s}=15\,\frac{\mathrm m}{\mathrm s}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle 1 km = 1000 m$$
# 
# $$\displaystyle 1 m^{2} = 10\,000 cm^{2}$$
# 
# $$\displaystyle 1 m^{3} = 1000 L$$
# 
# $$\displaystyle 1 ha = 10\,000 m^{2}$$
# 
# $$\displaystyle 1 t = 1000 kg$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 3{,}5 km = 3500 m$$
# 
# $$\displaystyle 2{,}4 m^{2} = 24\,000 cm^{2}$$
# 
# $$\displaystyle 0{,}8 m^{3} = 800 L$$

# ### Ejercicios propuestos
# 1. Convierte 4 500 g a kg.
# 2. Convierte 2,5 h a minutos.
# 3. ¿Cuántas hectáreas son $35\,000 m^{2}$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 4,5 kg
# 2. 150 min
# 3. 3,5 ha
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuántos litros caben en un tanque de $2 m \times 1{,}5 m \times 1$ m?
# - A) 3 L
# - B) 300 L
# - C) 3000 L
# - D) 30 000 L
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $V = 3 m^{3} = 3000 L$.
# 
# </details>

# ## A.18 · Razones y proporciones
# 
# ### Idea intuitiva
# Una razón compara dos cantidades. Si en un frutero hay 2 peras por cada 3 manzanas, la razón es 2:3. Si hay 4 peras, habrá 6 manzanas: eso es una proporción (2/3 = 4/6). En toda proporción, al multiplicar en cruz sale lo mismo: $2 \cdot 6 = 3 \cdot 4$.
# 
# ### Desarrollo
# **Definición.** La **razón** de $a$ a $b$ es el cociente $\frac ab$. Una **proporción** es la igualdad de dos razones:
# 
# $$\frac ab=\frac cd\iff ad=bc\qquad(b,d\neq0)$$
# 
# (los términos $a,d$ son los *extremos* y $b,c$ los *medios*; el producto de extremos es igual al de medios).
# 
# **Consecuencias.** Cuarta proporcional: de $\frac ab=\frac cx$ se obtiene $x=\frac{bc}{a}$. Media proporcional: $\frac ax=\frac xb\Rightarrow x^2=ab\Rightarrow x=\sqrt{ab}$.
# 
# **Ejemplo resuelto.** Hallar $x$ en $\frac3x=\frac{12}{20}$: $12x=3\cdot20=60\Rightarrow x=5$. La media proporcional entre $4$ y $9$ es $\sqrt{36}=6$.
# 
# **Propiedad.** Si $\frac ab=\frac cd$, entonces $\frac{a+b}{b}=\frac{c+d}{d}$ (se suma $1$ a ambos lados).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b} = \frac{c}{d} \Leftrightarrow a \cdot d = b \cdot c$$
# 
# $$\displaystyle \text{Cuarta proporcional:}\ x = \frac{bc}{a}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{3}{x} = \frac{12}{20} \Rightarrow 12x = 60 \Rightarrow x = 5$$
# 
# Media proporcional entre 4 y 9: √36 = 6.

# ### Ejercicios propuestos
# 1. Halla la cuarta proporcional de 3, 7 y 12.
# 2. Media proporcional entre 2 y 18.
# 3. Dos números están en razón 3:5 y suman 64. ¿Cuáles son?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 28
# 2. 6
# 3. 24 y 40
# 
# </details>
# 
# ### Problema de autoevaluación
# Halla x en la proporción 5/8 = x/40
# - A) 20
# - B) 25
# - C) 32
# - D) 64
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $8x = 200$ ⇒ $x = 25$.
# 
# </details>

# ## A.19 · Magnitudes proporcionales y reparto proporcional
# 
# ### Idea intuitiva
# Directamente proporcional: más manzanas, más dinero pagas. Inversamente proporcional: más amigos para comerse una torta, menos torta para cada uno. Repartir proporcionalmente es como dividir una ganancia según lo que cada uno puso: quien puso el doble recibe el doble.
# 
# ### Desarrollo
# **Definición.** Dos magnitudes son **directamente proporcionales** si su cociente es constante ($y=kx$), e **inversamente proporcionales** si su producto es constante ($xy=k$).
# 
# **Reparto proporcional.** Para repartir una cantidad $T$ en partes proporcionales a $a_1,\dots,a_n$:
# 
# $$\text{parte}_i=T\cdot\frac{a_i}{a_1+\dots+a_n}.$$
# 
# Reparto *inverso*: se reparte proporcionalmente a $\frac1{a_i}$.
# 
# **Ejemplo resuelto.** Repartir $900$ en partes proporcionales a $2,3,4$. Suma: $9$. Partes: $900\cdot\frac29=200$, $900\cdot\frac39=300$, $900\cdot\frac49=400$. Comprobación: $200+300+400=900$ ✓.
# 
# **Regla de compañía.** Dos socios aportan capitales $C_1,C_2$ durante tiempos $t_1,t_2$: la ganancia se reparte proporcional a $C_1t_1$ y $C_2t_2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Reparto directo:}\ \text{parte } = \text{total} \cdot (\frac{a_{i}}{\sum a})$$
# 
# $$\displaystyle \text{Inverso:}\ \text{repartir proporcional } a \frac{1}{a_{i}}$$
# 

# ### Otro ejemplo
# 
# Repartir 900 en partes proporcionales a 2, 3 y 4: suma 9 → 200, 300 y 400.

# ### Ejercicios propuestos
# 1. Reparte 120 en partes directamente proporcionales a 1, 2 y 3.
# 2. Reparte 260 en partes inversamente proporcionales a 2 y 3 (en proporción 1/2 y 1/3).
# 3. Si 5 cuadernos cuestan \$7,50, ¿cuánto cuestan 8?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 20, 40 y 60
# 2. 156 y 104
# 3. \$12
# 
# </details>
# 
# ### Problema de autoevaluación
# Tres socios aportan \$2000, \$3000 y \$5000 y ganan \$4000. ¿Cuánto recibe el segundo?
# - A) \$800
# - B) \$1000
# - C) \$1200
# - D) \$2000
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $4000 \cdot \frac{3000}{10\,000} = 1200$.
# 
# </details>

# ## A.20 · Regla de tres simple y compuesta
# 
# ### Idea intuitiva
# La regla de tres resuelve problemas con proporciones. Si 3 kg de peras cuestan \$6, ¿cuánto cuestan 5 kg? Cada kg cuesta \$2, entonces 5 kg cuestan \$10. Antes de calcular pregúntate: si una cantidad sube, ¿la otra sube (directa) o baja (inversa)?
# 
# ### Desarrollo
# **Definición.** La **regla de tres** resuelve problemas con magnitudes proporcionales. Si $a$ corresponde a $b$ y $c$ corresponde a $x$: en la **simple directa** $\frac ab=\frac cx\Rightarrow x=\frac{bc}{a}$; en la **simple inversa** el producto se conserva, $a\cdot b=c\cdot x\Rightarrow x=\frac{ab}{c}$.
# 
# **Compuesta.** Se compara cada magnitud con la incógnita: las **directas** entran tal cual y las **inversas** se invierten.
# 
# $$x=\text{(dato conocido)}\cdot\prod(\text{razones directas})\cdot\prod(\text{razones inversas invertidas}).$$
# 
# **Ejemplo resuelto.** $6$ obreros hacen $30\,$m de zanja en $5$ días. ¿Cuántos días necesitan $10$ obreros para $60\,$m?
# 
# - Obreros: más obreros, menos días → inversa: $\frac6{10}$.
# - Metros: más metros, más días → directa: $\frac{60}{30}$.
# 
# $$x=5\cdot\frac6{10}\cdot\frac{60}{30}=5\cdot0{,}6\cdot2=6\ \text{días}.$$
# 
# **Error frecuente.** Tratar como directa una relación inversa (más trabajadores *no* significa más tiempo).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Compuesta:}\ x = \text{valor conocido } \times (\text{razones directas tal cual}) \times (\text{razones inversas invertidas})$$
# 

# ### Otro ejemplo
# 
# 6 obreros hacen 30 m de zanja en 5 días.
# 
# ¿Cuántos días tardan 10 obreros en 60 m? Obreros (inversa): 6/10;
# 
# metros (directa): 60/30.
# 
# x = 5 · 6/10 · 60/30 $= 6$ días.

# ### Ejercicios propuestos
# 1. Un auto a 80 km/h tarda 3 h. ¿Cuánto tarda a 120 km/h?
# 2. 12 obreros terminan una obra en 15 días. ¿Cuántos obreros la terminan en 9 días?
# 3. 4 grifos llenan un tanque en 6 h. ¿Cuánto tardan 3 grifos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2 h
# 2. 20
# 3. 8 h
# 
# </details>
# 
# ### Problema de autoevaluación
# Si 8 máquinas producen 400 piezas en 5 horas, ¿cuántas piezas producen 6 máquinas en 10 horas?
# - A) 300
# - B) 480
# - C) 600
# - D) 750
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 400 · 6/8 · 10/5 $= 400 \cdot 0{,}75 \cdot 2 = 600$.
# 
# </details>

# ## A.21 · Tanto por ciento
# 
# ### Idea intuitiva
# Por ciento significa «de cada 100». El 20% de descuento es pagar \$80 de cada \$100. Para calcular el 15% de un número, multiplícalo por 0,15. Truco: el 10% es correr la coma un lugar (10% de 250 = 25); el 5% es la mitad de eso.
# 
# ### Desarrollo
# **Definición.** El **tanto por ciento** $r\%$ es la razón $\frac r{100}$. Así, $r\%$ de $N$ vale $N\cdot\frac r{100}$.
# 
# **Aumentos y descuentos.**
# 
# $$P_{\text{final}}=P\left(1\pm\frac r{100}\right),\qquad \text{variaciones sucesivas se multiplican: }P(1+r_1)(1+r_2)\cdots$$
# 
# **Ejemplo resuelto.** Una camisa de $\$40$ con $25\%$ de descuento: $40\cdot0{,}75=\$30$. Dos aumentos del $10\%$: $(1{,}10)^2=1{,}21$, es decir $21\%$, no $20\%$.
# 
# **Pregunta inversa.** Si tras un aumento del $15\%$ un producto cuesta $\$57{,}50$, su precio original fue $\frac{57{,}50}{1{,}15}=\$50$.
# 
# **Error frecuente.** Un aumento del $50\%$ seguido de una baja del $50\%$ **no** devuelve el valor original: $1{,}5\cdot0{,}5=0{,}75$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x\% \text{de } N = N \cdot \frac{x}{100}$$
# 
# $$\displaystyle \% = (\frac{\text{parte}}{\text{total}}) \cdot 100$$
# 
# $$\displaystyle \text{Precio final } = P(1 \pm r)$$
# 

# ### Otro ejemplo
# 
# Una camisa de \$40 con 25% de descuento: 40·0,75 = \$30.
# 
# Un aumento de 10% y luego otro de 10% equivalen a 21%, no a 20%.

# ### Ejercicios propuestos
# 1. ¿Qué porcentaje de 80 es 12?
# 2. El 35% de un número es 140. ¿Cuál es el número?
# 3. Con IVA de 15%, un producto cuesta \$57,50. ¿Cuánto costaba sin IVA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 15%
# 2. 400
# 3. \$50
# 
# </details>
# 
# ### Problema de autoevaluación
# Un artículo baja 20% y luego sube 20%. Respecto al precio inicial:
# - A) Queda igual
# - B) Baja 4%
# - C) Sube 4%
# - D) Baja 2%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 0,8·1,2 = 0,96: baja 4%.
# 
# </details>

# ## A.22 · Interés y descuento comercial
# 
# ### Idea intuitiva
# Prestar dinero es como alquilarlo: el interés es el alquiler que pagas. Si prestas \$100 al 10% anual, cada año ganas \$10. El descuento es lo contrario: si alguien te paga antes, te cobra un poquito menos por adelantarse.
# 
# ### Desarrollo
# **Definición.** En el **interés simple**, el capital $C$ gana siempre sobre el capital inicial:
# 
# $$I=C\,r\,t,\qquad M=C+I=C(1+rt).$$
# 
# Aquí $r$ es la tasa por período y $t$ el tiempo expresado en el mismo período.
# 
# **Descuento comercial.** Sobre un documento de valor nominal $N$ que se paga $t$ antes de su vencimiento: $D=N\,r\,t$ y valor efectivo $V=N-D$.
# 
# **Ejemplo resuelto.** $\$5000$ al $8\%$ anual durante $9$ meses: $t=\frac9{12}=0{,}75$ años. $I=5000\cdot0{,}08\cdot0{,}75=\$300$ y $M=\$5300$.
# 
# **Error frecuente.** No convertir el tiempo a las mismas unidades que la tasa (meses con tasa anual).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle I = C \cdot r \cdot t$$
# 
# $$\displaystyle \text{Monto } M = C + I$$
# 
# $$\displaystyle \text{Descuento } D = N \cdot r \cdot t$$
# 
# $$\displaystyle \text{Valor efectivo } = N - D$$
# 

# ### Otro ejemplo
# 
# \$5000 al 8% anual durante 9 meses: I = 5000·0,08·0,75 = \$300.

# ### Ejercicios propuestos
# 1. Interés de \$1200 al 5% anual por 2 años.
# 2. ¿En cuánto tiempo \$800 ganan \$96 al 4% anual?
# 3. Descuento de un pagaré de \$3000 al 10% anual, 4 meses antes.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. \$120
# 2. 3 años
# 3. \$100
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué capital produce \$450 de interés al 6% anual en 3 años?
# - A) \$2000
# - B) \$2500
# - C) \$2700
# - D) \$7500
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. C = 450/(0,06·3) = 450/0,18 $= 2500$.
# 
# </details>

# ## A.23 · Mezclas, aleaciones y promedios
# 
# ### Idea intuitiva
# Si mezclas 2 kg de café de \$4 con 2 kg de café de \$6, la mezcla cuesta \$5 el kg: el promedio, porque pusiste la misma cantidad de cada uno. Si pones más del barato, el precio se acerca más al barato. Eso es un promedio ponderado.
# 
# ### Desarrollo
# **Definición.** El **promedio ponderado** de valores $x_i$ con pesos $w_i$ es
# 
# $$\bar x=\frac{\sum w_ix_i}{\sum w_i}.$$
# 
# Un precio medio de mezcla es un promedio ponderado de precios con las cantidades como pesos. La **ley** de una aleación es $\frac{\text{metal fino}}{\text{peso total}}$ (oro de $24$ quilates es puro; $18$ quilates tiene ley $\frac{18}{24}=0{,}75$).
# 
# **Ejemplo resuelto.** Mezcla de $30$ kg de café a $\$4$ y $20$ kg a $\$6$:
# 
# $$\bar p=\frac{30\cdot4+20\cdot6}{30+20}=\frac{240}{50}=\$4{,}80/\text{kg}.$$
# 
# **Observación.** El promedio siempre queda entre el menor y el mayor de los datos; si no, hay un error.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Precio medio } = \frac{\sum (\text{cantidad} \cdot \text{precio})}{\sum } \text{cantidades}$$
# 
# $$\displaystyle \text{Ley } = \frac{\text{metal fino}}{\text{peso total}}$$
# 

# ### Otro ejemplo
# 
# Se mezclan 30 kg de café de \$4/kg con 20 kg de \$6/kg: precio medio = (120 + 120)/50 = \$4,80/kg.

# ### Ejercicios propuestos
# 1. Promedio de 12, 15, 18 y 15.
# 2. Un anillo de 18 quilates pesa 10 g. ¿Cuánto oro puro tiene?
# 3. ¿Cuántos kg de arroz de \$1,20 se mezclan con 40 kg de \$0,90 para obtener arroz de \$1,00?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 15
# 2. 7,5 g
# 3. 20 kg
# 
# </details>
# 
# ### Problema de autoevaluación
# Un estudiante tiene notas 8 (peso 30%), 6 (30%) y 9 (40%). ¿Cuál es su promedio?
# - A) 7,67
# - B) 7,8
# - C) 8
# - D) 7,5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 0,3·8 + 0,3·6 + 0,4·9 = 2,4 + 1,8 + 3,6 = 7,8.
# 
# </details>

# ## A.24 · Problemas de móviles, tiempo y trabajo
# 
# ### Idea intuitiva
# Dos amigos caminan uno hacia el otro: la distancia que los separa se «come» entre los dos, así que sus velocidades se suman. Si uno persigue al otro, solo se acerca la diferencia de velocidades. Y si dos personas pintan una pared juntas, cada hora avanza la suma de lo que pinta cada uno.
# 
# ### Desarrollo
# **Definición.** En movimiento uniforme $d=v\,t$. Si dos móviles se acercan, sus velocidades se **suman**; si uno persigue al otro, se **restan**.
# 
# $$t_{\text{encuentro}}=\frac d{v_1+v_2},\qquad t_{\text{alcance}}=\frac d{v_1-v_2}.$$
# 
# **Trabajo conjunto.** Si A hace una obra en $a$ horas y B en $b$ horas, sus tasas son $\frac1a$ y $\frac1b$ obras por hora, y juntos:
# 
# $$\frac1t=\frac1a+\frac1b\iff t=\frac{ab}{a+b}.$$
# 
# Un desagüe resta su tasa.
# 
# **Ejemplo resuelto.** Dos autos salen al encuentro desde ciudades separadas $300$ km, a $70$ y $80$ km/h: $t=\frac{300}{70+80}=2$ h. Otro: A llena un tanque en $6$ h y B en $3$ h: $\frac1t=\frac16+\frac13=\frac12$, luego $t=2$ h.
# 
# #### 💬 Conversación de estudio: «Porcentajes y reglas de tres en la vida diaria»
# 
# **Tendero Marcos:** Un televisor cuesta 400 USD y me hacen un descuento del 15 %. ¿Cuánto pago?
# 
# **Cliente Elena:** El descuento es 0,15 × 400 = 60, así que pagas 340.
# 
# **Marcos:** Y si 5 obreros hacen una obra en 12 días, ¿cuántos días tardan 8 obreros?
# 
# **Elena:** Es proporcionalidad inversa: más obreros, menos días. 5 × 12 = 60 y 60 / 8 = 7,5 días.
# 
# **Marcos:** ¿Y si pido un préstamo de 1 000 USD al 6 % anual simple por 2 años?
# 
# **Elena:** Interés = 1 000 × 0,06 × 2 = 120 USD.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Encuentro:}\ t = \frac{d}{v_{1} + v_{2}}$$
# 
# $$\displaystyle \text{Alcance:}\ t = \frac{d}{v_{1} - v_{2}}$$
# 
# $$\displaystyle \text{Juntos:}\ \frac{1}{t} = \frac{1}{a} + \frac{1}{b}$$
# 

# ### Otro ejemplo
# 
# Dos ciudades a 300 km;
# 
# salen dos autos al encuentro a 70 y 80 km/h: t = 300/150 = 2 h.

# ### Ejercicios propuestos
# 1. Un tren a 90 km/h recorre 315 km. ¿Cuánto tarda?
# 2. A pinta una casa en 3 días y B en 6. ¿Juntos?
# 3. Un grifo llena en 2 h y un desagüe vacía en 3 h. Abiertos ambos, ¿cuánto tarda en llenarse?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3,5 h
# 2. 2 días
# 3. 6 h
# 
# </details>
# 
# ### Problema de autoevaluación
# Un grifo llena un tanque en 4 h y otro en 6 h. ¿Cuánto tardan juntos?
# - A) 2 h
# - B) 2,4 h
# - C) 5 h
# - D) 10 h
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1/4 + 1/6 = 5/12 ⇒ t = 12/5 $= 2{,}4 h$.
# 
# </details>

# # Bloque B

# ## B.1 · Preliminares: notación algebraica y valor numérico
# 
# ### Idea intuitiva
# El álgebra usa letras en lugar de números que todavía no conoces, como una caja cerrada con manzanas: x. Si tienes 3 cajas iguales y 2 manzanas sueltas, escribes $3x + 2$. Cuando abres la caja y ves que tiene 5, el «valor numérico» es $3 \cdot 5 + 2 = 17$ manzanas.
# 
# ### Desarrollo
# **Definición.** Una **expresión algebraica** combina números y letras (variables) mediante operaciones. Un **término** tiene *signo*, *coeficiente*, *parte literal* y *grado*; el grado absoluto de un término es la suma de los exponentes de sus letras. El **grado de un polinomio** es el mayor grado entre sus términos.
# 
# **Ejemplo.** En $-5x^3y^2$: signo $-$, coeficiente $5$, parte literal $x^3y^2$, grado $3+2=5$.
# 
# **Valor numérico.** Se obtiene sustituyendo cada letra por un número y operando con la jerarquía de operaciones.
# 
# **Ejemplo resuelto.** Si $a=2$ y $b=-3$, evaluar $3a^2b-ab$:
# 
# $$3(2)^2(-3)-(2)(-3)=3\cdot4\cdot(-3)+6=-36+6=-30 .$$
# 
# **Error frecuente.** Olvidar los paréntesis al sustituir un número negativo: $b^2$ con $b=-3$ vale $(-3)^2=9$, no $-9$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Grado absoluto de } 5x^{3}y^{2} = 3 + 2 = 5$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \text{Si } a = 2, b = - 3: 3a^{2}b - ab = 3 \cdot 4 \cdot (- 3) - 2 \cdot (- 3) = - 36 + 6 = - 30$$

# ### Ejercicios propuestos
# 1. Valor de $2a^{3} - 3a + 1$ para a $= - 2$.
# 2. Grado absoluto de $- 7a^{2}b^{3}c$.
# 3. Valor de (m + n)/(m − n) para $m = 6, n = 2$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. −9
# 2. 6
# 3. 2
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el valor numérico de $x^{2} - 2xy + y^{2}$ para $x = 5$, y = 2?
# - A) 9
# - B) 29
# - C) 49
# - D) 21
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $25 - 20 + 4 = 9$ (también es (x − y)² = 3² = 9).
# 
# </details>

# ## B.2 · Suma y resta de polinomios
# 
# ### Idea intuitiva
# Solo puedes sumar cosas iguales: 3 peras + 2 peras $= 5$ peras, pero 3 peras + 2 manzanas se queda así. En álgebra pasa lo mismo: $3x + 2x = 5x$, pero $3x + 2y$ no se puede juntar. Restar es sumar lo contrario: te quitan peras.
# 
# ### Desarrollo
# **Definición.** Dos términos son **semejantes** si tienen la misma parte literal; solo estos pueden sumarse, sumando sus coeficientes: $ax^n+bx^n=(a+b)x^n$.
# 
# **Resta.** $A-B=A+(-B)$: se cambia el signo de **todos** los términos del sustraendo.
# 
# **Ejemplo resuelto.**
# 
# $$\begin{aligned}
# (3x^2-5x+2)-(x^2+2x-7)&=3x^2-5x+2-x^2-2x+7\\
# &=(3-1)x^2+(-5-2)x+(2+7)\\
# &=2x^2-7x+9 .
# \end{aligned}$$
# 
# **Error frecuente.** Restar solo el primer término del paréntesis: $-(x^2+2x-7)$ cambia el signo de los tres.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle (A) - (B) = A + (- B)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (3x^{2} - 5x + 2) - (x^{2} + 2x - 7) = 3x^{2} - 5x + 2 - x^{2} - 2x + 7 = 2x^{2} - 7x + 9$$

# ### Ejercicios propuestos
# 1. Suma $5x^{2} - 3x + 1$ con $- 2x^{2} + 4x - 6$.
# 2. De 8m − 3n resta $- 2m + 5n$.
# 3. Simplifica (a + b) − (a − b) + (−a + b).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $3x^{2} + x - 5$
# 2. $10m - 8n$
# 3. $- a + 3b$
# 
# </details>
# 
# ### Problema de autoevaluación
# Resta $4a - 3b$ de $7a + b$
# - A) $3a - 2b$
# - B) $3a + 4b$
# - C) $11a - 2b$
# - D) $3a - 4b$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. (7a + b) − (4a − 3b) = 3a + 4b.
# 
# </details>

# ## B.3 · Signos de agrupación
# 
# ### Idea intuitiva
# Un signo menos delante de un paréntesis es como alguien que voltea todo lo que hay dentro: lo positivo se vuelve negativo y lo negativo positivo. Abre los paréntesis de adentro hacia afuera, como cajas una dentro de otra.
# 
# ### Desarrollo
# **Regla.** Un signo de agrupación precedido de $+$ se suprime sin cambiar nada; precedido de $-$, cambia el signo de cada término de su interior:
# 
# $$+(a-b)=a-b,\qquad -(a-b)=-a+b .$$
# 
# Se suprimen **de adentro hacia afuera**.
# 
# **Ejemplo resuelto.**
# 
# $$\begin{aligned}
# 2x-[3y-(x-y)]&=2x-[3y-x+y]\\
# &=2x-[4y-x]\\
# &=2x-4y+x=3x-4y .
# \end{aligned}$$
# 
# **Justificación.** El signo $-$ delante de un paréntesis equivale a multiplicar por $-1$ y aplicar la propiedad distributiva.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle + (a - b) = a - b$$
# 
# $$\displaystyle - (a - b) = - a + b$$
# 

# ### Otro ejemplo
# 
# 2x − [3y − (x − y)] = 2x − [3y − x + y] = 2x − 3y + x − y = 3x − 4y.

# ### Ejercicios propuestos
# 1. Simplifica $3m - (2m - n) + (m - 3n)$.
# 2. Simplifica $x - [2x + (x - 1)]$.
# 3. Simplifica −[a − (b − c)].
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $2m - 2n$
# 2. $- 2x + 1$
# 3. −a + b − c
# 
# </details>
# 
# ### Problema de autoevaluación
# Simplifica a $- \{2a - [3a - (4a - 5)]\}$
# - A) $2a - 5$
# - B) $- 2a + 5$
# - C) $2a + 5$
# - D) −5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $3a - (4a - 5) = - a + 5; 2a - (- a + 5) = 3a - 5$; a $- (3a - 5) = - 2a + 5$.
# 
# </details>

# ## B.4 · Multiplicación algebraica
# 
# ### Idea intuitiva
# Multiplicar en álgebra es repartir: si tienes 2 bolsas y en cada una hay (3 peras + 1 manzana), en total tienes 6 peras + 2 manzanas. Cuando multiplicas letras iguales sumas sus exponentes: $x \cdot x = x^{2}$, como contar los lados de un cuadrado.
# 
# ### Desarrollo
# **Definición.** La multiplicación de polinomios se basa en la **propiedad distributiva** y la ley de exponentes $a^m\cdot a^n=a^{m+n}$ (y la ley de signos: $(+)(+)=+$, $(-)(-)=+$, $(+)(-)=-$).
# 
# $$(a+b)(c+d)=ac+ad+bc+bd .$$
# 
# **Ejemplo resuelto.**
# 
# $$\begin{aligned}
# (2x-3)(x^2+x-4)&=2x^3+2x^2-8x-3x^2-3x+12\\
# &=2x^3-x^2-11x+12 .
# \end{aligned}$$
# 
# **Observación.** El grado del producto es la suma de los grados de los factores ($1+2=3$), y es una forma rápida de detectar errores.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{m} \cdot a^{n} = a^{m+n}$$
# 
# $$\displaystyle (a + b)(c + d) = ac + ad + bc + bd$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (2x - 3)(x^{2} + x - 4) = 2x^{3} + 2x^{2} - 8x - 3x^{2} - 3x + 12 = 2x^{3} - x^{2} - 11x + 12$$

# ### Ejercicios propuestos
# 1. Multiplica $2x(3x^{2} - 5x + 1)$.
# 2. Multiplica (a $+ 2)(a^{2} - 2a + 4)$).
# 3. Multiplica (x − 1)(x $+ 1)(x^{2} + 1)$).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $6x^{3} - 10x^{2} + 2x$
# 2. $a^{3} + 8$
# 3. $x^{4} - 1$
# 
# </details>
# 
# ### Problema de autoevaluación
# Multiplica $(- 3a^{2}b)(4ab^{3})$
# - A) $- 12a^{3}b^{4}$
# - B) $12a^{3}b^{4}$
# - C) $- 12a^{2}b^{3}$
# - D) $a^{3}b^{4}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $- 3 \cdot 4 = - 12; a^{2} \cdot a = a^{3}; b \cdot b^{3} = b^{4}$.
# 
# </details>

# ## B.5 · División algebraica
# 
# ### Idea intuitiva
# Dividir polinomios es como repartir una canasta grande en grupos iguales. Preguntas: ¿cuántas veces cabe el divisor? Restas lo que ya repartiste y sigues con lo que sobra, igual que la división larga de la escuela.
# 
# ### Desarrollo
# **Teorema (algoritmo de la división).** Dados polinomios $D(x)$ y $d(x)\neq0$, existen únicos $q(x)$ (cociente) y $r(x)$ (residuo) tales que
# 
# $$D(x)=d(x)\,q(x)+r(x),\qquad \operatorname{gr}r<\operatorname{gr}d\ \text{ o } r=0 .$$
# 
# **Método (división larga).** Se ordenan ambos polinomios en potencias descendentes; se divide el primer término del dividendo entre el del divisor; se multiplica el resultado por el divisor y se resta; se repite con lo que queda.
# 
# **Ejemplo resuelto.** $(x^2+5x+6)\div(x+2)$:
# 
# 1. $x^2\div x=x$; $x(x+2)=x^2+2x$; resta: $3x+6$.
# 2. $3x\div x=3$; $3(x+2)=3x+6$; resta: $0$.
# 
# Cociente $x+3$, residuo $0$. Comprobación: $(x+2)(x+3)=x^2+5x+6$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{m} \div a^{n} = a^{m-n}$$
# 
# $$\displaystyle \text{Dividendo } = \text{divisor} \cdot \text{cociente } + \text{residuo}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (x^{2} + 5x + 6) \div (x + 2): x^{2} \div x = x$$
# 
# $$\displaystyle x(x + 2) = x^{2} + 2x$$
# 
# resta: 3x + 6;
# 
# $$\displaystyle 3x \div x = 3$$
# 
# $$\displaystyle 3(x + 2) = 3x + 6$$
# 
# residuo 0.
# 
# Cociente $x + 3$.

# ### Ejercicios propuestos
# 1. Divide $(6a^{3} - 9a^{2} + 3a) \div 3a$.
# 2. Divide $(x^{2} - x - 12) \div (x - 4)$.
# 3. Divide $(x^{3} - 8) \div (x - 2)$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $2a^{2} - 3a + 1$
# 2. $x + 3$
# 3. $x^{2} + 2x + 4$
# 
# </details>
# 
# ### Problema de autoevaluación
# Divide $12x^{4}y^{3}$ entre $- 4x^{2}y$
# - A) $- 3x^{2}y^{2}$
# - B) $3x^{2}y^{2}$
# - C) $- 3x^{6}y^{4}$
# - D) $- 8x^{2}y^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 12/(−4) $= - 3; x^{4-2} = x^{2}; y^{3-1} = y^{2}$.
# 
# </details>

# ## B.6 · Productos notables
# 
# ### Idea intuitiva
# Son multiplicaciones que salen siempre igual, por eso conviene memorizarlas. (a + b)² es el área de un cuadrado de lado a + b: tiene un cuadrado grande $(a^{2})$, uno pequeño $(b^{2})$ y dos rectángulos (ab). Por eso es $a^{2} + 2ab + b^{2}$, no solo $a^{2} + b^{2}$.
# 
# ### Desarrollo
# **Definición.** Los **productos notables** son multiplicaciones cuyo resultado se escribe por inspección:
# 
# $$\begin{aligned}
# (a\pm b)^2&=a^2\pm2ab+b^2,\\
# (a+b)(a-b)&=a^2-b^2,\\
# (a\pm b)^3&=a^3\pm3a^2b+3ab^2\pm b^3,\\
# (x+a)(x+b)&=x^2+(a+b)x+ab .
# \end{aligned}$$
# 
# **Demostración (cuadrado del binomio).** $(a+b)^2=(a+b)(a+b)=a^2+ab+ba+b^2=a^2+2ab+b^2$. Geométricamente, un cuadrado de lado $a+b$ se descompone en un cuadrado $a^2$, un cuadrado $b^2$ y dos rectángulos $ab$.
# 
# **Ejemplo resuelto.**
# 
# $$(3x-2y)^2=9x^2-12xy+4y^2,\qquad (x+5)(x-3)=x^2+2x-15,\qquad (a+2)^3=a^3+6a^2+12a+8 .$$
# 
# **Error frecuente.** $(a+b)^2\neq a^2+b^2$: falta el término $2ab$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(a \pm b\right)^{2} = a^{2} \pm 2ab + b^{2}$$
# 
# $$\displaystyle (a + b)(a - b) = a^{2} - b^{2}$$
# 
# $$\displaystyle \left(a \pm b\right)^{3} = a^{3} \pm 3a^{2}b + 3ab^{2} \pm b^{3}$$
# 
# $$\displaystyle (x + a)(x + b) = x^{2} + (a + b)x + ab$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \left(3x - 2y\right)^{2} = 9x^{2} - 12xy + 4y^{2}$$
# 
# $$\displaystyle (x + 5)(x - 3) = x^{2} + 2x - 15$$
# 
# $$\displaystyle \left(a + 2\right)^{3} = a^{3} + 6a^{2} + 12a + 8$$

# ### Ejercicios propuestos
# 1. Desarrolla (5m + 1)².
# 2. Desarrolla (x − 7)(x + 4).
# 3. Desarrolla (x − 1)³.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $25m^{2} + 10m + 1$
# 2. $x^{2} - 3x - 28$
# 3. $x^{3} - 3x^{2} + 3x - 1$
# 
# </details>
# 
# ### Problema de autoevaluación
# Desarrolla (2a + 3)(2a − 3)
# - A) $4a^{2} - 9$
# - B) $4a^{2} + 9$
# - C) $4a^{2} - 12a - 9$
# - D) $2a^{2} - 9$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Suma por diferencia: $\left(2a\right)^{2} - 3^{2} = 4a^{2} - 9$.
# 
# </details>

# ## B.7 · Cocientes notables
# 
# ### Idea intuitiva
# Son divisiones que siempre son exactas y tienen un resultado conocido. Si sabes que (a + b)(a − b) = a² − b², entonces al dividir $a^{2} - b^{2}$ entre a − b te queda a + b. Es el producto notable leído al revés.
# 
# ### Desarrollo
# **Definición.** Un **cociente notable** es una división exacta de forma conocida:
# 
# $$\begin{gathered}\frac{a^2-b^2}{a-b}=a+b,\qquad \frac{a^3+b^3}{a+b}=a^2-ab+b^2 \\ \frac{a^3-b^3}{a-b}=a^2+ab+b^2 .\end{gathered}$$
# 
# En general, $\dfrac{a^n-b^n}{a-b}=a^{n-1}+a^{n-2}b+\dots+b^{n-1}$ siempre es exacto.
# 
# **Ejemplo resuelto.**
# 
# $$\frac{x^3-27}{x-3}=\frac{x^3-3^3}{x-3}=x^2+3x+9,\qquad \frac{16-y^2}{4+y}=\frac{(4+y)(4-y)}{4+y}=4-y .$$
# 
# **Observación.** Son los productos notables leídos al revés; por eso sirven para factorizar y simplificar.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a^{2} - b^{2}}{a - b} = a + b$$
# 
# $$\displaystyle \frac{a^{3} + b^{3}}{a + b} = a^{2} - ab + b^{2}$$
# 
# $$\displaystyle \frac{a^{3} - b^{3}}{a - b} = a^{2} + ab + b^{2}$$
# 
# $$\displaystyle \frac{a^{n} - b^{n}}{a - b} \text{es exacto siempre}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{x^{3} - 27}{x - 3} = x^{2} + 3x + 9$$
# 
# $$\displaystyle \frac{16 - y^{2}}{4 + y} = 4 - y$$

# ### Ejercicios propuestos
# 1. Calcula (x² − 25)/(x + 5).
# 2. Calcula (m³ − 1)/(m − 1).
# 3. Calcula $\frac{x^{4} - y^{4}}{x - y}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x - 5$
# 2. $m^{2} + m + 1$
# 3. $x^{3} + x^{2}y + xy^{2} + y^{3}$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el cociente de (8a³ + 1)/(2a + 1)?
# - A) $4a^{2} - 2a + 1$
# - B) $4a^{2} + 2a + 1$
# - C) $4a^{2} + 1$
# - D) 2a² − a + 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\left(2a\right)^{3} + 1^{3}$ entre (2a + 1) = (2a)² − 2a + 1.
# 
# </details>

# ## B.8 · Teorema del residuo y división sintética
# 
# ### Idea intuitiva
# Para saber cuánto sobra al dividir un polinomio entre (x $- 2$), no hace falta dividir: reemplaza x por 2 y lo que salga es el residuo. Si sale 0, la división es exacta: como comprobar si 12 manzanas se reparten exactas entre 3 personas.
# 
# ### Desarrollo
# **Teorema del residuo.** El residuo de dividir $P(x)$ entre $(x-a)$ es $P(a)$.
# 
# **Teorema del factor.** $(x-a)$ es factor de $P(x)\iff P(a)=0$.
# 
# **Demostración.** Por el algoritmo de la división, $P(x)=(x-a)q(x)+r$ con $r$ constante. Al evaluar en $x=a$ resulta $P(a)=r$.
# 
# **División sintética (Ruffini).** Se usa solo con los coeficientes y la raíz $a$: se baja el primer coeficiente y cada coeficiente siguiente se suma con el producto de $a$ por el anterior.
# 
# **Ejemplo resuelto.** $P(x)=x^3-4x^2+x+6$ entre $(x-2)$: $P(2)=8-16+2+6=0$, luego $(x-2)$ es factor. Por Ruffini con $a=2$ y coeficientes $1,-4,1,6$: $1;\ -2;\ -3;\ 0$, el cociente es $x^2-2x-3=(x-3)(x+1)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle R = P(a)$$
# - Para (x + a), evaluar P(−a)
# 

# ### Otro ejemplo
# 
# P(x) = x³ − 4x² + x + 6 entre (x − 2): P(2) = 8 − 16 + 2 + 6 = 0 → (x − 2) es factor.

# ### Ejercicios propuestos
# 1. Residuo de $(2x^{3} + x - 5) \div (x - 2)$.
# 2. ¿Es (x $+ 1$) factor de x³ + 1?
# 3. Divide por Ruffini $(x^{3} - 6x^{2} + 11x - 6) \div (x - 1)$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 13
# 2. Sí, $P(- 1) = 0$
# 3. $x^{2} - 5x + 6$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el residuo de (x⁴ − 3x² + 2) ÷ (x − 1)?
# - A) 0
# - B) 1
# - C) 2
# - D) −1
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $P(1) = 1 - 3 + 2 = 0$.
# 
# </details>

# ## B.9 · Ecuaciones enteras de primer grado
# 
# ### Idea intuitiva
# Una ecuación es una balanza en equilibrio. Lo que hagas a un lado debes hacerlo al otro para que no se incline. Si 2x + 3 = 11, quitas 3 de ambos lados (2x $= 8$) y luego partes ambos lados en $2 (x = 4)$.
# 
# ### Desarrollo
# **Definición.** Una **ecuación** es una igualdad que se cumple solo para ciertos valores de la incógnita. Es de **primer grado** si puede escribirse $ax+b=0$ con $a\neq0$, y tiene la solución única $x=-\frac ba$.
# 
# **Principio de equivalencia.** Una ecuación no cambia si se suma, resta, multiplica o divide ambos lados por una misma cantidad (no nula). La «transposición» es solo una abreviatura de esto.
# 
# **Ejemplo resuelto.**
# 
# $$\begin{aligned}
# 5x-(3x-4)&=2(x+1)+x\\
# 5x-3x+4&=2x+2+x\\
# 2x+4&=3x+2\\
# 2&=x .
# \end{aligned}$$
# 
# **Verificación.** Izquierda: $10-2=8$; derecha: $2\cdot3+2=8$ ✓.
# 

# ### Otro ejemplo
# 
# $$\displaystyle 5x - (3x - 4) = 2(x + 1) + x \Rightarrow 5x - 3x + 4 = 2x + 2 + x \Rightarrow 2x + 4 = 3x + 2 \Rightarrow x = 2$$
# 
# Verifica: 10 − 2 = 8 y 6 + 2 = 8 ✓.

# ### Ejercicios propuestos
# 1. Resuelve $7x - 5 = 4x + 10$.
# 2. Resuelve 2(x − 3) − (x + 1) = 0.
# 3. Resuelve $8 - [3x - (x - 2)] = 2x$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x = 5$
# 2. $x = 7$
# 3. x = 3/2
# 
# </details>
# 
# ### Problema de autoevaluación
# Resuelve 3(2x − 1) − 2(x + 4) = 9
# - A) $x = 2$
# - B) $x = 5$
# - C) $x = 4$
# - D) x = 20/4
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $6x - 3 - 2x - 8 = 9$ ⇒ $4x = 20$ ⇒ $x = 5$.
# 
# </details>

# ## B.10 · Problemas sobre ecuaciones de primer grado
# 
# ### Idea intuitiva
# Traducir un problema es como poner subtítulos: «el doble de un número» es 2x; «tres años más» es + 3; «es igual» es =. Primero escribe qué es x, luego arma la balanza y resuélvela.
# 
# ### Desarrollo
# **Método.** (1) Leer y decidir qué representa $x$; (2) traducir cada frase a una ecuación; (3) resolver; (4) verificar con el enunciado.
# 
# **Plantillas habituales.** Consecutivos: $x,\ x+1,\ x+2$. Pares o impares consecutivos: $x,\ x+2,\ x+4$. Edades: a todos se les suma el mismo número de años. Dinero: $\text{valor}\times\text{cantidad}$.
# 
# **Ejemplo resuelto.** Tres números consecutivos suman $96$:
# 
# $$x+(x+1)+(x+2)=96\Rightarrow 3x+3=96\Rightarrow x=31 ,$$
# 
# los números son $31,\ 32,\ 33$. Comprobación: $31+32+33=96$ ✓.
# 
# **Error frecuente.** Plantear una ecuación sin haber definido qué es $x$.
# 
# ### Resultados y fórmulas
# 
# - Consecutivos: x, x + 1
# $$\displaystyle \frac{\text{Pares}}{\text{impares consecutivos}}: x, x + 2$$
# 

# ### Otro ejemplo
# 
# Tres números consecutivos suman 96: x + x + 1 + x + 2 = 96 ⇒ 3x = 93 ⇒ 31, 32, 33.

# ### Ejercicios propuestos
# 1. La suma de dos números es 56 y su diferencia 14. ¿Cuáles son?
# 2. Tres pares consecutivos suman 78. ¿Cuáles son?
# 3. Tengo \$3,60 en monedas de 10 y 25 centavos, 18 monedas en total. ¿Cuántas de 25?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 35 y 21
# 2. 24, 26 y 28
# 3. 12
# 
# </details>
# 
# ### Problema de autoevaluación
# La edad de A es el triple de la de B y dentro de 10 años será el doble. ¿Qué edad tiene B?
# - A) 5
# - B) 10
# - C) 15
# - D) 20
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 3x + 10 = 2(x + 10) ⇒ $x = 10$.
# 
# </details>

# ## B.11 · Factorización I: factor común y agrupación
# 
# ### Idea intuitiva
# Factorizar es lo contrario de multiplicar: deshacer el paquete. Si en $6x + 9$ los dos términos tienen un 3 escondido, lo sacas: 3(2x + 3), como sacar el ingrediente que se repite en dos recetas. En la agrupación, juntas de a dos para encontrar algo en común.
# 
# ### Desarrollo
# **Definición.** **Factorizar** es escribir una expresión como producto de factores de menor grado. Es lo inverso de multiplicar.
# 
# **Caso 1 (factor común).** $ab+ac=a(b+c)$: se extrae el $\operatorname{MCD}$ de los coeficientes y las letras comunes con su **menor** exponente.
# 
# **Caso 2 (agrupación).** $ax+bx+ay+by=x(a+b)+y(a+b)=(a+b)(x+y)$.
# 
# **Ejemplo resuelto.**
# 
# $$12x^3y-18x^2y^2=6x^2y\,(2x-3y),\qquad am-bm+an-bn=(a-b)(m+n).$$
# 
# **Comprobación.** Siempre se puede verificar multiplicando los factores obtenidos.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle ab + ac = a(b + c)$$
# 
# $$\displaystyle ax + bx + ay + by = x(a + b) + y(a + b) = (a + b)(x + y)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 12x^{3}y - 18x^{2}y^{2} = 6x^{2}y(2x - 3y)$$
# 
# $$\displaystyle am - bm + an - bn = m(a - b) + n(a - b) = (a - b)(m + n)$$

# ### Ejercicios propuestos
# 1. Factoriza $15a^{4} - 10a^{2} + 5a$.
# 2. Factoriza ax − ay + bx − by.
# 3. Factoriza $2x^{2} - 6x + xy - 3y$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $5a(3a^{3} - 2a + 1)$
# 2. (x − y)(a + b)
# 3. (x − 3)(2x + y)
# 
# </details>
# 
# ### Problema de autoevaluación
# Factoriza 3x(a − b) + 2y(a − b)
# - A) (a − b)(3x + 2y)
# - B) (3x + 2y)(a + b)
# - C) 6xy(a − b)
# - D) (a − b)²
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El factor común es (a − b).
# 
# </details>

# ## B.12 · Factorización II: trinomio cuadrado perfecto y diferencia de cuadrados
# 
# ### Idea intuitiva
# Un trinomio cuadrado perfecto es un cuadrado armado (como el dibujo de (a + b)²); lo reconoces porque los extremos son cuadrados y el medio es el doble de sus raíces. La diferencia de cuadrados es un cuadrado grande al que le quitaron uno pequeño: siempre se factoriza como (a + b)(a − b).
# 
# ### Desarrollo
# **Definición.** Un **trinomio cuadrado perfecto** cumple $a^2\pm2ab+b^2=(a\pm b)^2$; una **diferencia de cuadrados** cumple $a^2-b^2=(a+b)(a-b)$.
# 
# **Criterio del trinomio.** Dos términos son cuadrados perfectos y el otro es el **doble producto** de sus raíces.
# 
# **Ejemplo resuelto.**
# 
# $$9x^2-30x+25=(3x-5)^2\ \ (\text{pues }2\cdot3x\cdot5=30x),$$
# 
# $$49m^2-16n^4=(7m+4n^2)(7m-4n^2),\qquad x^4-81=(x^2+9)(x+3)(x-3).$$
# 
# **Observación.** La suma de cuadrados $a^2+b^2$ **no** se factoriza con números reales.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{2} \pm 2ab + b^{2} = \left(a \pm b\right)^{2}$$
# 
# $$\displaystyle a^{2} - b^{2} = (a + b)(a - b)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 9x^{2} - 30x + 25 = \left(3x - 5\right)^{2}$$
# 
# $$\displaystyle 49m^{2} - 16n^{4} = (7m + 4n^{2})(7m - 4n^{2})$$
# 
# $$\displaystyle x^{4} - 81 = (x^{2} + 9)(x + 3)(x - 3)$$

# ### Ejercicios propuestos
# 1. Factoriza $x^{2} - 14x + 49$.
# 2. Factoriza $1 - 25y^{2}$.
# 3. Factoriza (a + b)² − c².
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. (x − 7)²
# 2. (1 + 5y)(1 − 5y)
# 3. (a + b + c)(a + b − c)
# 
# </details>
# 
# ### Problema de autoevaluación
# Factoriza $4a^{2} + 12ab + 9b^{2}$
# - A) (2a + 3b)²
# - B) (4a + 9b)²
# - C) (2a + 3b)(2a − 3b)
# - D) (a + 3b)²
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\sqrt{4a^{2}} = 2a, \sqrt{9b^{2}} = 3b$ y $2 \cdot 2a \cdot 3b = 12ab$.
# 
# </details>

# ## B.13 · Factorización III: trinomio cuadrado perfecto por adición y sustracción
# 
# ### Idea intuitiva
# Cuando a un trinomio le falta un poco para ser cuadrado perfecto, le «prestas» lo que le falta y luego lo devuelves restándolo. Es como completar una docena de huevos con uno prestado: ahora puedes usar la caja completa y después descuentas el huevo.
# 
# ### Desarrollo
# **Idea.** Cuando un trinomio $x^4+bx^2y^2+y^4$ no es cuadrado perfecto, se **suma y resta** el término que falta para completar un cuadrado y luego se aplica diferencia de cuadrados:
# 
# $$a^4+a^2b^2+b^4=(a^2+b^2)^2-a^2b^2=(a^2+ab+b^2)(a^2-ab+b^2).$$
# 
# **Ejemplo resuelto.** $x^4+x^2y^2+y^4$:
# 
# $$\begin{aligned}
# &=(x^4+2x^2y^2+y^4)-x^2y^2\\
# &=(x^2+y^2)^2-(xy)^2\\
# &=(x^2+xy+y^2)(x^2-xy+y^2).
# \end{aligned}$$
# 
# **Caso especial (Sophie Germain).** $a^4+4b^4=(a^2+2ab+2b^2)(a^2-2ab+2b^2)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{4} + a^{2}b^{2} + b^{4} = \left(a^{2} + b^{2}\right)^{2} - a^{2}b^{2} = (a^{2} + ab + b^{2})(a^{2} - ab + b^{2})$$
# 

# ### Otro ejemplo
# 
# x⁴ + x²y² + y⁴: se suma y resta x²y²: (x⁴ + 2x²y² + y⁴) − x²y² = (x² + y²)² − (xy)² = (x² + xy + y²)(x² − xy + y²).

# ### Ejercicios propuestos
# 1. Factoriza $x^{4} + 4$.
# 2. Factoriza $a^{4} + a^{2} + 1$.
# 3. Factoriza $4x^{4} + 3x^{2}y^{2} + y^{4}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $(x^{2} + 2x + 2)(x^{2} - 2x + 2)$
# 2. (a² + a + 1)(a² − a + 1)
# 3. $(2x^{2} + xy + y^{2})(2x^{2} - xy + y^{2})$
# 
# </details>
# 
# ### Problema de autoevaluación
# Al factorizar $x^{4} + 4$ por adición y sustracción, ¿qué término se suma y se resta?
# - A) $2x^{2}$
# - B) $4x^{2}$
# - C) $x^{2}$
# - D) $8x^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $x^{4} + 4x^{2} + 4 - 4x^{2} = \left(x^{2} + 2\right)^{2} - \left(2x\right)^{2}$.
# 
# </details>

# ## B.14 · Factorización IV: trinomios x² + bx + c y ax² + bx + c
# 
# ### Idea intuitiva
# Para $x^{2} + 5x + 6$ buscas dos números que multiplicados den 6 y sumados den 5: el 2 y el 3. Es como un acertijo: «¿qué dos números multiplican 6 y suman 5?». Entonces x² + 5x + 6 = (x + 2)(x + 3).
# 
# ### Desarrollo
# **Caso $x^2+bx+c$.** Se buscan $m,n$ con $m\cdot n=c$ y $m+n=b$; entonces $x^2+bx+c=(x+m)(x+n)$.
# 
# **Caso $ax^2+bx+c$.** Se buscan $m,n$ con $m\cdot n=ac$ y $m+n=b$; luego $ax^2+bx+c=\dfrac{(ax+m)(ax+n)}{a}$.
# 
# **Ejemplo resuelto 1.** $x^2-2x-15$: los números $-5$ y $3$ cumplen $(-5)(3)=-15$ y $-5+3=-2$, así que $=(x-5)(x+3)$.
# 
# **Ejemplo resuelto 2.** $6x^2-7x-3$: $ac=-18$; $m=-9$, $n=2$ ($-9+2=-7$). Entonces $\dfrac{(6x-9)(6x+2)}{6}=(2x-3)(3x+1)$ (se divide cada factor entre su factor común, $3$ y $2$).
# 
# **Comprobación.** $(2x-3)(3x+1)=6x^2+2x-9x-3=6x^2-7x-3$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x^{2} + bx + c = (x + m)(x + n), m \cdot n = c, m + n = b$$
# 
# $$\displaystyle ax^{2} + bx + c = \frac{(ax + m)(ax + n)}{a} \text{con } m \cdot n = ac, m + n = b$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle x^{2} - 2x - 15: - 5 \text{y } 3 \to (x - 5)(x + 3)$$
# 
# 6x² − 7x − 3: ac = −18, números −9 y 2 → (6x − 9)(6x + 2)/6 = (2x − 3)(3x + 1).

# ### Ejercicios propuestos
# 1. Factoriza $x^{2} + 9x + 20$.
# 2. Factoriza a² − a − 42.
# 3. Factoriza $3x^{2} - 10x + 8$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. (x + 4)(x + 5)
# 2. (a − 7)(a + 6)
# 3. (3x − 4)(x − 2)
# 
# </details>
# 
# ### Problema de autoevaluación
# Factoriza $2x^{2} + 7x + 3$
# - A) (2x + 1)(x + 3)
# - B) (2x + 3)(x + 1)
# - C) (x + 1)(x + 3)
# - D) (2x + 7)(x + 3)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. (2x + 1)(x + 3) = 2x² + 6x + x + 3 = 2x² + 7x + 3.
# 
# </details>

# ## B.15 · Factorización V: cubos, suma y diferencia de cubos y Ruffini
# 
# ### Idea intuitiva
# La suma o diferencia de cubos tiene su propia receta, como el cuadrado pero con cubos (cajas de 3 dimensiones). Cuando nada funciona, prueba números: si al reemplazar $x = 1$ el polinomio da 0, entonces (x $- 1$) es uno de sus factores, y Ruffini te da el resto.
# 
# ### Desarrollo
# **Fórmulas.**
# 
# $$a^3\pm3a^2b+3ab^2\pm b^3=(a\pm b)^3,\qquad a^3+b^3=(a+b)(a^2-ab+b^2),\qquad a^3-b^3=(a-b)(a^2+ab+b^2).$$
# 
# Para potencias impares: $a^5+b^5=(a+b)(a^4-a^3b+a^2b^2-ab^3+b^4)$.
# 
# **Método de evaluación.** Para un polinomio $P$ de grado mayor, las raíces enteras son divisores del término independiente (teorema de las raíces racionales). Se prueba $P(a)=0$ y se divide por Ruffini.
# 
# **Ejemplo resuelto.** $8x^3-27=(2x)^3-3^3=(2x-3)(4x^2+6x+9)$. Y $x^3-6x^2+11x-6$: $P(1)=0$, $P(2)=0$, $P(3)=0$, luego $=(x-1)(x-2)(x-3)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{3} + b^{3} = (a + b)(a^{2} - ab + b^{2})$$
# 
# $$\displaystyle a^{3} - b^{3} = (a - b)(a^{2} + ab + b^{2})$$
# 
# $$\displaystyle a^{5} + b^{5} = (a + b)(a^{4} - a^{3}b + a^{2}b^{2} - ab^{3} + b^{4})$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 8x^{3} - 27 = (2x - 3)(4x^{2} + 6x + 9)$$
# 
# x³ − 6x² + 11x − 6: probando x = 1, 2, 3 → (x − 1)(x − 2)(x − 3).

# ### Ejercicios propuestos
# 1. Factoriza $x^{3} + 64$.
# 2. Factoriza $a^{3} - 3a^{2} + 3a - 1$.
# 3. Factoriza $x^{3} + 2x^{2} - x - 2$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. (x $+ 4)(x^{2} - 4x + 16)$)
# 2. (a − 1)³
# 3. (x − 1)(x + 1)(x + 2)
# 
# </details>
# 
# ### Problema de autoevaluación
# Factoriza $27a^{3} + 1$
# - A) (3a $+ 1)(9a^{2} - 3a + 1)$)
# - B) (3a + 1)³
# - C) (3a $- 1)(9a^{2} + 3a + 1)$)
# - D) (27a $+ 1)(a^{2} + 1)$)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Suma de cubos con 3a y 1.
# 
# </details>

# ## B.16 · Combinación de casos y estrategia de factorización
# 
# ### Idea intuitiva
# Factorizar completamente es como desarmar un juguete hasta la última pieza. Siempre empieza sacando lo común; luego mira cuántos términos quedan y elige el caso. Revisa al final si algún pedazo se puede desarmar más.
# 
# ### Desarrollo
# **Estrategia.** (1) Extraer factor común si existe. (2) Contar términos: dos $\to$ diferencia de cuadrados o suma/diferencia de cubos; tres $\to$ trinomio (cuadrado perfecto, $x^2+bx+c$, $ax^2+bx+c$); cuatro o más $\to$ agrupación o Ruffini. (3) Revisar si algún factor puede seguir factorizándose.
# 
# **Ejemplo resuelto.**
# 
# $$3x^4-48=3(x^4-16)=3(x^2+4)(x^2-4)=3(x^2+4)(x+2)(x-2).$$
# 
# **Criterio de parada.** Un factor está completo cuando no se puede descomponer en factores de menor grado con coeficientes enteros (o reales, según el nivel).
# 
# #### 💬 Conversación de estudio: «Factorizar para simplificar»
# 
# **Profesor Daniel:** Simplifica (x² − 9) / (x² + 6x + 9).
# 
# **Alumna Carla:** x² − 9 es una diferencia de cuadrados: (x − 3)(x + 3). Y x² + 6x + 9 es un trinomio cuadrado perfecto: (x + 3)².
# 
# **Daniel:** Entonces…
# 
# **Carla:** Simplifico un (x + 3) y queda (x − 3)/(x + 3), con x distinto de −3.
# 
# **Daniel:** Muy bien: factorizar es la herramienta más usada del álgebra.
# 

# ### Otro ejemplo
# 
# $$\displaystyle 3x^{4} - 48 = 3(x^{4} - 16) = 3(x^{2} + 4)(x^{2} - 4) = 3(x^{2} + 4)(x + 2)(x - 2)$$

# ### Ejercicios propuestos
# 1. Factoriza $5a^{3} - 5a$.
# 2. Factoriza $x^{4} - 13x^{2} + 36$.
# 3. Factoriza $2a^{2}x - 8a^{2}x^{3}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 5a(a + 1)(a − 1)
# 2. (x + 2)(x − 2)(x + 3)(x − 3)
# 3. 2a²x(1 + 2x)(1 − 2x)
# 
# </details>
# 
# ### Problema de autoevaluación
# Factoriza completamente $2x^{3} - 18x$
# - A) 2x(x + 3)(x − 3)
# - B) $2x(x^{2} - 9)$
# - C) $2(x^{3} - 9x)$
# - D) x(2x − 6)(x + 3)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $2x(x^{2} - 9)$ y x² − 9 = (x + 3)(x − 3).
# 
# </details>

# ## B.17 · MCD y MCM de expresiones algebraicas
# 
# ### Idea intuitiva
# El MCD y el MCM algebraicos funcionan igual que con números, pero primero tienes que factorizar, como ver qué ingredientes tiene cada receta. El MCD toma lo que todas tienen; el MCM toma todo lo que aparece, para poder usarlo como común denominador.
# 
# ### Desarrollo
# **Definición.** El $\operatorname{MCD}$ de dos expresiones algebraicas es el producto de los factores comunes con el **menor** exponente; el $\operatorname{MCM}$, el de todos los factores (comunes y no comunes) con el **mayor** exponente. Para hallarlos hay que factorizar completamente.
# 
# **Ejemplo resuelto.** $x^2-4=(x+2)(x-2)$ y $x^2+4x+4=(x+2)^2$:
# 
# $$\operatorname{MCD}=x+2,\qquad \operatorname{MCM}=(x+2)^2(x-2).$$
# 
# **Aplicación.** El $\operatorname{MCM}$ de los denominadores es el común denominador de las fracciones algebraicas (B.18).
# 

# ### Otro ejemplo
# 
# $$\displaystyle x^{2} - 4 = (x + 2)(x - 2) \text{y } x^{2} + 4x + 4 = \left(x + 2\right)^{2}$$
# 
# $$\displaystyle \mathrm{MCD} = x + 2$$
# 
# $$\displaystyle \mathrm{MCM} = \left(x + 2\right)^{2}(x - 2)$$

# ### Ejercicios propuestos
# 1. MCM de $4a^{2}b$ y $6ab^{3}$.
# 2. MCD de $x^{2} - 1$ y $x^{2} - 2x + 1$.
# 3. MCM de $x^{2} - 9$ y $x + 3$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $12a^{2}b^{3}$
# 2. $x - 1$
# 3. $x^{2} - 9$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el MCD de $6x^{2}y$ y $9xy^{3}$?
# - A) 3xy
# - B) $18x^{2}y^{3}$
# - C) $3x^{2}y^{3}$
# - D) xy
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. MCD(6, 9) $= 3$; x con menor exponente: x; y: y.
# 
# </details>

# ## B.18 · Fracciones algebraicas: simplificación y operaciones
# 
# ### Idea intuitiva
# Una fracción algebraica se simplifica como 6/8 = 3/4, pero con factores: primero factorizas arriba y abajo y tachas lo que se repite multiplicando. Nunca tachas sumandos sueltos: en (x + 2)/2 no puedes tachar los 2, porque el de arriba está sumando, no multiplicando.
# 
# ### Desarrollo
# **Definición.** Una **fracción algebraica** es un cociente de polinomios $\frac{P}{Q}$ con $Q\neq0$. Se opera igual que las fracciones numéricas:
# 
# $$\begin{gathered}\frac ab\pm\frac cd=\frac{ad\pm bc}{bd} \\ \frac ab\cdot\frac cd=\frac{ac}{bd},\qquad \frac ab\div\frac cd=\frac{ad}{bc}.\end{gathered}$$
# 
# **Simplificar** es factorizar numerador y denominador y cancelar **factores** comunes.
# 
# **Ejemplo resuelto.**
# 
# $$\frac{x^2-9}{x^2+3x}=\frac{(x+3)(x-3)}{x(x+3)}=\frac{x-3}{x}\qquad(x\neq0,\ x\neq-3).$$
# 
# **Error frecuente.** Cancelar términos: $\dfrac{x+3}{x}\neq 3$. Solo se cancelan factores.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b} \pm \frac{c}{d} = \frac{ad \pm bc}{bd}$$
# 
# $$\displaystyle (\frac{a}{b})(\frac{c}{d}) = \frac{ac}{bd}$$
# 
# $$\displaystyle (\frac{a}{b}) \div (\frac{c}{d}) = \frac{ad}{bc}$$
# 

# ### Otro ejemplo
# 
# (x² − 9)/(x² + 3x) = (x + 3)(x − 3)/[x(x + 3)] = (x − 3)/x.

# ### Ejercicios propuestos
# 1. Simplifica $\frac{a^{2} - ab}{a^{2} - b^{2}}$.
# 2. Suma 1/x + 1/(x + 1).
# 3. Calcula (x² − 1)/x $\div \frac{x + 1}{x^{2}}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. a/(a + b)
# 2. (2x + 1)/[x(x + 1)]
# 3. x(x $- 1$)
# 
# </details>
# 
# ### Problema de autoevaluación
# Simplifica $\frac{x^{2} - 5x + 6}{x^{2} - 4}$
# - A) (x − 3)/(x + 2)
# - B) (x + 3)/(x − 2)
# - C) (x − 3)/(x − 2)
# - D) −5x/4
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. (x − 2)(x − 3)/[(x + 2)(x − 2)] = (x − 3)/(x + 2).
# 
# </details>

# ## B.19 · Fracciones complejas algebraicas
# 
# ### Idea intuitiva
# Igual que en aritmética: resuelve el «piso» de arriba y el de abajo por separado hasta que cada uno sea una sola fracción y luego divide. Paciencia y orden; es como ordenar dos cajones antes de juntarlos.
# 
# ### Desarrollo
# **Método.** Se reduce el numerador a una sola fracción, el denominador a una sola fracción, y se divide.
# 
# **Ejemplo resuelto.**
# 
# $$\frac{1-\frac1x}{1-\frac1{x^2}}=\frac{\frac{x-1}{x}}{\frac{x^2-1}{x^2}}=\frac{x-1}{x}\cdot\frac{x^2}{(x+1)(x-1)}=\frac{x}{x+1}\qquad(x\neq0,\pm1).$$
# 
# **Atajo.** Se puede multiplicar numerador y denominador por el $\operatorname{MCM}$ de todos los denominadores internos ($x^2$): $\frac{x^2-x}{x^2-1}=\frac{x(x-1)}{(x+1)(x-1)}=\frac x{x+1}$.
# 

# ### Otro ejemplo
# 
# (1 − 1/x)/(1 − 1/x²) = [(x − 1)/x]/[(x² − 1)/x²] = (x − 1)/x · x²/[(x + 1)(x − 1)] = x/(x + 1).

# ### Ejercicios propuestos
# 1. Simplifica (1 + 1/x)/(1 − 1/x).
# 2. Simplifica (x − 1/x)/(1 + 1/x).
# 3. Simplifica 1/(1 − 1/(1 − x)).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. (x + 1)/(x − 1)
# 2. $x - 1$
# 3. (x − 1)/x
# 
# </details>
# 
# ### Problema de autoevaluación
# Simplifica (a/b − b/a)/(1/b + 1/a)
# - A) a − b
# - B) a + b
# - C) (a − b)/ab
# - D) 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. [(a² − b²)/ab]/[(a + b)/ab] = (a + b)(a − b)/(a + b) = a − b.
# 
# </details>

# ## B.20 · Ecuaciones fraccionarias y literales
# 
# ### Idea intuitiva
# Si una ecuación tiene fracciones, multiplica todo por el MCM de los denominadores y desaparecen, como cambiar todos los precios a centavos para no usar decimales. Después revisa que la solución no haga cero ningún denominador, porque no se puede dividir entre cero.
# 
# ### Desarrollo
# **Ecuaciones fraccionarias.** Se multiplica toda la ecuación por el $\operatorname{MCM}$ de los denominadores y se resuelve. **Hay que descartar** toda solución que anule algún denominador.
# 
# **Ecuaciones literales.** Contienen otras letras además de la incógnita. Se agrupan los términos con $x$ y se saca factor común:
# 
# $$ax+b=cx+d\ \Rightarrow\ x(a-c)=d-b\ \Rightarrow\ x=\frac{d-b}{a-c}\quad(a\neq c).$$
# 
# **Ejemplo resuelto.** $\dfrac x3+\dfrac x4=7$: multiplicando por $12$, $4x+3x=84\Rightarrow x=12$. Literal: $ax-b=bx-a\Rightarrow x(a-b)=b-a\Rightarrow x=-1$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle ax + b = cx + d \Rightarrow x(a - c) = d - b \Rightarrow x = \frac{d - b}{a - c}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{x}{3} + \frac{x}{4} = 7 \Rightarrow 4x + 3x = 84 \Rightarrow x = 12$$
# 
# Literal: ax − b = bx − a ⇒ x(a − b) = b − a ⇒ x = −1.

# ### Ejercicios propuestos
# 1. Resuelve (x + 2)/5 − (x − 1)/2 $= 0$.
# 2. Resuelve para $x: ax + b = c$.
# 3. Resuelve 1/x + 1/(2x) $= 3$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x = 3$
# 2. x = (c − b)/a
# 3. x = 1/2
# 
# </details>
# 
# ### Problema de autoevaluación
# Resuelve 2/(x − 1) = 3/(x + 1)
# - A) $x = 5$
# - B) $x = 1$
# - C) $x = - 5$
# - D) x = 1/5
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 2(x + 1) = 3(x − 1) ⇒ $2x + 2 = 3x - 3$ ⇒ $x = 5$.
# 
# </details>

# ## B.21 · Desigualdades e inecuaciones
# 
# ### Idea intuitiva
# Una inecuación es una balanza desequilibrada: un lado pesa más. Se resuelve como una ecuación, con un cuidado especial: si multiplicas o divides por un número negativo, la balanza se voltea y el signo cambia de sentido.
# 
# ### Desarrollo
# **Propiedades de las desigualdades.** Sumar o restar el mismo número no cambia el sentido. Multiplicar o dividir por un número **negativo** lo **invierte**:
# 
# $$a<b\ \text{y}\ c<0\ \Rightarrow\ ac>bc .$$
# 
# La solución es un conjunto de números, normalmente un **intervalo**.
# 
# **Ejemplo resuelto.**
# 
# $$3-2x\ge9\Rightarrow-2x\ge6\Rightarrow x\le-3\Rightarrow x\in(-\infty,-3].$$
# 
# **Inecuaciones de 2.º grado.** Se hallan las raíces del polinomio, se marcan en la recta y se estudia el signo en cada intervalo. Ej.: $x^2-x-6>0\iff(x-3)(x+2)>0\iff x<-2\ \text{o}\ x>3$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a < b \text{y } c < 0 \Rightarrow ac > bc$$
# 

# ### Otro ejemplo
# 
# 3 − 2x ≥ 9 ⇒ −2x ≥ 6 ⇒ x ≤ −3 ⇒ (−∞, −3].

# ### Ejercicios propuestos
# 1. Resuelve 2(x − 1) > x + 4.
# 2. Resuelve $- 3x + 1 \le 10$.
# 3. Resuelve $x^{2} - 9 < 0$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x > 6$
# 2. $x \ge - 3$
# 3. $- 3 < x < 3$
# 
# </details>
# 
# ### Problema de autoevaluación
# Resuelve $5x - 3 < 2x + 9$
# - A) $x < 4$
# - B) $x > 4$
# - C) $x < 2$
# - D) $x \le 4$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $3x < 12$ ⇒ $x < 4$.
# 
# </details>

# ## B.22 · Funciones y gráficas lineales
# 
# ### Idea intuitiva
# Una función es como una máquina de jugos: metes una fruta (x) y sale un jugo (y). Si la regla es y $= 2x + 1$, al meter 3 sale 7. Al dibujar todos los pares (fruta, jugo) en un plano, una ecuación de primer grado siempre forma una recta.
# 
# ### Desarrollo
# **Definición.** Una **función** asigna a cada $x$ un único $y$. La función lineal $y=mx+b$ tiene por gráfica una **recta** con pendiente $m$ (inclinación) y ordenada al origen $b$ (corte con el eje $y$: punto $(0,b)$).
# 
# $$m=\frac{y_2-y_1}{x_2-x_1},\qquad \text{corte con el eje }x:\ \left(-\frac bm,\,0\right).$$
# 
# **Ejemplo resuelto.** $2x+3y=6$: si $x=0$, $y=2$; si $y=0$, $x=3$. La recta pasa por $(0,2)$ y $(3,0)$; despejando, $y=-\frac23x+2$, así que la pendiente es $-\frac23$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle y = mx + b$$
# - Cortes: con eje y (0, b); con eje x (−b/m, 0)
# 

# ### Otro ejemplo
# 
# $$\displaystyle 2x + 3y = 6: \text{si } x = 0, \text{y } = 2$$
# 
# $$\displaystyle \text{si } \text{y } = 0, x = 3$$
# 
# La recta pasa por (0, 2) y (3, 0).

# ### Ejercicios propuestos
# 1. Cortes con los ejes de $3x - 4y = 12$.
# 2. Pendiente de y $= - 5x + 2$.
# 3. ¿Pasa y $= 3x - 1$ por (2, 5)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. (4, 0) y (0, −3)
# 2. −5
# 3. Sí: $3 \cdot 2 - 1 = 5$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿En qué punto corta al eje x la recta y = 2x − 8?
# - A) (0, −8)
# - B) (4, 0)
# - C) (−4, 0)
# - D) (8, 0)
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $0 = 2x - 8$ ⇒ $x = 4$.
# 
# </details>

# ## B.23 · Sistemas de ecuaciones de 2 y 3 incógnitas
# 
# ### Idea intuitiva
# Un sistema son dos pistas al mismo tiempo. «Una pera y una manzana cuestan \$1; dos peras y una manzana cuestan \$1,40». Restando las pistas: una pera cuesta \$0,40, y entonces la manzana \$0,60. Cada método es una forma distinta de combinar las pistas.
# 
# ### Desarrollo
# **Definición.** Un **sistema** de ecuaciones es un conjunto de ecuaciones que deben cumplirse a la vez. Un sistema $2\times2$ puede tener una solución única (rectas que se cortan), ninguna (paralelas) o infinitas (coincidentes).
# 
# **Métodos.** Sustitución, igualación, reducción (suma y resta) y determinantes (Cramer):
# 
# $$x=\frac{c_1b_2-c_2b_1}{a_1b_2-a_2b_1},\qquad y=\frac{a_1c_2-a_2c_1}{a_1b_2-a_2b_1}.$$
# 
# **Ejemplo resuelto ($3\times3$).** $x+y+z=6,\ x-y=1,\ y+z=5$. Restando la 3.ª de la 1.ª: $x=1$. Entonces $y=0$ (de $x-y=1$) y $z=5$. Comprobación: $1+0+5=6$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Cramer 2×2:}\ x = \frac{c_{1}b_{2} - c_{2}b_{1}}{a_{1}b_{2} - a_{2}b_{1}}, \text{y } = \frac{a_{1}c_{2} - a_{2}c_{1}}{a_{1}b_{2} - a_{2}b_{1}}$$
# 

# ### Otro ejemplo
# 
# x + y + z = 6, x − y $= 1$, y + z = 5: de la 1.ª y 3.ª, $x = 1$;
# 
# entonces y = 0, z = 5.

# ### Ejercicios propuestos
# 1. Resuelve: x + y $= 9$; 2x − y $= 3$.
# 2. Resuelve: $2x + 3y = 13$; 3x − y $= 3$.
# 3. Resuelve: x + y $+ z = 10$; x − y $= 2$; y $- z = 1$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x = 4$, y $= 5$
# 2. $x = 2$, y $= 3$
# 3. $x = 5$, y $= 3, z = 2$
# 
# </details>
# 
# ### Problema de autoevaluación
# Resuelve: $3x + 2y = 12$; x − y $= - 1$
# - A) $x = 2$, y $= 3$
# - B) $x = 3$, y $= 2$
# - C) $x = 1$, y $= 2$
# - D) $x = 4$, y $= 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. De la 2.ª: x = y − 1; 3(y − 1) + 2y = 12 ⇒ $5y = 15$ ⇒ y $= 3, x = 2$.
# 
# </details>

# ## B.24 · Determinantes y problemas de sistemas
# 
# ### Idea intuitiva
# El determinante es una «calculadora» que se arma con los números del sistema y te dice si tiene solución única (si no da cero) y cuál es. Para $2 \times 2$: multiplica en cruz y resta.
# 
# ### Desarrollo
# **Definición.** El **determinante** de una matriz $2\times2$ es
# 
# $$\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc ,$$
# 
# y el de $3\times3$ se calcula con la regla de Sarrus. **Regla de Cramer:** $x=\dfrac{\Delta_x}{\Delta}$, $y=\dfrac{\Delta_y}{\Delta}$ si $\Delta\neq0$.
# 
# **Ejemplo resuelto (cifras).** Un número de dos cifras $10a+b$: la suma de sus cifras es $9$ y, al invertirlas, aumenta en $27$.
# 
# $$\begin{cases}a+b=9\\10b+a=10a+b+27\end{cases}\Rightarrow\begin{cases}a+b=9\\b-a=3\end{cases}\Rightarrow a=3,\ b=6 .$$
# 
# El número es $36$ (y $63-36=27$ ✓).
# 
# ### Resultados y fórmulas
# 
# - |a b; c d| = ad − bc
# $$\displaystyle x = \frac{\Delta x}{\Delta }, \text{y } = \frac{\Delta y}{\Delta }$$
# 

# ### Otro ejemplo
# 
# Un número de dos cifras: la suma de sus cifras es 9 y si se invierten aumenta en 27.
# 
# 10a + b;
# 
# $$\displaystyle a + b = 9 \text{y } 10b + a = 10a + b + 27 \Rightarrow b - a = 3 \Rightarrow a = 3, b = 6 \to 36$$

# ### Ejercicios propuestos
# 1. Calcula |3 −2; 5 4|.
# 2. Dos entradas de adulto y 3 de niño cuestan \$26; 1 de adulto y 2 de niño, \$15. ¿Precio de cada una?
# 3. La suma de dos números es 20 y su diferencia 6. ¿Cuáles son?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 22
# 2. Adulto \$7, niño \$4
# 3. 13 y 7
# 
# </details>
# 
# ### Problema de autoevaluación
# En una granja hay gallinas y conejos: 30 cabezas y 84 patas. ¿Cuántos conejos hay?
# - A) 12
# - B) 18
# - C) 14
# - D) 16
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $g + c = 30; 2g + 4c = 84$ ⇒ $2c = 24$ ⇒ $c = 12$.
# 
# </details>

# ## B.25 · Potenciación, binomio de Newton y triángulo de Pascal
# 
# ### Idea intuitiva
# El triángulo de Pascal es una pirámide de números donde cada uno es la suma de los dos de arriba. Sus filas dan los números que aparecen al desarrollar (a + b)². (a + b)³ y así sucesivamente, sin tener que multiplicar todo a mano.
# 
# ### Desarrollo
# **Teorema del binomio.**
# 
# $$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{\,n-k}b^{\,k},\qquad \binom nk=\frac{n!}{k!\,(n-k)!}.$$
# 
# Los coeficientes son las filas del **triángulo de Pascal**: cada número es la suma de los dos que tiene encima ($1,4,6,4,1$ para $n=4$). El término general es $T_{k+1}=\binom nk a^{n-k}b^k$.
# 
# **Ejemplo resuelto.**
# 
# $$(x+2)^4=x^4+4x^3\cdot2+6x^2\cdot4+4x\cdot8+16=x^4+8x^3+24x^2+32x+16 .$$
# 
# **Comprobación.** Con $x=1$: $3^4=81$ y $1+8+24+32+16=81$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(a + b\right)^{n} = \sum C(n,k)a^{n-k}b^{k}$$
# $$\displaystyle \text{Término general:}\ T(k + 1) = C(n,k) \cdot a^{n-k} \cdot b^{k}$$
# - Fila 4 de Pascal: 1 4 6 4 1
# 

# ### Otro ejemplo
# 
# $$\displaystyle \left(x + 2\right)^{4} = x^{4} + 4x^{3} \cdot 2 + 6x^{2} \cdot 4 + 4x \cdot 8 + 16 = x^{4} + 8x^{3} + 24x^{2} + 32x + 16$$

# ### Ejercicios propuestos
# 1. Calcula $\left(- 2a^{2}b\right)^{3}$.
# 2. Desarrolla (x − 1)⁴.
# 3. Escribe la fila 6 del triángulo de Pascal.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $- 8a^{6}b^{3}$
# 2. $x^{4} - 4x^{3} + 6x^{2} - 4x + 1$
# 3. 1 6 15 20 15 6 1
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es el tercer término del desarrollo de (a + b)⁵?
# - A) $5a^{4}b$
# - B) $10a^{3}b^{2}$
# - C) $10a^{2}b^{3}$
# - D) $a^{3}b^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $C(5{,}2)a^{3}b^{2} = 10a^{3}b^{2}$.
# 
# </details>

# ## B.26 · Teoría de exponentes
# 
# ### Idea intuitiva
# Los exponentes negativos y fraccionarios siguen las mismas reglas. Un exponente negativo «manda» al número al otro piso de la fracción: 2⁻³ = 1/8. Un exponente fraccionario es una raíz: $9^{\frac{1}{2}} = \sqrt{9} = 3$.
# 
# ### Desarrollo
# **Definición.** Las leyes de los exponentes se extienden a exponentes cero, negativos y fraccionarios:
# 
# $$a^0=1,\qquad a^{-n}=\frac1{a^n},\qquad a^{m/n}=\sqrt[n]{a^m},\qquad \left(\frac ab\right)^{-n}=\left(\frac ba\right)^n .$$
# 
# **Ejemplo resuelto.**
# 
# $$16^{3/4}=(\sqrt[4]{16})^3=2^3=8,\qquad \left(\frac23\right)^{-2}=\frac94,\qquad \frac{x^{-3}y^2}{x^2y^{-1}}=\frac{y^3}{x^5}.$$
# 
# **Error frecuente.** $a^{-n}$ **no** es negativo: $2^{-3}=\frac18$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{0} = 1$$
# 
# $$\displaystyle a^{-n} = \frac{1}{a^{n}}$$
# 
# $$\displaystyle a^{\frac{m}{n}} = \sqrt[n]{a}^{m}$$
# 
# $$\displaystyle \left(\frac{a}{b}\right)^{-n} = \left(\frac{b}{a}\right)^{n}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 16^{\frac{3}{4}} = \left(\sqrt[4]{16}\right)^{3} = 2^{3} = 8$$
# 
# $$\displaystyle \left(\frac{2}{3}\right)^{-2} = \left(\frac{3}{2}\right)^{2} = \frac{9}{4}$$
# 
# $$\displaystyle x^{-3}y^{2} \div x^{2}y^{-1} = \frac{y^{3}}{x^{5}}$$

# ### Ejercicios propuestos
# 1. Calcula $32^{\frac{2}{5}}$.
# 2. Simplifica $\left(a^{-2}b^{3}\right)^{-1}$.
# 3. Calcula $8^{\frac{1}{3}} + 9^{\frac{1}{2}} + 4^{0}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 4
# 2. $\frac{a^{2}}{b^{3}}$
# 3. 6
# 
# </details>
# 
# ### Problema de autoevaluación
# Calcula $27^{- \frac{2}{3}}$
# - A) 1/9
# - B) 9
# - C) −9
# - D) 1/3
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 27^(2/3) = (∛27)² = 9; con el negativo: 1/9.
# 
# </details>

# ## B.27 · Radicales: simplificación y operaciones
# 
# ### Idea intuitiva
# Simplificar una raíz es sacar de la casa a los que pueden salir en pareja (en raíz cuadrada). $\sqrt{50} = \sqrt{25 \cdot 2}$: el 25 sale como 5 y el 2 se queda adentro: $5\sqrt{2}$. Solo puedes sumar raíces iguales, como sumar peras con peras.
# 
# ### Desarrollo
# **Definición.** Un **radical** es una expresión $\sqrt[n]{a}$. Propiedades (con raíces definidas):
# 
# $$\sqrt[n]{ab}=\sqrt[n]a\sqrt[n]b,\qquad \sqrt[n]{\tfrac ab}=\frac{\sqrt[n]a}{\sqrt[n]b},\qquad (\sqrt[n]a)^n=a .$$
# 
# **Simplificar** es extraer los factores cuyo exponente es múltiplo del índice. Los radicales **semejantes** (mismo índice y radicando) se suman como términos semejantes.
# 
# **Ejemplo resuelto.**
# 
# $$\sqrt{50}+\sqrt{18}-\sqrt8=5\sqrt2+3\sqrt2-2\sqrt2=6\sqrt2,\qquad \sqrt{12}\cdot\sqrt3=\sqrt{36}=6 .$$
# 
# **Error frecuente.** $\sqrt{a+b}\neq\sqrt a+\sqrt b$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sqrt[n]{a \cdot b} = \sqrt[n]{a} \cdot \sqrt[n]{b}$$
# 
# $$\displaystyle \sqrt[n]{\frac{a}{b}} = \frac{\sqrt[n]{a}}{\sqrt[n]{b}}$$
# 
# $$\displaystyle \left(\sqrt[n]{a}\right)^{n} = a$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \sqrt{50} + \sqrt{18} - \sqrt{8} = 5\sqrt{2} + 3\sqrt{2} - 2\sqrt{2} = 6\sqrt{2}$$
# 
# $$\displaystyle \sqrt{12} \cdot \sqrt{3} = \sqrt{36} = 6$$

# ### Ejercicios propuestos
# 1. Simplifica ∛54.
# 2. Calcula $2\sqrt{3} \cdot 5\sqrt{6}$.
# 3. Simplifica $\sqrt{x^{5}y^{2}}$ con x, y $\ge 0$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3∛2
# 2. $30\sqrt{2}$
# 3. $x^{2}y\sqrt{x}$
# 
# </details>
# 
# ### Problema de autoevaluación
# Simplifica $\sqrt{75} - \sqrt{27}$
# - A) $2\sqrt{3}$
# - B) $\sqrt{48}$
# - C) $8\sqrt{3}$
# - D) $4\sqrt{3}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $5\sqrt{3} - 3\sqrt{3} = 2\sqrt{3}$.
# 
# </details>

# ## B.28 · Racionalización
# 
# ### Idea intuitiva
# Racionalizar es «limpiar» el denominador de raíces, porque es más cómodo trabajar con un número entero abajo. Multiplicas arriba y abajo por lo mismo (eso no cambia el valor, es como multiplicar por 1).
# 
# ### Desarrollo
# **Definición.** **Racionalizar** es eliminar las raíces del denominador sin cambiar el valor de la fracción.
# 
# - Denominador monomio: $\dfrac1{\sqrt a}=\dfrac{\sqrt a}{a}$.
# - Denominador binomio: se multiplica por el **conjugado**, y se usa $(\sqrt a-\sqrt b)(\sqrt a+\sqrt b)=a-b$:
# 
# $$\frac1{\sqrt a+\sqrt b}=\frac{\sqrt a-\sqrt b}{a-b}.$$
# 
# **Ejemplo resuelto.**
# 
# $$\frac6{\sqrt3}=\frac{6\sqrt3}{3}=2\sqrt3,\qquad \frac4{\sqrt5-1}=\frac{4(\sqrt5+1)}{5-1}=\sqrt5+1 .$$
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{1}{\sqrt{a}} = \frac{\sqrt{a}}{a}$$
# 
# $$\displaystyle \frac{1}{\sqrt{a} + \sqrt{b}} = \frac{\sqrt{a} - \sqrt{b}}{a - b}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{6}{\sqrt{3}} = \frac{6\sqrt{3}}{3} = 2\sqrt{3}$$
# 
# $$\displaystyle \frac{4}{\sqrt{5} - 1} = \frac{4(\sqrt{5} + 1)}{5 - 1} = \sqrt{5} + 1$$

# ### Ejercicios propuestos
# 1. Racionaliza $\frac{3}{\sqrt{6}}$.
# 2. Racionaliza $\frac{1}{\sqrt{3} + \sqrt{2}}$.
# 3. Racionaliza 2/(3 $- \sqrt{7}$).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\frac{\sqrt{6}}{2}$
# 2. $\sqrt{3} - \sqrt{2}$
# 3. $3 + \sqrt{7}$
# 
# </details>
# 
# ### Problema de autoevaluación
# Racionaliza $\frac{10}{\sqrt{5}}$
# - A) $2\sqrt{5}$
# - B) $10\sqrt{5}$
# - C) $\frac{\sqrt{5}}{2}$
# - D) $5\sqrt{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\frac{10\sqrt{5}}{5} = 2\sqrt{5}$.
# 
# </details>

# ## B.29 · Cantidades imaginarias
# 
# ### Idea intuitiva
# Ningún número real multiplicado por sí mismo da negativo. Por eso se inventó i, un número nuevo que cumple $i^{2} = - 1$. Así, $\sqrt{- 9} = 3i$. Las potencias de i dan vueltas cada 4 pasos, como las 4 estaciones del año.
# 
# ### Desarrollo
# **Definición.** La **unidad imaginaria** $i$ cumple $i^2=-1$ (es decir, $i=\sqrt{-1}$). Un **número complejo** es $a+bi$ con $a,b\in\mathbb R$; $a$ es la parte real y $b$ la imaginaria.
# 
# **Potencias de $i$.** Se repiten con período $4$: $i^1=i,\ i^2=-1,\ i^3=-i,\ i^4=1$. Para $i^n$ se usa el residuo de $n\div4$.
# 
# **Ejemplo resuelto.**
# 
# $$\sqrt{-16}=4i,\qquad i^{27}=i^{4\cdot6+3}=i^3=-i,\qquad (3+2i)(3-2i)=9-4i^2=13 .$$
# 
# **Observación.** El producto de un complejo por su **conjugado** $a-bi$ siempre es el número real $a^2+b^2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sqrt{- a} = i\sqrt{a}$$
# 
# $$\displaystyle i^{2} = - 1, i^{3} = - i, i^{4} = 1$$
# 
# $$\displaystyle i^{n}: \text{divide } n \text{entre } 4 \text{y } \text{usa el residuo}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \sqrt{- 16} = 4i$$
# 
# $$\displaystyle i^{27}: 27 = 4 \cdot 6 + 3 \to i^{3} = - i$$
# 
# $$\displaystyle (3 + 2i)(3 - 2i) = 9 + 4 = 13$$

# ### Ejercicios propuestos
# 1. Calcula $i^{50}$.
# 2. Suma (4 $- 3i) + (- 1 + 5i)$).
# 3. Multiplica (2 + i)(1 − i).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. −1
# 2. $3 + 2i$
# 3. $3 - i$
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto vale $\sqrt{- 25} + \sqrt{- 9}$?
# - A) 8i
# - B) −8
# - C) 2i
# - D) 8
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $5i + 3i = 8i$.
# 
# </details>

# ## B.30 · Ecuaciones de segundo grado: métodos y propiedades de las raíces
# 
# ### Idea intuitiva
# Una ecuación de segundo grado puede tener dos, una o ninguna solución real, según cuántas veces la parábola toca el suelo (el eje x). El discriminante $b^{2} - 4ac$ te lo dice antes de resolver: positivo, dos cortes; cero, la toca en un punto; negativo, no la toca.
# 
# ### Desarrollo
# **Definición.** Una ecuación de **segundo grado** es $ax^2+bx+c=0$ con $a\neq0$.
# 
# **Fórmula general** (se deduce completando el cuadrado):
# 
# $$x=\frac{-b\pm\sqrt{\Delta}}{2a},\qquad \Delta=b^2-4ac .$$
# 
# - $\Delta>0$: dos raíces reales distintas; $\Delta=0$: una raíz doble; $\Delta<0$: dos raíces complejas conjugadas.
# 
# **Relaciones de Cardano–Vieta.**
# 
# $$x_1+x_2=-\frac ba,\qquad x_1x_2=\frac ca,\qquad\text{y la ecuación con raíces }r,s\text{ es }x^2-(r+s)x+rs=0 .$$
# 
# **Ejemplo resuelto.** $3x^2-12=0\Rightarrow x=\pm2$. $x^2-7x=0\Rightarrow x(x-7)=0\Rightarrow x=0$ ó $7$. Con raíces $2$ y $-5$: $x^2-(2-5)x+(2)(-5)=x^2+3x-10=0$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x = \frac{- b \pm \sqrt{\Delta }}{2a}$$
# 
# $$\displaystyle x_{1} + x_{2} = - \frac{b}{a}$$
# 
# $$\displaystyle x_{1} \cdot x_{2} = \frac{c}{a}$$
# 
# $$\displaystyle \text{Ecuación con raíces r, s:}\ x^{2} - (r + s)x + rs = 0$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 3x^{2} - 12 = 0 \Rightarrow x = \pm 2$$
# 
# $$\displaystyle x^{2} - 7x = 0 \Rightarrow x = 0 \text{o } 7$$
# 
# Ecuación con raíces 2 y −5: x² + 3x − 10 = 0.

# ### Ejercicios propuestos
# 1. Resuelve $x^{2} - x - 20 = 0$.
# 2. Resuelve $4x^{2} - 9 = 0$.
# 3. ¿Qué valor de k da raíz doble en x² + kx + 9 = 0 (k > 0)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x = 5, x = - 4$
# 2. $x = \pm \frac{3}{2}$
# 3. $k = 6$
# 
# </details>
# 
# ### Problema de autoevaluación
# La suma de las raíces de $2x^{2} - 8x + 3 = 0$ es:
# - A) 4
# - B) −4
# - C) 3/2
# - D) 8
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. x₁ + x₂ = −(−8)/2 $= 4$.
# 
# </details>

# ## B.31 · Ecuaciones bicuadradas, irracionales y problemas de 2.º grado
# 
# ### Idea intuitiva
# Una bicuadrada parece difícil, pero si llamas z a $x^{2}$ se convierte en una de segundo grado normal. Es como ponerle un apodo a algo largo para manejarlo más fácil. Al final recuerdas que $x = \pm \sqrt{z}$.
# 
# ### Desarrollo
# **Ecuación bicuadrada.** $ax^4+bx^2+c=0$. Con el cambio $z=x^2$ se convierte en $az^2+bz+c=0$; después $x=\pm\sqrt z$.
# 
# **Ecuación irracional.** Se aísla la raíz, se eleva al cuadrado y se **comprueban** las soluciones: al elevar al cuadrado pueden aparecer soluciones falsas.
# 
# **Ejemplo resuelto.** $x^4-13x^2+36=0$: $z^2-13z+36=0\Rightarrow z=4$ ó $z=9$, luego $x=\pm2,\ \pm3$.
# 
# Irracional: $\sqrt{x+2}=x\Rightarrow x+2=x^2\Rightarrow x^2-x-2=0\Rightarrow x=2$ ó $x=-1$. Comprobando, $x=-1$ da $\sqrt1=-1$, falso; solo sirve $x=2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x^{4} + bx^{2} + c = 0 \to z = x^{2} \to z^{2} + bz + c = 0 \to x = \pm \sqrt{z}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle x^{4} - 13x^{2} + 36 = 0 \to z^{2} - 13z + 36 = 0 \to z = 4 \text{o } 9 \to x = \pm 2, \pm 3$$

# ### Ejercicios propuestos
# 1. Resuelve $x^{4} - 5x^{2} + 4 = 0$.
# 2. Resuelve $\sqrt{x + 5} = x - 1$.
# 3. El producto de dos enteros consecutivos es 156. ¿Cuáles son?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $x = \pm 1, \pm 2$
# 2. x = 4 (x = −1 no sirve)
# 3. 12 y 13 (o −13 y −12)
# 
# </details>
# 
# ### Problema de autoevaluación
# Un terreno rectangular mide 3 m más de largo que de ancho y tiene $40 m^{2}$ de área. ¿Cuánto mide de ancho?
# - A) 4 m
# - B) 5 m
# - C) 8 m
# - D) 10 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. x(x + 3) = 40 ⇒ $x^{2} + 3x - 40 = 0$ ⇒ $x = 5$.
# 
# </details>

# ## B.32 · Progresiones y logaritmos
# 
# ### Idea intuitiva
# Una progresión es una fila de números con patrón: sumar siempre lo mismo (aritmética) o multiplicar siempre por lo mismo (geométrica), como ahorrar \$5 más cada semana o duplicar lo ahorrado. El logaritmo responde «¿cuántas veces multipliqué?»: log₂ 8 = 3 porque 2 · 2 · 2 = 8.
# 
# ### Desarrollo
# **Progresiones.** Aritmética (diferencia $d$): $a_n=a_1+(n-1)d$ y $S_n=\dfrac{n(a_1+a_n)}2$. Geométrica (razón $r$): $a_n=a_1r^{\,n-1}$ y $S_n=a_1\dfrac{r^n-1}{r-1}$ ($r\ne1$).
# 
# **Logaritmo.** $\log_bN=x\iff b^x=N$ (con $b>0,\ b\ne1,\ N>0$). Propiedades:
# 
# $$\log(ab)=\log a+\log b,\qquad \log\frac ab=\log a-\log b,\qquad \log a^n=n\log a .$$
# 
# **Ejemplo resuelto.** Interpolar $3$ medios aritméticos entre $2$ y $14$: $d=\frac{14-2}{4}=3$, y la sucesión es $2,5,8,11,14$. Resolver $3^x=20$: $x=\frac{\log20}{\log3}\approx2{,}73$.
# 
# #### 💬 Conversación de estudio: «Ecuaciones y problemas de álgebra»
# 
# **Profesora Ana:** Si x² − 5x + 6 = 0, ¿cuáles son las raíces?
# 
# **Alumno Pedro:** Factorizo: (x − 2)(x − 3) = 0; x = 2 o x = 3.
# 
# **Ana:** ¿Y con la fórmula general?
# 
# **Pedro:** x = [5 ± √(25 − 24)]/2 = (5 ± 1)/2, o sea 3 y 2. El discriminante b² − 4ac = 1 positivo indica dos raíces reales distintas.
# 
# **Ana:** ¿Y un sistema como x + y = 10, x − y = 2?
# 
# **Pedro:** Sumo: 2x = 12, x = 6 y y = 4.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle S_{n} (\text{arit}.) = \frac{n(a_{1} + a_{n})}{2}$$
# 
# $$\displaystyle S_{n} (\text{geom}.) = \frac{a_{1}(r^{n} - 1)}{r - 1}$$
# 
# $$\displaystyle \log\left(ab\right) = \log a + \log b$$
# 
# $$\displaystyle \log a^{n} = n \log a$$
# 

# ### Otro ejemplo
# 
# Interpolar 3 medios aritméticos entre 2 y 14: d = (14 − 2)/4 = 3 → 2, 5, 8, 11, 14.
# 
# $$\displaystyle 3^{x} = 20 \Rightarrow x = \frac{\log 20}{\log 3} \approx 2{,}73$$

# ### Ejercicios propuestos
# 1. Interpola 2 medios geométricos entre 3 y 81.
# 2. Calcula $\log _{2}64$.
# 3. Resuelve 2ˣ $= 32$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 9 y 27
# 2. 6
# 3. $x = 5$
# 
# </details>
# 
# ### Problema de autoevaluación
# Si log 2 ≈ 0,301, ¿cuánto vale log 8?
# - A) 0,903
# - B) 2,408
# - C) 0,602
# - D) 0,0903
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. log 8 = log 2³ = 3·0,301 = 0,903.
# 
# </details>

# # Bloque 1

# ## 1.1 · Proposiciones y conectores lógicos
# 
# ### Idea intuitiva
# Una proposición es una frase que puede ser verdad o mentira, como «hoy llueve». Los conectores las unen: con «y» las dos deben ser ciertas («llevo paraguas y botas»); con «o» basta una («como pera o manzana»). «Si… entonces» es una promesa: solo se rompe si se cumple la condición y no cumples lo prometido.
# 
# ### Desarrollo
# **Definición.** Una **proposición** es un enunciado que es verdadero (V) o falso (F), pero no ambos. Los **conectores** forman proposiciones compuestas:
# 
# | Conector | Símbolo | Se lee | Es verdadera cuando… |
# |---|---|---|---|
# | Negación | $\neg p$ | no $p$ | $p$ es F |
# | Conjunción | $p\wedge q$ | $p$ y $q$ | ambas son V |
# | Disyunción | $p\vee q$ | $p$ o $q$ | al menos una es V |
# | Condicional | $p\to q$ | si $p$ entonces $q$ | no ocurre ($p$ V y $q$ F) |
# | Bicondicional | $p\leftrightarrow q$ | $p$ si y solo si $q$ | $p$ y $q$ tienen el mismo valor |
# 
# **Ejemplo resuelto.** Sea $p$: «Llueve» (V) y $q$: «Hace frío» (F). Entonces $p\wedge q=F$, $p\vee q=V$, $p\to q=F$, $\neg p=F$.
# 
# **Observación.** Una promesa condicional solo se rompe si se cumple la condición y no se cumple lo prometido; por eso $F\to q$ es siempre V.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle p \wedge q \text{es } V \text{solo si ambas son } V$$
# 
# $$\displaystyle p \vee q \text{es } F \text{solo si ambas son } F$$
# 
# $$\displaystyle p \to q \text{es } F \text{solo si } p \text{es } V \text{y } q \text{es } F$$
# 

# ### Otro ejemplo
# 
# p: «Llueve» (V), q: «Hace frío» (F).
# 
# $$\displaystyle p \wedge q = F$$
# 
# $$\displaystyle p \vee q = V$$
# 
# $$\displaystyle p \to q = F$$
# 
# $$\displaystyle \neg p = F$$

# ### Problema de autoevaluación
# Si p es verdadera y q es falsa, ¿cuál es el valor de (p → q) ∨ ¬q?
# - A) Verdadero
# - B) Falso
# - C) No se puede saber
# - D) Depende de p
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $p \to q = F$, pero ¬q = V. F ∨ V = Verdadero.
# 
# </details>

# ## 1.2 · Tablas de verdad
# 
# ### Idea intuitiva
# Una tabla de verdad prueba todas las combinaciones posibles, como probar todas las llaves de un llavero. Con 2 frases hay 4 combinaciones (V-V, V-F, F-V, F-F); con 3 frases, 8. Cada frase nueva duplica las filas.
# 
# ### Desarrollo
# **Definición.** La **tabla de verdad** de una fórmula lista su valor para todas las combinaciones de valores de sus variables: con $n$ proposiciones simples hay $2^n$ filas. Una **tautología** es V siempre; una **contradicción**, F siempre; en otro caso es una **contingencia**.
# 
# **Equivalencia útil.** $p\to q\ \equiv\ \neg p\vee q$.
# 
# **Ejemplo resuelto.** Para $p\vee\neg p$:
# 
# | $p$ | $\neg p$ | $p\vee\neg p$ |
# |---|---|---|
# | V | F | V |
# | F | V | V |
# 
# Es una **tautología** (ley del tercero excluido).
# 
# **Aplicación.** Dos fórmulas son *equivalentes* si sus tablas coinciden fila por fila; así se demuestran las leyes de De Morgan: $\neg(p\wedge q)\equiv\neg p\vee\neg q$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Número de filas } = 2^{n}$$
# 
# $$\displaystyle p \to q \equiv \neg p \vee q$$
# 

# ### Otro ejemplo
# 
# Para p ∨ ¬p: si p=V → V;
# 
# $$\displaystyle \text{si } p = F \to V$$
# 
# Es una tautología.

# ### Problema de autoevaluación
# ¿Cuántas filas tiene la tabla de verdad de una fórmula con 4 proposiciones?
# - A) 8
# - B) 12
# - C) 16
# - D) 32
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $2^{4} = 16$.
# 
# </details>

# ## 1.3 · Conjuntos y subconjuntos
# 
# ### Idea intuitiva
# Un conjunto es una bolsa con elementos: {pera, manzana, uva}. Un subconjunto es una bolsa más pequeña que solo tiene cosas de la grande, como {pera, uva}. La bolsa vacía también cuenta como subconjunto.
# 
# ### Desarrollo
# **Definición.** Un **conjunto** es una colección de objetos distintos llamados elementos. $A\subseteq B$ (subconjunto) significa que todo elemento de $A$ está en $B$. El **universo** $U$ contiene todo lo que se estudia; el **vacío** $\varnothing$ es subconjunto de todo conjunto.
# 
# **Teorema.** Si $|A|=n$, entonces $A$ tiene $2^n$ subconjuntos.
# 
# **Justificación.** Para formar un subconjunto se decide, elemento por elemento, si entra o no: $2\cdot2\cdots2=2^n$ posibilidades.
# 
# **Ejemplo resuelto.** $A=\{1,2,3\}$ tiene $2^3=8$ subconjuntos: $\varnothing,\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}$.
# 
# **Error frecuente.** Confundir $\in$ (pertenece, entre elemento y conjunto) con $\subseteq$ (contenido, entre conjuntos): $1\in A$ pero $\{1\}\subseteq A$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Si } |A| = n, A \text{tiene } 2^{n} \text{subconjuntos}$$
# 

# ### Otro ejemplo
# 
# A = {1, 2, 3} tiene $2^{3} = 8$ subconjuntos: ∅, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3}.

# ### Problema de autoevaluación
# ¿Cuántos subconjuntos tiene A = {a, b, c, d, e}?
# - A) 10
# - B) 25
# - C) 32
# - D) 64
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $2^{5} = 32$.
# 
# </details>

# ## 1.4 · Operaciones con conjuntos y diagramas de Venn
# 
# ### Idea intuitiva
# Dos círculos que se cruzan: en uno los que toman café, en otro los que toman té. La parte del medio son los que toman ambos (intersección). Todos los que están en algún círculo forman la unión. Al contar, no cuentes dos veces a los del medio: por eso se restan una vez.
# 
# ### Desarrollo
# **Definición.**
# 
# $$A\cup B=\{x: x\in A\ \text{o}\ x\in B\},\qquad A\cap B=\{x:x\in A\ \text{y}\ x\in B\},$$
# 
# $$A-B=\{x\in A:x\notin B\},\qquad A^{c}=U-A .$$
# 
# **Principio de inclusión–exclusión.**
# 
# $$|A\cup B|=|A|+|B|-|A\cap B| .$$
# 
# **Ejemplo resuelto.** En un curso, $25$ estudian inglés, $18$ francés y $7$ ambos. Estudian al menos un idioma: $25+18-7=36$. Solo inglés: $25-7=18$.
# 
# **Por qué se resta.** Los $7$ que estudian ambos están contados dos veces (una en cada conjunto) y deben contarse una sola vez.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle |A \cup B| = |A| + |B| - |A \cap B|$$
# 

# ### Otro ejemplo
# 
# En un curso, 25 estudian inglés, 18 francés y 7 ambos.
# 
# Estudian al menos uno: 25 + 18 − 7 = 36.

# ### Problema de autoevaluación
# De 50 personas, 30 toman café, 25 té y 10 ambos. ¿Cuántas no toman ninguno?
# - A) 5
# - B) 10
# - C) 15
# - D) 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Al menos uno: $30 + 25 - 10 = 45$. Ninguno: $50 - 45 = 5$.
# 
# </details>

# ## 1.5 · Conjuntos numéricos
# 
# ### Idea intuitiva
# Los números son como una familia que crece: primero los de contar (1, 2, 3), luego llegan el cero y los negativos (enteros), después las fracciones (racionales) y finalmente los que tienen decimales infinitos sin patrón, como $\pi$ (irracionales). Todos juntos son los reales.
# 
# ### Desarrollo
# **Definición.** Los conjuntos numéricos se contienen unos en otros:
# 
# $$\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R .$$
# 
# - $\mathbb N$: naturales; $\mathbb Z$: enteros (con negativos y $0$);
# - $\mathbb Q=\left\{\frac ab: a,b\in\mathbb Z,\ b\neq0\right\}$: racionales (decimales exactos o periódicos);
# - **irracionales** $\mathbb I$: decimales infinitos no periódicos, como $\sqrt2$ y $\pi$; $\ \mathbb R=\mathbb Q\cup\mathbb I$ y $\mathbb Q\cap\mathbb I=\varnothing$.
# 
# **Ejemplo resuelto.** $0{,}333\ldots=\frac13\in\mathbb Q$; $\sqrt9=3\in\mathbb N$; $\sqrt5\approx2{,}236\ldots\in\mathbb I$.
# 
# **Teorema.** $\sqrt2$ es irracional. *Idea de la demostración:* si $\sqrt2=\frac ab$ irreducible, entonces $a^2=2b^2$, luego $a$ y $b$ serían pares, contradiciendo que la fracción es irreducible.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$$
# 
# $$\displaystyle \mathbb{Q} \cap 𝕀 = \varnothing$$
# 

# ### Otro ejemplo
# 
# 0,333...
# 
# = 1/3 es racional.
# 
# $\sqrt{9} = 3$ es natural.
# 
# $$\displaystyle \sqrt{5} \approx 2{,}236$$
# 
# es irracional.

# ### Problema de autoevaluación
# ¿Cuál de estos números es irracional?
# - A) 0,25
# - B) $\sqrt{16}$
# - C) $\sqrt{7}$
# - D) −3/4
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\sqrt{7}$ no es un cuadrado perfecto: su decimal es infinito y no periódico.
# 
# </details>

# ## 1.6 · Propiedades de los números reales
# 
# ### Idea intuitiva
# Son reglas que siempre funcionan. Da igual el orden en que sumes (2 $+ 3 = 3 + 2$), como da igual si echas primero la pera o la manzana a la bolsa. Repartir: $3 \cdot (2 + 4)$ es lo mismo que $3 \cdot 2 + 3 \cdot 4$, como dar a 3 amigos una pera y cuatro manzanas a cada uno.
# 
# ### Desarrollo
# **Propiedades de $\mathbb R$.** Para todos $a,b,c\in\mathbb R$:
# 
# $$\begin{aligned}
# a+b&=b+a,\quad ab=ba &&\text{(conmutativa)}\\
# (a+b)+c&=a+(b+c) &&\text{(asociativa)}\\
# a(b+c)&=ab+ac &&\text{(distributiva)}\\
# a+0&=a,\quad a\cdot1=a &&\text{(neutros)}\\
# a+(-a)&=0,\quad a\cdot\tfrac1a=1\ (a\neq0) &&\text{(inversos)}
# \end{aligned}$$
# 
# **Ejemplo resuelto.** $3(x+4)=3x+12$ usa la propiedad distributiva. Además, $-(a-b)=(-1)(a-b)=-a+b$ también se deduce de ella.
# 
# **Observación.** La resta y la división no son operaciones nuevas: $a-b=a+(-b)$ y $a\div b=a\cdot\frac1b$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a(b + c) = ab + ac$$
# $$\displaystyle a + (- a) = 0$$
# - a
# $$\displaystyle (\frac{1}{a}) = 1, a \ne 0$$
# 

# ### Otro ejemplo
# 
# 3(x + 4) = 3x + 12 usa la propiedad distributiva.

# ### Problema de autoevaluación
# ¿Qué propiedad se usa en 5 · 1 = 5?
# - A) Conmutativa
# - B) Elemento neutro
# - C) Distributiva
# - D) Inverso
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1 es el neutro multiplicativo.
# 
# </details>

# ## 1.7 · Jerarquía de operaciones y signos
# 
# ### Idea intuitiva
# Las operaciones tienen un turno, como una fila: primero los paréntesis, luego las potencias, después multiplicar y dividir, y al final sumar y restar. Con los signos recuerda: el enemigo de mi enemigo es mi amigo (menos por menos da más).
# 
# ### Desarrollo
# **Jerarquía.** (1) Paréntesis, de adentro hacia afuera; (2) potencias y raíces; (3) multiplicación y división de izquierda a derecha; (4) suma y resta de izquierda a derecha.
# 
# **Ley de signos.** $(+)(+)=+$, $(-)(-)=+$, $(+)(-)=-$; lo mismo en la división.
# 
# **Ejemplo resuelto.**
# 
# $$2+3\cdot(4-1)^2=2+3\cdot3^2=2+3\cdot9=2+27=29 .$$
# 
# **Error frecuente.** Hacer $-3^2=9$: la potencia va primero, luego el signo, así que $-3^2=-9$ mientras que $(-3)^2=9$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{PAPOMUDAS:}\ \text{Paréntesis}, \text{Potencias}, \frac{\text{Multiplicación}}{\text{División}}, \frac{\text{Adición}}{\text{Sustracción}}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 2 + 3 \cdot \left(4 - 1\right)^{2} = 2 + 3 \cdot 9 = 2 + 27 = 29$$

# ### Problema de autoevaluación
# Calcula: $8 - 2 \cdot \left(3 - 5\right)^{3}$
# - A) 24
# - B) −8
# - C) 48
# - D) −24
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. (3 − 5)³ = (−2)³ = −8; 2 · (−8) = −16; 8 − (−16) = 24.
# 
# </details>

# ## 1.8 · Fracciones, decimales y porcentajes
# 
# ### Idea intuitiva
# Tres formas de decir lo mismo: la mitad de una pizza es 1/2, es 0,5 y es el 50%. El porcentaje es «de cada 100»: si 25 de cada 100 frutas son peras, el 25% son peras.
# 
# ### Desarrollo
# **Operaciones con fracciones.**
# 
# $$\frac ab+\frac cd=\frac{ad+bc}{bd},\qquad \frac ab\div\frac cd=\frac{ad}{bc},\qquad x\%\text{ de }N=\frac{x\,N}{100}.$$
# 
# **Conversión.** Fracción $\to$ decimal: dividir numerador entre denominador. Decimal $\to$ porcentaje: multiplicar por $100$.
# 
# **Ejemplo resuelto.** $\frac23+\frac14=\frac{8+3}{12}=\frac{11}{12}$. El $15\%$ de $240$ es $0{,}15\cdot240=36$.
# 
# **Observación.** $\frac34=0{,}75=75\%$: son tres representaciones del mismo número.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}$$
# 
# $$\displaystyle (\frac{a}{b}) \div (\frac{c}{d}) = \frac{ad}{bc}$$
# 
# $$\displaystyle x\% \text{de } N = x \cdot \frac{N}{100}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \frac{2}{3} + \frac{1}{4} = \frac{8}{12} + \frac{3}{12} = \frac{11}{12}$$
# 
# $$\displaystyle \text{El } 15\% \text{de } 240 \text{es } 0{,}15 \cdot 240 = 36$$

# ### Problema de autoevaluación
# Un producto cuesta \$80 y sube 25%. ¿Nuevo precio?
# - A) \$95
# - B) \$100
# - C) \$105
# - D) \$120
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $80 \cdot 1{,}25 = 100$.
# 
# </details>

# ## 1.9 · Razones, proporciones y regla de tres
# 
# ### Idea intuitiva
# Si 3 manzanas cuestan \$1,50, cada una cuesta \$0,50; entonces 7 cuestan \$3,50. La regla de tres hace este razonamiento en un solo paso. Antes, pregúntate si al aumentar una cosa la otra aumenta o disminuye.
# 
# ### Desarrollo
# **Definición.** Una **proporción** es $\frac ab=\frac cd$. En la regla de tres **directa**, $x=\frac{bc}{a}$; en la **inversa**, $x=\frac{ab}{c}$ (el producto se mantiene).
# 
# **Ejemplo resuelto.** Si $4$ obreros hacen un muro en $6$ días, $8$ obreros (más obreros $\Rightarrow$ menos días: inversa) lo harán en
# 
# $$x=\frac{4\cdot6}{8}=3\ \text{días}.$$
# 
# **Criterio.** Pregúntate: «si una magnitud se duplica, ¿la otra se duplica (directa) o se reduce a la mitad (inversa)?»
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Directa:}\ x = \frac{b \cdot c}{a}$$
# 
# $$\displaystyle \text{Inversa:}\ x = \frac{a \cdot b}{c}$$
# 

# ### Otro ejemplo
# 
# Si 4 obreros hacen un muro en 6 días, 8 obreros lo harán en (4 · 6)/8 $= 3$ días (inversa).

# ### Problema de autoevaluación
# Si 3 kg de arroz cuestan \$4,50, ¿cuánto cuestan 7 kg?
# - A) \$9,00
# - B) \$10,50
# - C) \$12,00
# - D) \$13,50
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 4,50/3 = 1,50 por kg; 7 · 1,50 = 10,50.
# 
# </details>

# ## 1.10 · MCM y MCD, divisibilidad y primos
# 
# ### Idea intuitiva
# El MCD sirve para repartir en grupos iguales lo más grandes posible; el MCM, para saber cuándo vuelven a coincidir dos cosas que se repiten. Los primos son los ladrillos con que se construyen todos los números.
# 
# ### Desarrollo
# **Definición.** Un **primo** tiene exactamente dos divisores ($1$ y él mismo). Todo natural $>1$ se factoriza de forma única en primos. El $\operatorname{MCD}$ usa los factores comunes con menor exponente; el $\operatorname{MCM}$, todos con mayor exponente. Se cumple
# 
# $$\operatorname{MCD}(a,b)\cdot\operatorname{MCM}(a,b)=a\cdot b .$$
# 
# **Ejemplo resuelto.** $12=2^2\cdot3$ y $18=2\cdot3^2$: $\operatorname{MCD}=2\cdot3=6$; $\operatorname{MCM}=2^2\cdot3^2=36$. Comprobación: $6\cdot36=216=12\cdot18$ ✓.
# 
# ### Resultados y fórmulas
# 
# - MCD(a,b)
# $$\displaystyle \mathrm{MCM}(a,b) = a$$
# - b
# 

# ### Otro ejemplo
# 
# $$\displaystyle 12 = 2^{2} \cdot 3$$
# 
# $$\displaystyle 18 = 2 \cdot 3^{2}$$
# 
# $$\displaystyle \mathrm{MCD} = 2 \cdot 3 = 6$$
# 
# $$\displaystyle \mathrm{MCM} = 2^{2} \cdot 3^{2} = 36$$

# ### Problema de autoevaluación
# Dos buses salen juntos; uno pasa cada 12 min y otro cada 20 min. ¿En cuántos minutos coinciden otra vez?
# - A) 32
# - B) 40
# - C) 60
# - D) 240
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. MCM(12, 20) $= 60$.
# 
# </details>

# ## 1.11 · Potencias, exponentes y radicales
# 
# ### Idea intuitiva
# Una potencia multiplica un número por sí mismo varias veces: $10^{3} = 10 \cdot 10 \cdot 10 = 1000$. La raíz deshace la potencia. Al multiplicar potencias de la misma base sumas los exponentes porque juntas las multiplicaciones.
# 
# ### Desarrollo
# **Definición.** $a^n$ es $a$ multiplicado $n$ veces; las raíces son potencias fraccionarias, $\sqrt[n]{a}=a^{1/n}$.
# 
# $$\begin{gathered}a^m a^n=a^{m+n},\qquad \frac{a^m}{a^n}=a^{m-n},\qquad (a^m)^n=a^{mn} \\ a^0=1,\qquad a^{-n}=\frac1{a^n},\qquad a^{m/n}=\sqrt[n]{a^m}.\end{gathered}$$
# 
# **Ejemplo resuelto.** $2^3\cdot2^4=2^7=128$; $\ \sqrt{50}=\sqrt{25\cdot2}=5\sqrt2$; $\ 8^{2/3}=(\sqrt[3]8)^2=4$.
# 
# **Error frecuente.** $(a+b)^n\neq a^n+b^n$ y $\sqrt{a+b}\neq\sqrt a+\sqrt b$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{m} \cdot a^{n} = a^{m+n}$$
# 
# $$\displaystyle \frac{a^{m}}{a^{n}} = a^{m-n}$$
# 
# $$\displaystyle \left(a^{m}\right)^{n} = a^{mn}$$
# 
# $$\displaystyle a^{0} = 1$$
# 
# $$\displaystyle a^{-n} = \frac{1}{a^{n}}$$
# 
# $$\displaystyle a^{\frac{m}{n}} = \sqrt[n]{a}^{m}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 2^{3} \cdot 2^{4} = 2^{7} = 128$$
# 
# $$\displaystyle \sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$$
# 
# 8^(2/3) = (∛8)² = 4.

# ### Problema de autoevaluación
# Simplifica $\left(x^{3}\right)^{2} \cdot x^{-4}$
# - A) x
# - B) $x^{2}$
# - C) $x^{5}$
# - D) $x^{10}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\left(x^{3}\right)^{2} = x^{6}; x^{6} \cdot x^{-4} = x^{2}$.
# 
# </details>

# ## 1.12 · Notación científica
# 
# ### Idea intuitiva
# Es una forma corta de escribir números enormes o diminutos. En vez de escribir 300 000 000, escribes 3 × 10⁸ (un 3 seguido de 8 ceros). Para números pequeños, el exponente negativo indica cuántos lugares moviste la coma hacia la izquierda.
# 
# ### Desarrollo
# **Definición.** La **notación científica** escribe un número como $a\times10^n$ con $1\le|a|<10$ y $n\in\mathbb Z$. Números grandes $\Rightarrow n>0$; pequeños $\Rightarrow n<0$.
# 
# $$(a\times10^m)(b\times10^n)=(ab)\times10^{m+n}.$$
# 
# **Ejemplo resuelto.** $300\,000\,000=3\times10^8$; $\ 0{,}00045=4{,}5\times10^{-4}$. Además $(2\times10^3)(4\times10^5)=8\times10^8$.
# 
# **Ajuste.** Si $ab\ge10$, se corrige: $(5\times10^3)(4\times10^2)=20\times10^5=2\times10^6$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle (a \times 10^{m})(b \times 10^{n}) = (ab) \times 10^{m+n}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 300\,000\,000 = 3 \times 10^{8}$$
# 
# $$\displaystyle 0{,}00045 = 4{,}5 \times 10^{-4}$$

# ### Problema de autoevaluación
# ¿Cuánto es (2 $\times 10^{3})(4 \times 10^{-5})$)?
# - A) $8 \times 10^{-2}$
# - B) $8 \times 10^{8}$
# - C) $6 \times 10^{-2}$
# - D) $8 \times 10^{-15}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $2 \cdot 4 = 8$ y $10^{3-5} = 10^{-2}$.
# 
# </details>

# ## 1.13 · Intervalos de números reales
# 
# ### Idea intuitiva
# Un intervalo es un tramo de la recta numérica, como un rango de edades: «de 18 a 25 años». El corchete [ ] dice «incluido» y el paréntesis ( ) «sin incluir»: [18, 25) significa desde 18 hasta antes de cumplir 25.
# 
# ### Desarrollo
# **Definición.** Un **intervalo** es un conjunto de reales comprendidos entre dos extremos. El corchete incluye el extremo, el paréntesis lo excluye (con $\infty$ siempre paréntesis):
# 
# $$[a,b]=\{x:a\le x\le b\},\quad (a,b)=\{x:a<x<b\},\quad [a,\infty)=\{x:x\ge a\}.$$
# 
# **Ejemplo resuelto.** $-2<x\le5$ se escribe $(-2,5]$. Además $[1,4]\cap(3,7)=(3,4]$ y $[1,4]\cup(3,7)=[1,7)$.
# 
# ### Resultados y fórmulas
# 
# - [a, b] = {x : a ≤ x ≤ b}
# - (a, b) = {x : a < x < b}
# - [a, ∞) = {x : x ≥ a}
# 

# ### Otro ejemplo
# 
# −2 < x ≤ 5 se escribe (−2, 5].
# 
# [1, 4] ∩ (3, 7) = (3, 4].

# ### Problema de autoevaluación
# ¿Cuál es (−∞, 3] ∩ (0, 6)?
# - A) (0, 3]
# - B) [0, 3]
# - C) (0, 6)
# - D) $(- \infty , 6)$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Los x mayores que 0 y menores o iguales que 3.
# 
# </details>

# ## 1.14 · Valor absoluto y distancia
# 
# ### Idea intuitiva
# El valor absoluto es la distancia hasta el cero, sin importar la dirección: estar 3 pasos a la izquierda o 3 a la derecha es estar a 3 pasos. Por eso |−3| = |3| $= 3$, y una distancia nunca es negativa.
# 
# ### Desarrollo
# **Definición.** El **valor absoluto** es la distancia al origen:
# 
# $$|x|=\begin{cases}x,&x\ge0\\-x,&x<0\end{cases}\qquad d(a,b)=|a-b| .$$
# 
# **Desigualdades.** $|x|<a\iff-a<x<a$; $\ |x|>a\iff x<-a\ \text{ó}\ x>a$ (con $a>0$).
# 
# **Ejemplo resuelto.** $|x-2|=5\Rightarrow x-2=5$ ó $x-2=-5\Rightarrow x=7$ ó $x=-3$ (los puntos a distancia $5$ de $2$).
# 
# ### Resultados y fórmulas
# 
# - |x| = x si x ≥ 0; −x si x < 0
# $$\displaystyle |x| < a \Leftrightarrow - a < x < a$$
# $$\displaystyle |x| > a \Leftrightarrow x < - a \text{o } x > a$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle |x - 2| = 5 \Rightarrow x - 2 = 5 \text{o } x - 2 = - 5 \Rightarrow x = 7 \text{o } x = - 3$$

# ### Problema de autoevaluación
# ¿Cuál es la solución de |x − 1| < 3?
# - A) (−2, 4)
# - B) (−4, 2)
# - C) [−2, 4]
# - D) $x > 4$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $- 3 < x - 1 < 3$ ⇒ $- 2 < x < 4$.
# 
# </details>

# ## 1.15 · Factoriales, permutaciones y combinaciones
# 
# ### Idea intuitiva
# El factorial 4! $= 4 \cdot 3 \cdot 2 \cdot 1$ cuenta de cuántas formas ordenas 4 frutas en una fila. Permutación: importa el orden (presidente y secretario no es lo mismo que secretario y presidente). Combinación: no importa (elegir 2 frutas para una ensalada).
# 
# ### Desarrollo
# **Definiciones.** $n!=n(n-1)\cdots2\cdot1$, con $0!=1$.
# 
# $$P(n,r)=\frac{n!}{(n-r)!}\ \ (\text{importa el orden}),\qquad C(n,r)=\binom nr=\frac{n!}{r!\,(n-r)!}\ \ (\text{no importa}).$$
# 
# **Principio multiplicativo.** Si una tarea se hace de $m$ formas y otra, independiente, de $n$ formas, ambas se hacen de $m\cdot n$ formas.
# 
# **Ejemplo resuelto.** Elegir presidente y secretario entre $5$ personas: $P(5,2)=5\cdot4=20$. Elegir un comité de $2$: $C(5,2)=\frac{20}{2}=10$ (cada comité se contó $2!$ veces como ordenado).
# 
# ### Resultados y fórmulas
# 
# - n!
# $$\displaystyle P(n,r) = \frac{n!}{(n - r)!}$$
# $$\displaystyle C(n,r) = \frac{n!}{r!(n - r)!}$$
# $$\displaystyle 0! = 1$$
# 

# ### Otro ejemplo
# 
# ¿De cuántas formas elegir presidente y secretario entre 5? P(5,2) = 20.
# 
# ¿Comités de 2? C(5,2) = 10.

# ### Problema de autoevaluación
# ¿Cuántos grupos de 3 personas se forman con 7 personas?
# - A) 21
# - B) 35
# - C) 210
# - D) 343
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $C(7{,}3) = \frac{7!}{3! \cdot 4!} = 35$.
# 
# </details>

# ## 1.16 · Inducción y deducción
# 
# ### Idea intuitiva
# Deducir es aplicar una regla general a un caso: «todas las manzanas son frutas; esto es una manzana; entonces es una fruta». Es seguro. Inducir es sacar una regla de varios casos: «las 5 manzanas que probé eran dulces, entonces todas lo son». Es probable, pero puede fallar.
# 
# ### Desarrollo
# **Definición.** El razonamiento **deductivo** va de lo general a lo particular: si las premisas son verdaderas y la forma es válida, la conclusión es *necesaria*. El **inductivo** va de casos particulares a una regla general: la conclusión es solo *probable*.
# 
# **Ejemplo (deducción).** «Todos los metales conducen electricidad; el cobre es un metal; luego el cobre conduce electricidad.»
# 
# **Ejemplo (inducción fallida).** «Todos los cisnes que he visto son blancos; luego todos lo son» es falso (existen cisnes negros).
# 
# **Observación.** En matemáticas, una regla observada en muchos casos es una *conjetura* hasta que se demuestra deductivamente.
# 

# ### Otro ejemplo
# 
# Deductivo: «Todos los metales conducen electricidad.
# 
# El cobre es un metal.
# 
# Luego el cobre conduce.» Inductivo: «Los cisnes que vi son blancos, luego todos los cisnes son blancos» (¡falso!).

# ### Problema de autoevaluación
# «Todos los ingenieros saben matemáticas. Ana es ingeniera. Por tanto, Ana sabe matemáticas.» Es un razonamiento:
# - A) Inductivo
# - B) Deductivo
# - C) Analógico
# - D) Falaz
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Va de una regla general a un caso particular.
# 
# </details>

# ## 1.17 · Analogías y razonamiento cuantitativo
# 
# ### Idea intuitiva
# En una serie de números busca el truco: ¿suma siempre lo mismo?, ¿multiplica?, ¿se alternan dos patrones? Una analogía compara parejas: «pera es a árbol como uva es a parra». Encuentra la relación del primer par y aplícala al segundo.
# 
# ### Desarrollo
# **Idea.** Una **analogía** compara relaciones: «$A$ es a $B$ como $C$ es a $D$». En una **serie numérica** se busca la regla: diferencia constante (aritmética), razón constante (geométrica), cuadrados, o patrones alternados.
# 
# **Ejemplo resuelto.** $2,\,6,\,12,\,20,\,30,\,?$: las diferencias son $4,6,8,10$, que aumentan de $2$ en $2$, así que la siguiente es $12$ y el término es $42$. (Equivale a $n(n+1)$: $1\cdot2,\,2\cdot3,\,3\cdot4,\ldots$, y el sexto es $6\cdot7=42$.)
# 
# Analogía: *médico : hospital :: profesor : escuela* (profesional y lugar donde trabaja).
# 
# #### 💬 Conversación de estudio: «Razonar antes de calcular»
# 
# **Profesor Esteban:** «Si llueve, la calle se moja». La calle está mojada. ¿Puedo concluir que llovió?
# 
# **Alumna Lucía:** No: eso sería afirmar el consecuente; podría haber pasado un camión de agua.
# 
# **Esteban:** ¿Y con conjuntos?
# 
# **Lucía:** Si A tiene 12 elementos, B 8 y la intersección 3, la unión tiene 17. Y de porcentajes: 20 % de 150 es 30.
# 

# ### Otro ejemplo
# 
# 2, 6, 12, 20, 30, ?: diferencias 4, 6, 8, 10 → la siguiente es 12 → 42.
# 
# Médico : hospital :: profesor : escuela.

# ### Problema de autoevaluación
# ¿Qué número sigue? 3, 9, 27, 81, ...
# - A) 108
# - B) 162
# - C) 243
# - D) 324
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cada término se multiplica por $3: 81 \cdot 3 = 243$.
# 
# </details>

# # Bloque 2

# ## 2.1 · Lenguaje y expresiones algebraicas
# 
# ### Idea intuitiva
# Las letras representan números que aún no conoces, como una caja cerrada. «El doble de mis manzanas más 3» se escribe $2x + 3$. Términos semejantes son los que tienen las mismas letras: se pueden juntar como peras con peras.
# 
# ### Desarrollo
# **Definición.** El álgebra usa **variables** (letras) para representar números. Un **monomio** tiene un término; **binomio**, dos; **trinomio**, tres; **polinomio**, varios. Términos **semejantes** tienen la misma parte literal. El **grado** de un polinomio es el mayor exponente.
# 
# **Traducción de lenguaje.** «El doble de un número aumentado en $5$» $\to 2x+5$.
# 
# **Ejemplo resuelto.** Reducir $3x^2+2x-5x^2+x$: se agrupan semejantes, $(3-5)x^2+(2+1)x=-2x^2+3x$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Grado de un polinomio } = \text{mayor exponente}$$
# 

# ### Otro ejemplo
# 
# «El doble de un número aumentado en 5» = 2x + 5.
# 
# $$\displaystyle 3x^{2} + 2x - 5x^{2} + x = - 2x^{2} + 3x$$

# ### Problema de autoevaluación
# Reduce: $4a - 3b + 2a + 5b$
# - A) $6a + 2b$
# - B) $6a - 8b$
# - C) $2a + 2b$
# - D) 8ab
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $4a + 2a = 6a; - 3b + 5b = 2b$.
# 
# </details>

# ## 2.2 · Operaciones con polinomios
# 
# ### Idea intuitiva
# Sumar polinomios es juntar peras con peras y manzanas con manzanas. Multiplicar es repartir: cada término del primer paréntesis se multiplica con cada término del segundo, como saludar a cada persona de otro grupo.
# 
# ### Desarrollo
# **Regla.** La suma y la resta agrupan términos semejantes. La multiplicación usa la propiedad distributiva: cada término del primer factor por cada término del segundo,
# 
# $$(a+b)(c+d)=ac+ad+bc+bd .$$
# 
# **Ejemplo resuelto.**
# 
# $$(2x+3)(x-4)=2x^2-8x+3x-12=2x^2-5x-12 .$$
# 
# **Comprobación.** Con $x=1$: $(5)(-3)=-15$ y $2-5-12=-15$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle (a + b)(c + d) = ac + ad + bc + bd$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (2x + 3)(x - 4) = 2x^{2} - 8x + 3x - 12 = 2x^{2} - 5x - 12$$

# ### Problema de autoevaluación
# ¿Cuánto es (x − 2)(x + 5)?
# - A) $x^{2} + 3x - 10$
# - B) $x^{2} - 3x - 10$
# - C) $x^{2} + 7x - 10$
# - D) $x^{2} - 10$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $x^{2} + 5x - 2x - 10 = x^{2} + 3x - 10$.
# 
# </details>

# ## 2.3 · Productos notables
# 
# ### Idea intuitiva
# Son atajos para multiplicaciones que aparecen mucho. (a + b)² no es $a^{2} + b^{2}$: si dibujas un cuadrado de lado a + b verás que también hay dos rectángulos ab escondidos. Por eso es $a^{2} + 2ab + b^{2}$.
# 
# ### Desarrollo
# **Fórmulas.**
# 
# $$(a\pm b)^2=a^2\pm2ab+b^2,\quad (a+b)(a-b)=a^2-b^2,\quad (a+b)^3=a^3+3a^2b+3ab^2+b^3.$$
# 
# **Ejemplo resuelto.** $(3x+2)^2=9x^2+12x+4$ (cuadrado del primero, doble producto, cuadrado del segundo); $(x+7)(x-7)=x^2-49$.
# 
# **Error frecuente.** Olvidar el doble producto en $(a+b)^2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(a + b\right)^{2} = a^{2} + 2ab + b^{2}$$
# 
# $$\displaystyle \left(a - b\right)^{2} = a^{2} - 2ab + b^{2}$$
# 
# $$\displaystyle (a + b)(a - b) = a^{2} - b^{2}$$
# 
# $$\displaystyle \left(a + b\right)^{3} = a^{3} + 3a^{2}b + 3ab^{2} + b^{3}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \left(3x + 2\right)^{2} = 9x^{2} + 12x + 4$$
# 
# $$\displaystyle (x + 7)(x - 7) = x^{2} - 49$$

# ### Problema de autoevaluación
# Desarrolla (2x − 5)²
# - A) $4x^{2} - 25$
# - B) $4x^{2} - 20x + 25$
# - C) $4x^{2} + 25$
# - D) $2x^{2} - 10x + 25$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. (2x)² − 2(2x)(5) $+ 5^{2} = 4x^{2} - 20x + 25$.
# 
# </details>

# ## 2.4 · Factorización
# 
# ### Idea intuitiva
# Factorizar es deshacer una multiplicación, como descubrir qué dos números se multiplicaron para dar 12. En álgebra buscas qué expresiones multiplicadas dan el polinomio. Siempre empieza por sacar lo que se repite en todos los términos.
# 
# ### Desarrollo
# **Definición.** **Factorizar** es escribir un polinomio como producto de factores de menor grado. Casos principales: factor común, diferencia de cuadrados, trinomio cuadrado perfecto, trinomios $x^2+bx+c$ y $ax^2+bx+c$, y sumas o diferencias de cubos:
# 
# $$a^2-b^2=(a+b)(a-b),\qquad x^2+bx+c=(x+m)(x+n)\ \ (m+n=b,\ mn=c),$$
# 
# $$a^3\pm b^3=(a\pm b)(a^2\mp ab+b^2).$$
# 
# **Ejemplo resuelto.** $x^2-5x+6$: se buscan dos números que sumen $-5$ y multipliquen $6$: $-2$ y $-3$, luego $=(x-2)(x-3)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{2} - b^{2} = (a + b)(a - b)$$
# 
# $$\displaystyle x^{2} + bx + c = (x + m)(x + n) \text{con } m + n = b, m \cdot n = c$$
# 
# $$\displaystyle a^{3} - b^{3} = (a - b)(a^{2} + ab + b^{2})$$
# 

# ### Otro ejemplo
# 
# $x^{2} - 5x + 6$: números que suman −5 y multiplican 6 → −2 y −3 ⇒ (x − 2)(x − 3).

# ### Problema de autoevaluación
# Factoriza $x^{2} + x - 12$
# - A) (x + 4)(x − 3)
# - B) (x − 4)(x + 3)
# - C) (x + 6)(x − 2)
# - D) (x + 12)(x − 1)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $4 + (- 3) = 1$ y $4 \cdot (- 3) = - 12$.
# 
# </details>

# ## 2.5 · División de polinomios, Ruffini y teorema del residuo
# 
# ### Idea intuitiva
# Ruffini es una forma rápida de dividir usando solo números. El teorema del residuo es un atajo: para saber qué sobra al dividir entre (x $- 2$), solo reemplaza x por 2. Si sale cero, se divide exacto.
# 
# ### Desarrollo
# **Teorema del residuo.** Al dividir $P(x)$ entre $(x-a)$:
# 
# $$P(x)=(x-a)\,Q(x)+R,\qquad R=P(a).$$
# 
# Si $R=0$, $(x-a)$ es factor de $P$. La **regla de Ruffini** realiza la división solo con coeficientes.
# 
# **Ejemplo resuelto.** $P(x)=x^3-2x^2-5x+6$ entre $(x-1)$, con $a=1$:
# 
# | | $1$ | $-2$ | $-5$ | $6$ |
# |---|---|---|---|---|
# | $a=1$ | | $1$ | $-1$ | $-6$ |
# | | $1$ | $-1$ | $-6$ | $\mathbf{0}$ |
# 
# Cociente $x^2-x-6=(x-3)(x+2)$ y residuo $0$; por tanto $P(x)=(x-1)(x-3)(x+2)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P(x) = (x - a) \cdot Q(x) + R, \text{con } R = P(a)$$
# 

# ### Otro ejemplo
# 
# P(x) = x³ − 2x² − 5x + 6 ÷ (x − 1): coeficientes 1, −2, −5, 6 → baja 1;
# 
# $$\displaystyle 1 \cdot 1 = 1 \to - 1$$
# 
# $$\displaystyle - 1 \cdot 1 = - 1 \to - 6$$
# 
# $$\displaystyle - 6 \cdot 1 = - 6 \to 0$$
# 
# Cociente x² − x − 6, residuo 0.

# ### Problema de autoevaluación
# ¿Cuál es el residuo de dividir $P(x) = 2x^{3} - x + 4$ entre (x + 2)?
# - A) −10
# - B) −14
# - C) 18
# - D) 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. P(−2) = 2(−8) $- (- 2) + 4 = - 16 + 2 + 4 = - 10$.
# 
# </details>

# ## 2.6 · Ecuaciones de primer grado
# 
# ### Idea intuitiva
# Una ecuación es una balanza en equilibrio. Para encontrar x vas quitando cosas de los dos lados por igual hasta que x quede sola. Lo que suma de un lado pasa a restar al otro, y lo que multiplica pasa a dividir.
# 
# ### Desarrollo
# **Definición.** Una ecuación lineal es $ax+b=0$ con $a\neq0$; su solución es $x=-\frac ba$. Se resuelve con operaciones inversas, aplicadas a ambos lados.
# 
# **Ejemplo resuelto.**
# 
# $$3(x-2)+4=2x+7\Rightarrow3x-2=2x+7\Rightarrow x=9 .$$
# 
# **Verificación.** Izquierda: $3\cdot7+4=25$; derecha: $18+7=25$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle ax + b = 0 \Rightarrow x = - \frac{b}{a}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 3(x - 2) + 4 = 2x + 7 \Rightarrow 3x - 6 + 4 = 2x + 7 \Rightarrow x = 9$$

# ### Problema de autoevaluación
# Resuelve: (x + 1)/2 − (x − 3)/3 $= 2$
# - A) $x = 3$
# - B) $x = 6$
# - C) $x = 9$
# - D) $x = - 3$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Multiplica por 6: 3(x + 1) − 2(x − 3) = 12 ⇒ $3x + 3 - 2x + 6 = 12$ ⇒ $x = 3$.
# 
# </details>

# ## 2.7 · Ecuaciones de segundo grado
# 
# ### Idea intuitiva
# Una ecuación con $x^{2}$ describe una parábola, una curva con forma de U. Resolverla es encontrar dónde la curva toca el suelo (el eje x). Puede tocarlo en dos puntos, en uno o en ninguno, y el discriminante te lo dice antes.
# 
# ### Desarrollo
# **Fórmula general.** Para $ax^2+bx+c=0$:
# 
# $$\begin{gathered}x=\frac{-b\pm\sqrt{b^2-4ac}}{2a},\qquad \Delta=b^2-4ac \\ x_1+x_2=-\frac ba,\qquad x_1x_2=\frac ca .\end{gathered}$$
# 
# Si $\Delta>0$ hay dos raíces reales; si $\Delta=0$, una; si $\Delta<0$, ninguna real.
# 
# **Ejemplo resuelto.** $2x^2-3x-2=0$: $\Delta=9+16=25$, $x=\frac{3\pm5}{4}$, es decir $x=2$ ó $x=-\frac12$. Comprobación con Vieta: suma $=\frac32=\frac{3}{2}$ ✓ y producto $=-1=\frac{-2}{2}$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x = (- b \pm \sqrt{b^{2} - 4ac}) / 2a$$
# 
# $$\displaystyle x_{1} + x_{2} = - \frac{b}{a}$$
# 
# $$\displaystyle x_{1} \cdot x_{2} = \frac{c}{a}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 2x^{2} - 3x - 2 = 0: \Delta = 9 + 16 = 25$$
# 
# $$\displaystyle x = \frac{3 \pm 5}{4} \Rightarrow x = 2 \text{o } x = - \frac{1}{2}$$

# ### Problema de autoevaluación
# ¿Cuántas soluciones reales tiene x² + 2x + 5 = 0?
# - A) Dos
# - B) Una
# - C) Ninguna
# - D) Infinitas
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\Delta = 4 - 20 = - 16 < 0$.
# 
# </details>

# ## 2.8 · Ecuaciones irracionales y con fracciones algebraicas
# 
# ### Idea intuitiva
# Si x está dentro de una raíz, elevas al cuadrado para sacarla, pero eso a veces crea soluciones falsas, como una foto con un fantasma que no estaba. Por eso siempre compruebas reemplazando. Con fracciones, multiplica todo por el denominador común.
# 
# ### Desarrollo
# **Método (irracionales).** Se aísla la raíz, se eleva al cuadrado ambos lados ($\sqrt A=B\Rightarrow A=B^2$, con $B\ge0$) y **siempre** se comprueban las soluciones. Para fracciones algebraicas se multiplica por el $\operatorname{MCM}$ y se descartan los valores que anulan un denominador.
# 
# **Ejemplo resuelto.**
# 
# $$\sqrt{x+7}=x+1\Rightarrow x+7=x^2+2x+1\Rightarrow x^2+x-6=0\Rightarrow x=2\ \text{ó}\ x=-3 .$$
# 
# Comprobación: $x=2$: $\sqrt9=3$ ✓. $x=-3$: $\sqrt4=2\neq-2$ ✗ (solución falsa).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sqrt{A} = B \Rightarrow A = B^{2} (\text{con } B \ge 0)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \sqrt{x + 7} = x + 1 \Rightarrow x + 7 = x^{2} + 2x + 1 \Rightarrow x^{2} + x - 6 = 0 \Rightarrow x = 2 \text{o } x = - 3$$
# 
# Comprobando: $x = 2$ sirve (3 $= 3$);
# 
# $$\displaystyle x = - 3 \text{no } (2 \ne - 2)$$

# ### Problema de autoevaluación
# Resuelve $\sqrt{2x + 3} = 3$
# - A) $x = 3$
# - B) $x = 6$
# - C) $x = 0$
# - D) x = 9/2
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $2x + 3 = 9$ ⇒ $x = 3$. Comprobación: $\sqrt{9} = 3$ ✓.
# 
# </details>

# ## 2.9 · Inecuaciones de primer y segundo grado
# 
# ### Idea intuitiva
# Una inecuación dice «es mayor que» o «es menor que», como una balanza inclinada. Se resuelve igual que una ecuación, pero si multiplicas o divides por un negativo, el signo se voltea. La respuesta no es un número, es un tramo de números.
# 
# ### Desarrollo
# **Regla clave.** Si se multiplica o divide por un número negativo, **se invierte** la desigualdad. En las cuadráticas, se hallan las raíces y se estudia el signo por intervalos.
# 
# **Ejemplo resuelto.**
# 
# $$-2x+4>10\Rightarrow-2x>6\Rightarrow x<-3,$$
# 
# $$x^2-4\le0\iff(x-2)(x+2)\le0\iff-2\le x\le2 .$$
# 
# **Por qué.** La parábola $x^2-4$ es negativa solo entre sus raíces $-2$ y $2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Si } a < b \text{y } c < 0 \Rightarrow ac > bc$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle - 2x + 4 > 10 \Rightarrow - 2x > 6 \Rightarrow x < - 3$$
# 
# $$\displaystyle x^{2} - 4 \le 0 \Rightarrow (x - 2)(x + 2) \le 0 \Rightarrow - 2 \le x \le 2$$

# ### Problema de autoevaluación
# Resuelve $x^{2} - 5x + 6 > 0$
# - A) (2, 3)
# - B) $(- \infty , 2) \cup (3, \infty)$
# - C) [2, 3]
# - D) $(- \infty , 3)$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Raíces 2 y 3; la parábola abre hacia arriba, es positiva fuera de las raíces.
# 
# </details>

# ## 2.10 · Inecuaciones fraccionarias
# 
# ### Idea intuitiva
# Cuando hay fracciones, el signo depende del numerador y del denominador. Marca en la recta dónde cada uno se vuelve cero y prueba un número en cada tramo para ver si el resultado es positivo o negativo. Los ceros del denominador nunca se incluyen.
# 
# ### Desarrollo
# **Método.** Para $\dfrac{P(x)}{Q(x)}\ge0$: (1) hallar los ceros de $P$ y de $Q$ (puntos críticos); (2) ubicarlos en la recta; (3) analizar el signo del cociente en cada intervalo. Los ceros de $Q$ **nunca** se incluyen.
# 
# **Ejemplo resuelto.** $\dfrac{x-1}{x+2}\le0$: puntos críticos $1$ (incluido) y $-2$ (excluido). Entre ambos el cociente es negativo, luego $x\in(-2,\,1]$.
# 
# **Error frecuente.** Multiplicar ambos lados por $(x+2)$ sin conocer su signo.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Puntos críticos:}\ P(x) = 0 \text{y } Q(x) = 0$$
# 

# ### Otro ejemplo
# 
# (x − 1)/(x + 2) ≤ 0: críticos 1 y −2.
# 
# Signo negativo entre ellos ⇒ x ∈ (−2, 1].

# ### Problema de autoevaluación
# Resuelve (x + 3)/(x − 2) > 0
# - A) (−3, 2)
# - B) $(- \infty , - 3) \cup (2, \infty)$
# - C) [−3, 2)
# - D) (2, $\infty$)
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Positivo cuando ambos tienen el mismo signo: $x < - 3$ o $x > 2$.
# 
# </details>

# ## 2.11 · Sistemas de ecuaciones lineales
# 
# ### Idea intuitiva
# Dos pistas para dos incógnitas. «Dos peras y una manzana cuestan \$1,30; una pera y una manzana, \$0,90». Restando las pistas: una pera cuesta \$0,40, y la manzana, \$0,50. Gráficamente, la solución es donde se cruzan dos rectas.
# 
# ### Desarrollo
# **Definición.** Un sistema $2\times2$ tiene solución en el punto de corte de dos rectas. Puede ser **compatible determinado** (una solución), **indeterminado** (infinitas, rectas coincidentes) o **incompatible** (ninguna, rectas paralelas).
# 
# **Métodos.** Sustitución, igualación y reducción.
# 
# **Ejemplo resuelto.** $x+y=10,\ x-y=2$. Sumando: $2x=12\Rightarrow x=6$, y entonces $y=4$. Comprobación: $6+4=10$ ✓ y $6-4=2$ ✓.
# 
# ### Resultados y fórmulas
# 
# - Compatible determinado: una solución
# - Indeterminado: infinitas
# - Incompatible: ninguna (rectas paralelas)
# 

# ### Otro ejemplo
# 
# $$\displaystyle x + \text{y } = 10 \text{y } x - \text{y } = 2$$
# 
# Sumando: 2x = 12 ⇒ $x = 6$, y $= 4$.

# ### Problema de autoevaluación
# Resuelve: 2x + y $= 7$; x − y $= 2$
# - A) $x = 3$, y $= 1$
# - B) $x = 2$, y $= 3$
# - C) $x = 1$, y $= 5$
# - D) $x = 4$, y $= - 1$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Sumando: $3x = 9$ ⇒ $x = 3$; y $= 7 - 6 = 1$.
# 
# </details>

# ## 2.12 · Problemas verbales
# 
# ### Idea intuitiva
# Convierte palabras en símbolos como un traductor. «Un número aumentado en 5» $= x + 5$. «El triple» = 3x. «Es» = el signo igual. Luego resuelve y pregúntate si la respuesta tiene sentido (no puede haber −3 personas).
# 
# ### Desarrollo
# **Método (4 pasos).** (1) Definir la incógnita; (2) traducir el texto a una ecuación; (3) resolver; (4) verificar que la respuesta cumpla el enunciado y tenga sentido.
# 
# **Ejemplo resuelto.** La suma de dos números es $45$ y uno es el doble del otro: $x+2x=45\Rightarrow x=15$; los números son $15$ y $30$ ($15+30=45$ ✓).
# 

# ### Otro ejemplo
# 
# La suma de dos números es 45 y uno es el doble del otro: x + 2x = 45 ⇒ x = 15 y 30.

# ### Problema de autoevaluación
# Un padre tiene 40 años y su hijo 10. ¿En cuántos años el padre tendrá el doble de la edad del hijo?
# - A) 10
# - B) 15
# - C) 20
# - D) 25
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 40 + x = 2(10 + x) ⇒ $40 + x = 20 + 2x$ ⇒ $x = 20$.
# 
# </details>

# ## 2.13 · Sistemas de inecuaciones y programación lineal
# 
# ### Idea intuitiva
# Las restricciones (presupuesto, tiempo, material) dibujan una zona en el plano donde las soluciones están permitidas. La mejor solución, la de mayor ganancia o menor costo, siempre está en una esquina de esa zona. Solo hay que probar las esquinas.
# 
# ### Desarrollo
# **Definición.** Un sistema de inecuaciones determina una **región factible** en el plano. En **programación lineal** se optimiza una función objetivo $z=ax+by$ sobre esa región.
# 
# **Teorema.** Si la región factible es acotada, el máximo y el mínimo de $z$ se alcanzan en **vértices**.
# 
# **Ejemplo resuelto.** Maximizar $z=3x+2y$ con $x+y\le4,\ x\le3,\ x,y\ge0$. Vértices: $(0,0)\to0$; $(3,0)\to9$; $(3,1)\to11$; $(0,4)\to8$. El máximo es $z=11$ en $(3,1)$.
# 
# ### Resultados y fórmulas
# 
# - Evalúa z en cada vértice de la región factible
# 

# ### Otro ejemplo
# 
# Maximizar z = 3x + 2y con x + y ≤ 4, x ≤ 3, x, y $\ge 0$.
# 
# Vértices: (0,0)→0;
# 
# $$\displaystyle (3{,}0) \to 9$$
# 
# $$\displaystyle (3{,}1) \to 11$$
# 
# $$\displaystyle (0{,}4) \to 8$$
# 
# Máximo z = 11 en (3, 1).

# ### Problema de autoevaluación
# En un problema de programación lineal, ¿dónde se encuentra la solución óptima?
# - A) En el centro de la región
# - B) En un vértice de la región factible
# - C) Fuera de la región
# - D) En el origen siempre
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Teorema fundamental de la programación lineal.
# 
# </details>

# ## 2.14 · Problemas de optimización: transporte y dieta
# 
# ### Idea intuitiva
# Problema de la dieta: quieres comer suficiente proteína gastando lo menos posible. Problema del transporte: llevar productos de varias bodegas a varias tiendas con el menor costo. Los dos se resuelven con programación lineal.
# 
# ### Desarrollo
# **Modelos.** *Dieta:* minimizar el costo cumpliendo mínimos de nutrientes. *Transporte:* minimizar el costo de llevar productos de orígenes a destinos respetando oferta y demanda. En ambos: variables $\ge0$, restricciones lineales y función objetivo lineal.
# 
# **Ejemplo resuelto (dieta).** Alimento A: $\$2$ y $3$ g de proteína; B: $\$3$ y $5$ g. Se necesitan $\ge15$ g: minimizar $2x+3y$ con $3x+5y\ge15$. Vértices: $(5,0)\to10$ y $(0,3)\to9$. Lo más barato son $3$ unidades de B ($\$9$).
# 
# #### 💬 Conversación de estudio: «Despejar la incógnita»
# 
# **Tutora Andrea:** Un taxi cobra 1,50 USD de arranque más 0,40 por kilómetro. Pagué 7,50. ¿Cuántos kilómetros?
# 
# **Alumno Fabián:** 1,5 + 0,4x = 7,5 → 0,4x = 6 → x = 15 km.
# 
# **Andrea:** Ahora x² − 4x − 5 > 0.
# 
# **Fabián:** Factorizo: (x − 5)(x + 1) > 0; es positivo cuando x < −1 o x > 5.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Variables } \ge 0$$
# - restricciones de recursos
# - función objetivo lineal
# 

# ### Otro ejemplo
# 
# Dieta: alimento A (\$2, 3 g de proteína) y B (\$3, 5 g).
# 
# Necesito ≥ 15 g: min 2x + 3y con 3x + 5y ≥ 15.
# 
# Vértices (5,0)→10, (0,3)→9.
# 
# Lo más barato: 3 unidades de B.

# ### Problema de autoevaluación
# Una fábrica gana \$40 por mesa y \$30 por silla. Si z representa la ganancia, la función objetivo es:
# - A) $z = 30x + 40y$
# - B) $z = 40x + 30y$
# - C) z = 70(x + y)
# - D) $z = 40x - 30y$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Con x = mesas e y = sillas: $z = 40x + 30y$.
# 
# </details>

# # Bloque 3

# ## 3.1 · Concepto de función, dominio y recorrido
# 
# ### Idea intuitiva
# Una función es una máquina: metes un número y sale otro, siempre el mismo para la misma entrada. El dominio es lo que la máquina acepta (no puede dividir entre cero ni sacar raíz de negativos); el recorrido es todo lo que puede salir.
# 
# ### Desarrollo
# **Definición.** Una **función** $f:A\to B$ asigna a cada $x\in A$ (variable independiente) **un único** $y=f(x)\in B$ (variable dependiente). El **dominio** es el conjunto de $x$ permitidos; el **recorrido** (rango), el conjunto de valores $y$ que se obtienen. *Prueba de la recta vertical:* si alguna vertical corta la gráfica dos veces, no es función.
# 
# **Restricciones del dominio.** Denominador $\neq0$; radicando de raíz de índice par $\ge0$; argumento del logaritmo $>0$.
# 
# **Ejemplo resuelto.** $f(x)=\sqrt{x-3}$: se exige $x-3\ge0$, dominio $[3,\infty)$, recorrido $[0,\infty)$. Para $g(x)=\dfrac1{x-2}$: dominio $\mathbb R-\{2\}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Restricciones del dominio:}\ \text{denominador } \ne 0$$
# 
# $$\displaystyle \text{radicando de raíz par } \ge 0$$
# 
# $$\displaystyle \text{argumento del logaritmo } > 0$$
# 

# ### Otro ejemplo
# 
# f(x) = √(x − 3): dominio [3, $\infty$), recorrido [0, $\infty$).
# 
# g(x) = 1/(x − 2): dominio ℝ − {2}.

# ### Problema de autoevaluación
# ¿Cuál es el dominio de f(x) = 1/√(4 − x)?
# - A) $x < 4$
# - B) $x \le 4$
# - C) $x > 4$
# - D) $x \ne 4$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $4 - x > 0$ (estrictamente, porque está en el denominador) ⇒ $x < 4$.
# 
# </details>

# ## 3.2 · Funciones lineales y afines
# 
# ### Idea intuitiva
# Una función lineal es una línea recta. La pendiente dice qué tan empinada es: si pagas \$2 por cada kg de manzanas, cada kg extra sube el precio \$2. El corte con el eje y es lo que pagas aunque no compres nada (por ejemplo, la bolsa).
# 
# ### Desarrollo
# **Definición.** Una función **afín** es $f(x)=mx+b$: su gráfica es una recta con pendiente $m$ y corte $b$ con el eje $y$. Si $m>0$ crece; si $m<0$ decrece; si $m=0$ es constante. Es **lineal** si $b=0$.
# 
# $$m=\frac{y_2-y_1}{x_2-x_1},\qquad y-y_1=m(x-x_1).$$
# 
# **Ejemplo resuelto.** Recta por $(1,3)$ y $(3,7)$: $m=\frac{7-3}{3-1}=2$; $y-3=2(x-1)\Rightarrow y=2x+1$. Comprobación: $2\cdot3+1=7$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle m = \frac{y_{2} - y_{1}}{x_{2} - x_{1}}$$
# 
# $$\displaystyle y - y_{1} = m(x - x_{1})$$
# 

# ### Otro ejemplo
# 
# Recta por (1, 3) y (3, 7): m = 4/2 $= 2$;
# 
# $$\displaystyle y - 3 = 2(x - 1) \Rightarrow \text{y } = 2x + 1$$

# ### Problema de autoevaluación
# ¿Cuál es la pendiente de la recta que pasa por (−1, 4) y (2, −2)?
# - A) 2
# - B) −2
# - C) −1/2
# - D) 6
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. m = (−2 − 4)/(2 − (−1)) = −6/3 $= - 2$.
# 
# </details>

# ## 3.3 · Funciones definidas a trozos
# 
# ### Idea intuitiva
# Son funciones con reglas distintas según el tramo, como las tarifas del taxi: un precio fijo los primeros kilómetros y otro precio por cada kilómetro extra. Para calcular, primero ves en qué tramo estás.
# 
# ### Desarrollo
# **Definición.** Una función **a trozos** usa fórmulas distintas en distintos intervalos:
# 
# $$f(x)=\begin{cases}f_1(x),&x<a\\f_2(x),&x\ge a\end{cases}$$
# 
# Para evaluar, primero se identifica el intervalo al que pertenece $x$.
# 
# **Ejemplo resuelto (tarifa de taxi).** $T(d)=\begin{cases}1{,}50,&d\le1\\1{,}50+0{,}40(d-1),&d>1\end{cases}$. Para $d=6$: $1{,}50+0{,}40\cdot5=\$3{,}50$.
# 
# **Observación.** Es **continua** en $x=a$ si ambas fórmulas dan el mismo valor allí.
# 
# ### Resultados y fórmulas
# 
# - f(x) = { f₁(x) si x < a; f₂(x) si x ≥ a }
# 

# ### Otro ejemplo
# 
# Tarifa de taxi: \$1,50 si d ≤ 1 km;
# 
# \$1,50 + 0,40(d − 1) si d > 1.
# 
# Para 6 km: 1,50 + 2,00 = \$3,50.

# ### Problema de autoevaluación
# Si f(x) = x² para $x < 0$ y $f(x) = 2x + 1$ para $x \ge 0$, ¿cuánto vale $f(- 3) + f(2)$?
# - A) 14
# - B) 4
# - C) 10
# - D) −4
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $f(- 3) = 9$ y $f(2) = 5$; total 14.
# 
# </details>

# ## 3.4 · Funciones cuadráticas y parábolas
# 
# ### Idea intuitiva
# La parábola es la forma que hace una pelota lanzada: sube, llega a un punto más alto (el vértice) y baja. Si el número frente a $x^{2}$ es negativo, la U está boca abajo y tiene un máximo; si es positivo, tiene un mínimo.
# 
# ### Desarrollo
# **Definición.** $f(x)=ax^2+bx+c$ ($a\neq0$) tiene por gráfica una **parábola**: abre hacia arriba si $a>0$ (mínimo) y hacia abajo si $a<0$ (máximo). Su vértice es
# 
# $$V\left(-\frac b{2a},\ f\!\left(-\frac b{2a}\right)\right),\qquad \text{forma canónica: } f(x)=a(x-h)^2+k .$$
# 
# **Ejemplo resuelto.** $f(x)=x^2-4x+3$: $x_v=\frac{4}{2}=2$, $f(2)=-1$, vértice $V(2,-1)$. Raíces: $x^2-4x+3=(x-1)(x-3)=0\Rightarrow x=1,3$. Corte con $y$: $f(0)=3$. La parábola es simétrica respecto de la recta $x=2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Vértice:}\ x = - \frac{b}{2a}, \text{y } = f(- \frac{b}{2a})$$
# 
# $$\displaystyle \text{Forma canónica:}\ f(x) = a\left(x - h\right)^{2} + k$$
# 

# ### Otro ejemplo
# 
# f(x) = x² − 4x + 3: vértice x = 2, f(2) = −1 ⇒ V(2, −1).
# 
# Raíces $x = 1$ y $x = 3$.
# 
# Corte en y: 3.

# ### Problema de autoevaluación
# ¿Cuál es el vértice de f(x) = −2x² + 8x − 5?
# - A) (2, 3)
# - B) (−2, 3)
# - C) (2, −5)
# - D) (4, −5)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. x = −8/(−4) $= 2; f(2) = - 8 + 16 - 5 = 3$.
# 
# </details>

# ## 3.5 · Funciones potencia, raíz y valor absoluto
# 
# ### Idea intuitiva
# La raíz cuadrada crece rápido al inicio y luego cada vez más lento, como aprender algo nuevo. El valor absoluto hace una V porque convierte los negativos en positivos. Las potencias crecen más rápido cuanto mayor es el exponente.
# 
# ### Desarrollo
# **Definiciones.** Potencia: $f(x)=x^n$. Raíz cuadrada: $f(x)=\sqrt x$ (dominio $x\ge0$, empieza en el origen). Valor absoluto: $f(x)=|x|$, con forma de V y vértice en $(0,0)$.
# 
# **Ejemplo resuelto.** $f(x)=|x-2|+1$ es la V desplazada $2$ unidades a la derecha y $1$ hacia arriba: vértice $(2,1)$, recorrido $[1,\infty)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sqrt{x} \text{definida para } x \ge 0$$
# 
# $$\displaystyle |x| \ge 0 \text{siempre}$$
# 

# ### Otro ejemplo
# 
# f(x) = |x − 2| + 1 es una V con vértice en (2, 1).

# ### Problema de autoevaluación
# ¿Cuál es el recorrido de f(x) = |x| − 3?
# - A) [−3, $\infty$)
# - B) [3, $\infty$)
# - C) ℝ
# - D) (−3, $\infty$)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. |x| $\ge 0$ ⇒ |x| $- 3 \ge - 3$.
# 
# </details>

# ## 3.6 · Traslaciones de funciones
# 
# ### Idea intuitiva
# Mover una gráfica es como mover una foto en la pared. Sumar afuera la sube; restar la baja. Lo de adentro del paréntesis funciona al revés: (x $- 3$) la mueve 3 a la derecha, aunque veas un menos.
# 
# ### Desarrollo
# **Reglas de traslación y reflexión** (dada $y=f(x)$):
# 
# | Transformación | Efecto |
# |---|---|
# | $f(x)+k$ | sube $k$ |
# | $f(x-h)$ | se mueve $h$ a la derecha |
# | $f(x+h)$ | se mueve $h$ a la izquierda |
# | $-f(x)$ | refleja en el eje $x$ |
# | $f(-x)$ | refleja en el eje $y$ |
# | $a\,f(x)$ | estira (si $|a|>1$) o comprime verticalmente |
# 
# **Ejemplo resuelto.** $y=(x-3)^2+2$ es $y=x^2$ desplazada $3$ a la derecha y $2$ hacia arriba; vértice $(3,2)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle y = a \cdot f(x - h) + k: \text{desplaza } h \text{horizontal } \text{y } k \text{vertical}$$
# 

# ### Otro ejemplo
# 
# y = (x − 3)² + 2 es la parábola y = x² movida 3 a la derecha y 2 hacia arriba.

# ### Problema de autoevaluación
# La gráfica de y $= \sqrt{x + 4} - 1$ se obtiene de y $= \sqrt{x}$ moviéndola:
# - A) 4 a la derecha y 1 abajo
# - B) 4 a la izquierda y 1 abajo
# - C) 4 a la izquierda y 1 arriba
# - D) 1 a la izquierda y 4 abajo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $x + 4$ mueve a la izquierda; −1 baja.
# 
# </details>

# ## 3.7 · Operaciones y composición de funciones
# 
# ### Idea intuitiva
# Componer funciones es encadenar máquinas: la salida de una es la entrada de la otra. Primero una exprimidora (manzana → jugo) y luego una licuadora (jugo → batido). El orden importa: no es lo mismo exprimir y licuar que licuar y exprimir.
# 
# ### Desarrollo
# **Definiciones.** $(f+g)(x)=f(x)+g(x)$, $(fg)(x)=f(x)g(x)$, $\left(\frac fg\right)(x)=\frac{f(x)}{g(x)}$ con $g(x)\ne0$. La **composición** es $(f\circ g)(x)=f(g(x))$: primero se aplica $g$ y luego $f$. En general $f\circ g\neq g\circ f$.
# 
# **Ejemplo resuelto.** $f(x)=2x+1$, $g(x)=x^2$:
# 
# $$f(g(x))=2x^2+1,\qquad g(f(x))=(2x+1)^2=4x^2+4x+1 .$$
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle (f \circ g)(x) = f(g(x))$$
# 
# $$\displaystyle \text{en general } f \circ g \ne g \circ f$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle f(x) = 2x + 1, g(x) = x^{2}$$
# 
# $$\displaystyle f(g(x)) = 2x^{2} + 1$$
# 
# $$\displaystyle g(f(x)) = \left(2x + 1\right)^{2}$$

# ### Problema de autoevaluación
# Si f(x) = x + 3 y $g(x) = 2x$, ¿cuánto vale (f ∘ g)(4)?
# - A) 11
# - B) 14
# - C) 8
# - D) 10
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $g(4) = 8; f(8) = 11$.
# 
# </details>

# ## 3.8 · Funciones inyectivas, sobreyectivas, biyectivas e inversa
# 
# ### Idea intuitiva
# La inversa deshace lo que hizo la función, como el botón «deshacer». Si f convierte dólares en euros, $f^{-1}$ convierte euros en dólares. Solo existe si a cada salida le corresponde una única entrada.
# 
# ### Desarrollo
# **Definiciones.** $f$ es **inyectiva** si $x_1\neq x_2\Rightarrow f(x_1)\neq f(x_2)$ (prueba de la recta horizontal); **sobreyectiva** si su recorrido es todo el conjunto de llegada; **biyectiva** si es ambas. Solo las biyectivas tienen **inversa** $f^{-1}$, que cumple $f(f^{-1}(x))=x$ y cuya gráfica es simétrica a la de $f$ respecto a $y=x$.
# 
# **Cálculo.** Se escribe $y=f(x)$, se despeja $x$ y se intercambian los nombres.
# 
# **Ejemplo resuelto.** $f(x)=3x-6$: $y=3x-6\Rightarrow x=\frac{y+6}{3}$, luego $f^{-1}(x)=\frac{x+6}{3}$. Comprobación: $f(f^{-1}(x))=3\cdot\frac{x+6}{3}-6=x$ ✓.
# 
# ### Resultados y fórmulas
# 
# - Para hallar f⁻¹: cambia y por x y despeja
# $$\displaystyle f(f^{-1}(x)) = x$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle f(x) = 3x - 6 \Rightarrow x = 3y - 6 \Rightarrow \text{y } = \frac{x + 6}{3}$$
# 
# $$\displaystyle Así f^{-1}(x) = \frac{x + 6}{3}$$

# ### Problema de autoevaluación
# ¿Cuál es la inversa de f(x) = (2x − 1)/5?
# - A) (5x + 1)/2
# - B) (5x − 1)/2
# - C) 5/(2x − 1)
# - D) (2x + 1)/5
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. x = (2y − 1)/5 ⇒ $5x = 2y - 1$ ⇒ y = (5x + 1)/2.
# 
# </details>

# ## 3.9 · Funciones exponenciales
# 
# ### Idea intuitiva
# El crecimiento exponencial es multiplicar una y otra vez. Una bacteria que se duplica cada hora: 1, 2, 4, 8, 16… al principio parece lento y de pronto explota. Así crecen los ahorros con interés compuesto y los contagios.
# 
# ### Desarrollo
# **Definición.** $f(x)=a^x$ con $a>0,\ a\neq1$. Si $a>1$ crece; si $0<a<1$ decrece. Siempre pasa por $(0,1)$ y es positiva. El número $e\approx2{,}718$ da el crecimiento continuo.
# 
# $$a^xa^y=a^{x+y},\qquad N(t)=N_0(1+r)^t,\qquad N(t)=N_0e^{kt}.$$
# 
# **Ejemplo resuelto.** Una población de $1000$ bacterias se duplica cada hora: $N(t)=1000\cdot2^t$. A las $5$ h: $1000\cdot32=32\,000$.
# 
# ### Resultados y fórmulas
# 
# - aˣ
# $$\displaystyle a^{y} = a^{x+y}$$
# $$\displaystyle \text{Crecimiento:}\ N(t) = N_{0} \cdot \left(1 + r\right)^{t}$$
# $$\displaystyle N(t) = N_{0} \cdot e^{kt}$$
# 

# ### Otro ejemplo
# 
# Una población de 1000 bacterias se duplica cada hora: N(t) = 1000·2ᵗ.
# 
# En 5 h: 32 000.

# ### Problema de autoevaluación
# Resuelve $2^{x+1} = 32$
# - A) $x = 4$
# - B) $x = 5$
# - C) $x = 6$
# - D) $x = 16$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $32 = 2^{5}$ ⇒ $x + 1 = 5$ ⇒ $x = 4$.
# 
# </details>

# ## 3.10 · Funciones logarítmicas
# 
# ### Idea intuitiva
# El logaritmo es la pregunta inversa a la potencia: ¿cuántas veces debo multiplicar 2 para llegar a 8? Tres veces, entonces $\log _{2}8 = 3$. Sirve para medir cosas que crecen enormemente, como los sismos en la escala de Richter.
# 
# ### Desarrollo
# **Definición.** El logaritmo es la inversa de la exponencial:
# 
# $$\log_a x=y\iff a^y=x\quad(x>0).$$
# 
# $\log$ sin base es base $10$ y $\ln$ es base $e$. Propiedades:
# 
# $$\begin{gathered}\log(xy)=\log x+\log y,\qquad \log\frac xy=\log x-\log y \\ \log x^n=n\log x,\qquad \log_a x=\frac{\ln x}{\ln a}.\end{gathered}$$
# 
# **Ejemplo resuelto.** $\log_28=3$ porque $2^3=8$; $\log1000=3$; $\ln e=1$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \log\left(xy\right) = \log x + \log y$$
# 
# $$\displaystyle \log\left(\frac{x}{y}\right) = \log x - \log y$$
# 
# $$\displaystyle \log\left(x^{n}\right) = n \cdot \log x$$
# 
# $$\displaystyle \log _{a}(x) = \ln x / \ln a$$
# 

# ### Otro ejemplo
# 
# $\log _{2}8 = 3$ porque $2^{3} = 8$.
# 
# $$\displaystyle \log 1000 = 3$$
# 
# $$\displaystyle \ln e = 1$$

# ### Problema de autoevaluación
# ¿Cuánto vale $\log _{3}81 - \log _{5}$ 25?
# - A) 2
# - B) 4
# - C) 6
# - D) 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\log _{3}81 = 4$ y $\log _{5}25 = 2; 4 - 2 = 2$.
# 
# </details>

# ## 3.11 · Ecuaciones exponenciales y logarítmicas
# 
# ### Idea intuitiva
# Si la incógnita está en el exponente, intenta escribir ambos lados con la misma base (8 $= 2^{3}$) e iguala exponentes. Si no se puede, aplica logaritmo a los dos lados para bajar el exponente.
# 
# ### Desarrollo
# **Método.** *Exponenciales:* igualar bases o aplicar logaritmo a ambos lados. *Logarítmicas:* usar propiedades para dejar un solo logaritmo y pasar a forma exponencial; luego **comprobar** que los argumentos sean positivos.
# 
# **Ejemplo resuelto.**
# 
# $$\log_2(x+3)+\log_2(x-3)=4\Rightarrow\log_2(x^2-9)=4\Rightarrow x^2-9=16\Rightarrow x=\pm5 .$$
# 
# Solo sirve $x=5$ (con $x=-5$ el argumento $x-3$ es negativo).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{f(x)} = a^{g(x)} \Rightarrow f(x) = g(x)$$
# 
# $$\displaystyle \log _{a}(f(x)) = b \Rightarrow f(x) = a^{b}$$
# 

# ### Otro ejemplo
# 
# log₂(x + 3) + log₂(x − 3) = 4 ⇒ log₂(x² − 9) = 4 ⇒ x² − 9 = 16 ⇒ x = 5 (x = −5 no sirve).

# ### Problema de autoevaluación
# Resuelve log(x) + log(x − 3) = 1
# - A) $x = 5$
# - B) $x = - 2$
# - C) $x = 5$ y $x = - 2$
# - D) $x = 10$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. x(x − 3) = 10 ⇒ $x^{2} - 3x - 10 = 0$ ⇒ $x = 5$ o −2; solo $x = 5$ tiene argumentos positivos.
# 
# </details>

# ## 3.12 · Modelos matemáticos con funciones
# 
# ### Idea intuitiva
# Un modelo es una fórmula que imita la realidad. La altura de una pelota se modela con una parábola; el dinero en el banco, con una exponencial; el costo de un taxi, con una recta. Elegir el modelo correcto es la mitad del problema.
# 
# ### Desarrollo
# **Idea.** Un **modelo** traduce un fenómeno a una función: lineal (costo fijo + variable), cuadrática (trayectorias, áreas, ingresos), exponencial (poblaciones, interés), logarítmica (escalas de sismos y sonido). Ganancia $=$ Ingreso $-$ Costo; Ingreso $=$ precio $\times$ cantidad.
# 
# **Ejemplo resuelto.** Una pelota lanzada: $h(t)=-5t^2+20t$. El máximo está en $t=-\frac{20}{2(-5)}=2$ s: $h(2)=-20+40=20$ m. Cae cuando $h=0$: $-5t(t-4)=0\Rightarrow t=4$ s.
# 
# #### 💬 Conversación de estudio: «Funciones y modelos»
# 
# **Profesor Víctor:** Una función asigna a cada entrada una sola salida. Si f(x) = 2x + 3, ¿cuánto es f(4)?
# 
# **Alumna Daniela:** 2·4 + 3 = 11.
# 
# **Víctor:** ¿Cuál es el dominio de g(x) = √(x − 2)?
# 
# **Daniela:** Que x − 2 sea mayor o igual que cero: x ≥ 2.
# 
# **Víctor:** ¿Y la inversa de f?
# 
# **Daniela:** y = 2x + 3 → x = (y − 3)/2, así que f⁻¹(x) = (x − 3)/2. Solo existe si la función es biyectiva.
# 
# **Víctor:** Muy bien. Y si una población se duplica cada hora, ¿qué modelo usas?
# 
# **Daniela:** Uno exponencial: P(t) = P₀·2ᵗ; el logaritmo me sirve para despejar el tiempo.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Ganancia } = \text{Ingreso } - \text{Costo}$$
# 
# $$\displaystyle \text{Ingreso } = \text{precio } \times \text{cantidad}$$
# 

# ### Otro ejemplo
# 
# Una pelota lanzada: h(t) = −5t² + 20t.
# 
# Altura máxima en t = 2 s: h = 20 m.
# 
# Cae al suelo en t = 4 s.

# ### Problema de autoevaluación
# Si el ingreso es $I(x) = - x^{2} + 60x$, ¿qué cantidad x maximiza el ingreso?
# - A) 20
# - B) 30
# - C) 60
# - D) 900
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Vértice: x = −60/(−2) $= 30$.
# 
# </details>

# # Bloque 4

# ## 4.1 · Sucesiones y patrones
# 
# ### Idea intuitiva
# Una sucesión es una fila de números con un patrón, como los asientos numerados de un teatro. El término general es la regla que te dice qué número está en cualquier asiento sin tener que contarlos todos.
# 
# ### Desarrollo
# **Definición.** Una **sucesión** es una lista ordenada $a_1,a_2,a_3,\ldots$; el **término general** $a_n$ es la fórmula que da cada término según su posición $n$.
# 
# **Ejemplos resueltos.** $1,4,9,16,\ldots\Rightarrow a_n=n^2$. $2,5,8,11,\ldots$: la diferencia es $3$ y $a_1=2$, así que $a_n=3n-1$.
# 
# **Método.** Se estudian las diferencias o los cocientes entre términos consecutivos para descubrir la regla.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a_{n} = \text{fórmula en función de } n$$
# 

# ### Otro ejemplo
# 
# 1, 4, 9, 16, ...
# 
# $$\displaystyle \Rightarrow a_{n} = n^{2}$$
# 
# 2, 5, 8, 11, ...
# 
# $$\displaystyle \Rightarrow a_{n} = 3n - 1$$

# ### Problema de autoevaluación
# ¿Cuál es el término general de 1/2, 2/3, 3/4, 4/5, ...?
# - A) n/(n + 1)
# - B) (n + 1)/n
# - C) 1/n
# - D) n/2
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Numerador n y denominador $n + 1$.
# 
# </details>

# ## 4.2 · Progresiones aritméticas
# 
# ### Idea intuitiva
# Progresión aritmética: sumas siempre lo mismo. Si ahorras \$5 la primera semana, \$10 la segunda, \$15 la tercera… Para sumar muchos términos, empareja el primero con el último: siempre dan lo mismo, como hizo Gauss para sumar del 1 al 100.
# 
# ### Desarrollo
# **Definición.** En una **progresión aritmética** cada término se obtiene sumando una diferencia constante $d$:
# 
# $$a_n=a_1+(n-1)d,\qquad S_n=\frac{n(a_1+a_n)}{2}.$$
# 
# **Demostración de $S_n$.** Escribiendo la suma y su inversa, cada par $a_k+a_{n+1-k}$ vale $a_1+a_n$ y hay $n$ pares, de modo que $2S_n=n(a_1+a_n)$.
# 
# **Ejemplo resuelto.** $5,9,13,\ldots$: $d=4$, $a_{20}=5+19\cdot4=81$, $S_{20}=\frac{20(5+81)}{2}=860$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a_{n} = a_{1} + (n - 1)d$$
# 
# $$\displaystyle S_{n} = \frac{n(a_{1} + a_{n})}{2}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 5, 9, 13, ...: d = 4$$
# 
# $$\displaystyle a_{20} = 5 + 19 \cdot 4 = 81$$
# 
# $$\displaystyle S_{20} = \frac{20(5 + 81)}{2} = 860$$

# ### Problema de autoevaluación
# ¿Cuánto suman los números del 1 al 100?
# - A) 5000
# - B) 5050
# - C) 5100
# - D) 10 100
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. S = 100(1 + 100)/2 $= 5050$.
# 
# </details>

# ## 4.3 · Progresiones geométricas
# 
# ### Idea intuitiva
# Progresión geométrica: multiplicas siempre por lo mismo. Si cada persona comparte un mensaje con 3 amigos: 1, 3, 9, 27… Crece muchísimo. Si multiplicas por un número menor que 1 (como 1/2), los términos se achican y su suma total llega a un límite.
# 
# ### Desarrollo
# **Definición.** En una **progresión geométrica** cada término se obtiene multiplicando por una razón constante $r$:
# 
# $$a_n=a_1r^{\,n-1},\qquad S_n=a_1\frac{r^n-1}{r-1}\ (r\neq1),\qquad S_\infty=\frac{a_1}{1-r}\ (|r|<1).$$
# 
# **Ejemplo resuelto.** $3,6,12,24,\ldots$: $r=2$, $a_8=3\cdot2^7=384$, $S_8=3\cdot\frac{2^8-1}{1}=765$. Para $r=\frac12$ y $a_1=1$: $S_\infty=\frac1{1-\frac12}=2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a_{n} = a_{1} \cdot r^{n-1}$$
# 
# $$\displaystyle S_{n} = \frac{a_{1}(r^{n} - 1)}{r - 1}$$
# 
# $$\displaystyle S\infty = \frac{a_{1}}{1 - r}, |r| < 1$$
# 
# $$\displaystyle \text{Producto } P_{n} = \sqrt{\left(a_{1} \cdot a_{n}\right)^{n}}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 3, 6, 12, 24, ...: r = 2$$
# 
# $$\displaystyle a_{8} = 3 \cdot 2^{7} = 384$$
# 
# $$\displaystyle S_{8} = \frac{3(2^{8} - 1)}{1} = 765$$

# ### Problema de autoevaluación
# ¿Cuánto vale la suma infinita 8 + 4 + 2 + 1 + ...?
# - A) 15
# - B) 16
# - C) 20
# - D) Infinito
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. a₁ = 8, r = 1/2: S∞ = 8/(1/2) $= 16$.
# 
# </details>

# ## 4.4 · Series, binomio de Newton y recurrencias
# 
# ### Idea intuitiva
# Una serie es la suma de una sucesión. El binomio de Newton desarrolla (a + b)ⁿ sin multiplicar a mano usando el triángulo de Pascal. Una recurrencia calcula cada término con los anteriores, como Fibonacci: 1, 1, 2, 3, 5, 8…
# 
# ### Desarrollo
# **Definiciones.** Una **serie** es la suma de los términos de una sucesión; **converge** si esa suma tiende a un número. Una **recurrencia** define cada término con los anteriores, como Fibonacci: $F_n=F_{n-1}+F_{n-2}$. El **binomio de Newton**:
# 
# $$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k .$$
# 
# **Ejemplo resuelto.** $(x+2)^3=x^3+3x^2\cdot2+3x\cdot4+8=x^3+6x^2+12x+8$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(a + b\right)^{n} = \sum C(n,k) \cdot a^{n-k} \cdot b^{k}$$
# 
# $$\displaystyle \text{Término k+1:}\ C(n,k) \cdot a^{n-k} \cdot b^{k}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \left(x + 2\right)^{3} = x^{3} + 3 \cdot x^{2} \cdot 2 + 3 \cdot x \cdot 4 + 8 = x^{3} + 6x^{2} + 12x + 8$$

# ### Problema de autoevaluación
# ¿Cuál es el coeficiente de $x^{2}$ en (x + 1)⁵?
# - A) 5
# - B) 10
# - C) 15
# - D) 20
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $C(5{,}3) \cdot x^{2} \cdot 1^{3} = 10x^{2}$.
# 
# </details>

# ## 4.5 · Interés simple y compuesto
# 
# ### Idea intuitiva
# En el interés simple ganas siempre lo mismo cada año, sobre lo que pusiste al inicio. En el compuesto, los intereses se suman al capital y también ganan intereses: es como una bola de nieve que crece más rápido cuanto más rueda.
# 
# ### Desarrollo
# **Definiciones.** *Interés simple:* los intereses se calculan siempre sobre el capital inicial. *Compuesto:* los intereses se suman al capital y producen nuevos intereses.
# 
# $$M_{\text{simple}}=C(1+it),\qquad M_{\text{comp}}=C(1+i)^t,\qquad M=C\left(1+\frac in\right)^{nt}\ (n\text{ capitalizaciones al año}).$$
# 
# **Ejemplo resuelto.** $\$1000$ al $10\%$ anual durante $3$ años: simple $1000(1+0{,}3)=\$1300$; compuesto $1000\cdot1{,}1^3=\$1331$. El compuesto crece exponencialmente; el simple, linealmente.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Simple:}\ M = C(1 + i \cdot t)$$
# 
# $$\displaystyle \text{Compuesto:}\ M = C\left(1 + i\right)^{t}$$
# 
# $$\displaystyle \text{Compuesto n veces al año:}\ M = C\left(1 + \frac{i}{n}\right)^{nt}$$
# 

# ### Otro ejemplo
# 
# \$1000 al 10% anual por 3 años.
# 
# Simple: 1000(1 + 0,3) = \$1300.
# 
# Compuesto: 1000·1,1³ = \$1331.

# ### Problema de autoevaluación
# ¿Cuánto se tiene al invertir \$2000 al 5% compuesto anual durante 2 años?
# - A) \$2200
# - B) \$2205
# - C) \$2100
# - D) \$2210
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $2000 \cdot 1{,}05^{2} = 2000 \cdot 1{,}1025 = 2205$.
# 
# </details>

# ## 4.6 · Modelos de crecimiento y decrecimiento
# 
# ### Idea intuitiva
# Crecimiento: cada período aumenta un porcentaje fijo (población, ventas). Decrecimiento: disminuye un porcentaje fijo (un auto que pierde valor, un medicamento que se elimina del cuerpo). La vida media es el tiempo en que algo se reduce a la mitad.
# 
# ### Desarrollo
# **Modelos.** Crecimiento exponencial: una cantidad aumenta un porcentaje fijo por período. Decrecimiento: disminuye un porcentaje fijo (depreciación, desintegración radiactiva). La **vida media** $T$ es el tiempo en que la cantidad se reduce a la mitad.
# 
# $$N(t)=N_0(1+r)^t,\qquad N(t)=N_0(1-r)^t,\qquad N(t)=N_0\left(\tfrac12\right)^{t/T}.$$
# 
# **Ejemplo resuelto.** Un auto de $\$20\,000$ se deprecia $15\%$ anual: en $2$ años vale $20\,000\cdot0{,}85^2=\$14\,450$.
# 
# #### 💬 Conversación de estudio: «Patrones que crecen»
# 
# **Profesora Lorena:** En una progresión aritmética con a₁ = 3 y diferencia d = 4, ¿cuánto vale a₁₀?
# 
# **Alumno Sebas:** a₁₀ = a₁ + 9d = 3 + 36 = 39.
# 
# **Lorena:** ¿Y la suma de los diez primeros términos?
# 
# **Sebas:** S = n(a₁ + a₁₀)/2 = 10·(3 + 39)/2 = 210.
# 
# **Lorena:** Ahora una geométrica con a₁ = 2 y razón 3.
# 
# **Sebas:** a₅ = 2·3⁴ = 162. Y el interés compuesto es geométrico: C(1 + i)ⁿ, mientras que el simple crece en forma aritmética.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle N(t) = N_{0}\left(1 + r\right)^{t}$$
# 
# $$\displaystyle N(t) = N_{0}\left(1 - r\right)^{t}$$
# 
# $$\displaystyle N(t) = N_{0}\left(\frac{1}{2}\right)^{\frac{t}{T}}$$
# 

# ### Otro ejemplo
# 
# Un auto de \$20 000 se deprecia 15% anual.
# 
# En 2 años vale 20 000·0,85² = \$14 450.

# ### Problema de autoevaluación
# Una sustancia tiene vida media de 5 años. De 80 g, ¿cuánto queda en 15 años?
# - A) 40 g
# - B) 20 g
# - C) 10 g
# - D) 5 g
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 15 años $= 3$ vidas medias: $80 \to 40 \to 20 \to 10 g$.
# 
# </details>

# # Bloque 5

# ## 5.1 · Ángulos y unidades angulares
# 
# ### Idea intuitiva
# Un ángulo mide cuánto se abre algo, como las manecillas de un reloj o una puerta. Una vuelta completa son $360^\circ$ o $2\pi$ radianes. Media vuelta son $180^\circ , \pi$ radianes. Los radianes miden el ángulo con la longitud del arco.
# 
# ### Desarrollo
# **Definición.** Un **ángulo** mide la abertura entre dos semirrectas con un vértice común. Unidades: **grados sexagesimales** (vuelta $=360^\circ$), **radianes** (vuelta $=2\pi$ rad) y **centesimales** (vuelta $=400^g$). Un radián es el ángulo cuyo arco mide igual que el radio.
# 
# $$\pi\ \text{rad}=180^\circ,\qquad \text{rad}=\text{grados}\cdot\frac{\pi}{180},\qquad \text{grados}=\text{rad}\cdot\frac{180}{\pi}.$$
# 
# Complementarios suman $90^\circ$; suplementarios, $180^\circ$.
# 
# **Ejemplo resuelto.** $60^\circ=60\cdot\frac\pi{180}=\frac\pi3$ rad; $\ \frac{3\pi}4$ rad $=\frac{3\cdot180}{4}=135^\circ$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \pi \text{rad } = 180^\circ$$
# 
# $$\displaystyle \text{rad } = \text{grados } \times \frac{\pi }{180}$$
# 
# $$\displaystyle \text{grados } = \text{rad } \times \frac{180}{\pi }$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 60^\circ = 60 \cdot \frac{\pi }{180} = \frac{\pi }{3} \text{rad}$$
# 
# $$\displaystyle \frac{3\pi }{4} \text{rad } = 135^\circ$$

# ### Problema de autoevaluación
# ¿Cuántos grados son $\frac{5\pi }{6}$ radianes?
# - A) $120^\circ$
# - B) $135^\circ$
# - C) $150^\circ$
# - D) $165^\circ$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\frac{5\pi }{6} \cdot \frac{180}{\pi } = 150^\circ$.
# 
# </details>

# ## 5.2 · Rectas, mediatriz, bisectriz y lugares geométricos
# 
# ### Idea intuitiva
# Las rectas paralelas son como los rieles del tren: nunca se tocan. Las perpendiculares se cruzan formando una esquina perfecta (90°). La mediatriz es la línea de puntos que están a la misma distancia de dos lugares: donde pondrías una tienda equidistante de dos casas.
# 
# ### Desarrollo
# **Definiciones.** Rectas **paralelas** no se cortan ($m_1=m_2$); **perpendiculares** se cortan a $90^\circ$ ($m_1m_2=-1$). La **mediatriz** de un segmento es el lugar geométrico de los puntos que equidistan de sus extremos (es perpendicular por el punto medio). La **bisectriz** divide un ángulo en dos iguales. Un **lugar geométrico** es el conjunto de puntos que cumplen una condición.
# 
# **Ejemplo.** La circunferencia es el lugar geométrico de los puntos a distancia $r$ de un centro. Un punto de la mediatriz de $AB$ cumple $PA=PB$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Paralelas:}\ m_{1} = m_{2}$$
# 
# $$\displaystyle \text{Perpendiculares:}\ m_{1} \cdot m_{2} = - 1$$
# 

# ### Otro ejemplo
# 
# La circunferencia es el lugar geométrico de los puntos a igual distancia (radio) de un centro.

# ### Problema de autoevaluación
# Si una recta tiene pendiente 2/3, una perpendicular tiene pendiente:
# - A) 2/3
# - B) −2/3
# - C) 3/2
# - D) −3/2
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. m₂ = −1/m₁ = −3/2.
# 
# </details>

# ## 5.3 · Triángulos: clasificación, congruencia y semejanza
# 
# ### Idea intuitiva
# Los triángulos se clasifican por sus lados (todos iguales, dos iguales o ninguno) o por sus ángulos. Sus tres ángulos siempre suman $180^\circ$. Dos triángulos semejantes son como una foto y su ampliación: la misma forma, distinto tamaño.
# 
# ### Desarrollo
# **Clasificación.** Por lados: equilátero, isósceles, escaleno. Por ángulos: acutángulo, rectángulo, obtusángulo. **Teorema:** la suma de los ángulos internos es $\alpha+\beta+\gamma=180^\circ$.
# 
# **Semejanza.** Dos triángulos son **semejantes** si tienen ángulos iguales; entonces sus lados son proporcionales con razón $k$:
# 
# $$\frac a{a'}=\frac b{b'}=\frac c{c'}=k .$$
# 
# **Ejemplo resuelto.** Un poste de $3$ m proyecta una sombra de $2$ m; un edificio, $18$ m. Los triángulos son semejantes: $\frac h{18}=\frac32\Rightarrow h=27$ m.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \alpha + \beta + \gamma = 180^\circ$$
# 
# $$\displaystyle \text{Semejanza:}\ \frac{a}{a'} = \frac{b}{b'} = \frac{c}{c'} = k$$
# 

# ### Otro ejemplo
# 
# Un poste de 3 m da una sombra de 2 m;
# 
# un edificio da 18 m de sombra.
# 
# Por semejanza: h/18 = 3/2 ⇒ h = 27 m.

# ### Problema de autoevaluación
# Un triángulo tiene ángulos de $47^\circ$ y $68^\circ$. ¿Cuánto mide el tercero?
# - A) $55^\circ$
# - B) $65^\circ$
# - C) $75^\circ$
# - D) $85^\circ$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $180 - 47 - 68 = 65^\circ$.
# 
# </details>

# ## 5.4 · Teorema de Pitágoras
# 
# ### Idea intuitiva
# En un triángulo con una esquina recta, el lado largo (hipotenusa) al cuadrado es igual a la suma de los cuadrados de los otros dos. Ejemplo: una escalera apoyada en la pared; la escalera es la hipotenusa, la pared y el piso son los catetos.
# 
# ### Desarrollo
# **Teorema de Pitágoras.** En un triángulo rectángulo de catetos $a,b$ e hipotenusa $c$:
# 
# $$c^2=a^2+b^2 .$$
# 
# *Idea de demostración:* un cuadrado de lado $a+b$ se puede dividir de dos formas con cuatro triángulos iguales; igualando las áreas restantes se obtiene $c^2=a^2+b^2$.
# 
# **Ejemplo resuelto.** Catetos $6$ y $8$: $c=\sqrt{36+64}=\sqrt{100}=10$. Recíproco: si $a^2+b^2=c^2$, el triángulo es rectángulo (terna $3,4,5$).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle c^{2} = a^{2} + b^{2}$$
# 

# ### Otro ejemplo
# 
# Catetos 6 y 8: c = √(36 + 64) = √100 = 10.

# ### Problema de autoevaluación
# Una escalera de 13 m se apoya en una pared con la base a 5 m. ¿A qué altura llega?
# - A) 8 m
# - B) 10 m
# - C) 12 m
# - D) $\sqrt{194} m$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $h = \sqrt{169 - 25} = \sqrt{144} = 12$.
# 
# </details>

# ## 5.5 · Perímetros, áreas y volúmenes
# 
# ### Idea intuitiva
# El perímetro es lo que mides al caminar alrededor de un terreno (la cerca). El área es lo que cubres por dentro (el césped). El volumen es lo que cabe adentro (el agua de una piscina). Cada uno se mide en unidades distintas: $m, m^{2}$ y $m^{3}$.
# 
# ### Desarrollo
# **Fórmulas esenciales.**
# 
# | Figura | Fórmula |
# |---|---|
# | Rectángulo | $A=bh$ |
# | Triángulo | $A=\dfrac{bh}2$ |
# | Trapecio | $A=\dfrac{(B+b)h}2$ |
# | Círculo | $A=\pi r^2,\ \ L=2\pi r$ |
# | Prisma / cilindro | $V=A_{\text{base}}\,h\ \ (\pi r^2h)$ |
# | Cono | $V=\dfrac{\pi r^2h}3$ |
# | Esfera | $V=\dfrac{4\pi r^3}3,\ \ A=4\pi r^2$ |
# 
# **Ejemplo resuelto.** Cilindro de radio $3$ cm y altura $10$ cm: $V=\pi\cdot9\cdot10=90\pi\approx282{,}7\ \mathrm{cm}^3$.
# 
# **Error frecuente.** Mezclar unidades: áreas en $\mathrm{cm}^2$ y volúmenes en $\mathrm{cm}^3$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Rectángulo } A = b \cdot h$$
# 
# $$\displaystyle \text{Triángulo } A = b \cdot \frac{h}{2}$$
# 
# $$\displaystyle \text{Círculo } A = \pi r^{2}, L = 2\pi r$$
# 
# $$\displaystyle \text{Trapecio } A = \frac{(B + b)h}{2}$$
# 
# $$\displaystyle \text{Cubo } V = a^{3}$$
# 
# $$\displaystyle \text{Prisma } V = A_{\mathrm{base}} \cdot h$$
# 
# $$\displaystyle \text{Cilindro } V = \pi r^{2}h$$
# 
# $$\displaystyle \text{Cono } V = \frac{\pi r^{2}h}{3}$$
# 
# $$\displaystyle \text{Esfera } V = \frac{4\pi r^{3}}{3}, A = 4\pi r^{2}$$
# 

# ### Otro ejemplo
# 
# Cilindro de radio 3 cm y altura 10 cm: V = π·9·10 = 90π ≈ 282,7 cm³.

# ### Problema de autoevaluación
# ¿Cuál es el área de un círculo de diámetro 10 cm?
# - A) $10\pi cm^{2}$
# - B) $25\pi cm^{2}$
# - C) $100\pi cm^{2}$
# - D) $20\pi cm^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $r = 5$ ⇒ $A = 25\pi$.
# 
# </details>

# ## 5.6 · Razones trigonométricas
# 
# ### Idea intuitiva
# En un triángulo rectángulo, seno, coseno y tangente son razones entre lados. Truco «SOH CAH TOA»: Seno = Opuesto/Hipotenusa, Coseno = Adyacente/Hipotenusa, Tangente = Opuesto/Adyacente. Sirven para medir alturas sin subirte.
# 
# ### Desarrollo
# **Definición.** En un triángulo rectángulo con ángulo agudo $\theta$:
# 
# $$\operatorname{sen}\theta=\frac{\text{CO}}{\text{H}},\qquad \cos\theta=\frac{\text{CA}}{\text{H}},\qquad \tan\theta=\frac{\text{CO}}{\text{CA}},$$
# 
# y sus recíprocas $\csc\theta=\frac1{\operatorname{sen}\theta}$, $\sec\theta=\frac1{\cos\theta}$, $\cot\theta=\frac1{\tan\theta}$.
# 
# **Valores notables.** $\operatorname{sen}30^\circ=\frac12$, $\cos60^\circ=\frac12$, $\operatorname{sen}45^\circ=\frac{\sqrt2}2$, $\tan45^\circ=1$, $\operatorname{sen}60^\circ=\frac{\sqrt3}2$.
# 
# **Ejemplo resuelto.** Hipotenusa $10$ y $\theta=30^\circ$: el cateto opuesto mide $10\operatorname{sen}30^\circ=5$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \operatorname{sen} \theta = \frac{CO}{H}$$
# 
# $$\displaystyle \cos \theta = \frac{CA}{H}$$
# 
# $$\displaystyle \tan \theta = \frac{CO}{CA}$$
# 
# $$\displaystyle \operatorname{sen} 30^\circ = \frac{1}{2}$$
# 
# $$\displaystyle \cos 60^\circ = \frac{1}{2}$$
# 
# $$\displaystyle \operatorname{sen} 45^\circ = \frac{\sqrt{2}}{2}$$
# 
# $$\displaystyle \tan 45^\circ = 1$$
# 
# $$\displaystyle \operatorname{sen} 60^\circ = \frac{\sqrt{3}}{2}$$
# 

# ### Otro ejemplo
# 
# Hipotenusa 10 y θ = 30°: cateto opuesto = 10·sen 30° = 5.

# ### Problema de autoevaluación
# En un triángulo rectángulo, el cateto opuesto mide 3 y la hipotenusa 5. ¿Cuánto vale tan $\theta$?
# - A) 3/5
# - B) 4/5
# - C) 3/4
# - D) 4/3
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cateto adyacente $= \sqrt{25 - 9} = 4$; tan θ = 3/4.
# 
# </details>

# ## 5.7 · Ángulos de elevación y depresión
# 
# ### Idea intuitiva
# Si miras hacia arriba la punta de un árbol, el ángulo con el suelo es de elevación; si desde un balcón miras hacia abajo un auto, es de depresión. Con la distancia y la tangente de ese ángulo calculas la altura o la distancia.
# 
# ### Desarrollo
# **Definición.** El **ángulo de elevación** se mide desde la horizontal hacia arriba; el de **depresión**, hacia abajo. Casi siempre se resuelven con la tangente:
# 
# $$\text{altura}=\text{distancia horizontal}\cdot\tan\theta .$$
# 
# **Ejemplo resuelto.** Desde $50$ m de la base de un árbol se ve su copa con elevación de $30^\circ$: $h=50\tan30^\circ=50\cdot0{,}577\approx28{,}9$ m (más la altura de los ojos, si se pide).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{altura } = \text{distancia } \times \tan\left(\text{ángulo}\right)$$
# 

# ### Otro ejemplo
# 
# Desde 50 m de un árbol se ve su copa con $30^\circ$ de elevación: h = 50·tan 30° ≈ 50·0,577 = 28,9 m.

# ### Problema de autoevaluación
# Desde lo alto de un faro de 40 m se ve un barco con depresión de $45^\circ$. ¿A qué distancia está el barco?
# - A) 20 m
# - B) 40 m
# - C) $40\sqrt{2} m$
# - D) 80 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. tan $45^\circ = 1$ ⇒ distancia = altura $= 40 m$.
# 
# </details>

# ## 5.8 · Ley de senos y ley de cosenos
# 
# ### Idea intuitiva
# Cuando el triángulo no tiene una esquina recta, Pitágoras no sirve. La ley de senos funciona cuando conoces un lado y su ángulo opuesto; la de cosenos, cuando conoces dos lados y el ángulo entre ellos, o los tres lados.
# 
# ### Desarrollo
# **Teoremas.** Para cualquier triángulo de lados $a,b,c$ y ángulos opuestos $A,B,C$:
# 
# $$\frac a{\operatorname{sen}A}=\frac b{\operatorname{sen}B}=\frac c{\operatorname{sen}C}\ \text{(senos)},\qquad c^2=a^2+b^2-2ab\cos C\ \text{(cosenos)}.$$
# 
# **Cuándo usar cada uno.** Senos: dos ángulos y un lado, o dos lados y el ángulo opuesto a uno de ellos. Cosenos: tres lados, o dos lados y el ángulo comprendido.
# 
# **Ejemplo resuelto.** $a=5$, $b=7$, $C=60^\circ$: $c^2=25+49-2\cdot5\cdot7\cdot\frac12=39\Rightarrow c\approx6{,}24$.
# 
# **Observación.** Si $C=90^\circ$, $\cos C=0$ y se recupera Pitágoras.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{\operatorname{sen} A} = \frac{b}{\operatorname{sen} B} = \frac{c}{\operatorname{sen} C}$$
# 
# $$\displaystyle c^{2} = a^{2} + b^{2} - 2ab \cdot \cos C$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle a = 5, b = 7, C = 60^\circ : c^{2} = 25 + 49 - 70 \cdot 0{,}5 = 39 \Rightarrow c \approx 6{,}24$$

# ### Problema de autoevaluación
# Dos lados miden 3 y 4 y forman $90^\circ$. Por la ley de cosenos, el tercer lado mide:
# - A) 5
# - B) 7
# - C) $\sqrt{7}$
# - D) 25
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $c^{2} = 9 + 16 - 24 \cdot \cos 90^\circ = 25$ ⇒ c = 5 (es Pitágoras).
# 
# </details>

# ## 5.9 · Funciones y gráficas trigonométricas
# 
# ### Idea intuitiva
# El seno y el coseno forman olas que se repiten, como el sube y baja de una rueda de la fortuna. La amplitud es qué tan alta es la ola y el período, cuánto tarda en repetirse.
# 
# ### Desarrollo
# **Definición.** $y=\operatorname{sen}x$ y $y=\cos x$ son ondas de período $2\pi$ y amplitud $1$. Para $y=A\operatorname{sen}(Bx+C)+D$:
# 
# $$\text{amplitud}=|A|,\qquad \text{período}=\frac{2\pi}{|B|},\qquad \text{desfase}=-\frac CB,\qquad \text{desplazamiento vertical}=D .$$
# 
# La tangente tiene período $\pi$ y asíntotas verticales en $x=\frac\pi2+k\pi$.
# 
# **Ejemplo resuelto.** $y=3\operatorname{sen}(2x)$: amplitud $3$, período $\frac{2\pi}{2}=\pi$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Período } = \frac{2\pi }{|B|}$$
# 
# $$\displaystyle \text{Amplitud } = |A|$$
# 

# ### Otro ejemplo
# 
# y $= 3$ sen(2x): amplitud 3, período $\pi$.

# ### Problema de autoevaluación
# ¿Cuál es el período de y = cos(4x)?
# - A) $\frac{\pi }{4}$
# - B) $\frac{\pi }{2}$
# - C) $2\pi$
# - D) $4\pi$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\frac{2\pi }{4} = \frac{\pi }{2}$.
# 
# </details>

# ## 5.10 · Identidades trigonométricas
# 
# ### Idea intuitiva
# Son igualdades que siempre se cumplen, como reglas de ahorro de trabajo. La más famosa: $\operatorname{sen} ^{2}x + \cos ^{2}x = 1$, que sale de Pitágoras en un círculo de radio 1. Sirven para simplificar expresiones largas.
# 
# ### Desarrollo
# **Identidades fundamentales** (válidas para todo ángulo donde estén definidas):
# 
# $$\begin{gathered}\operatorname{sen}^2x+\cos^2x=1 \\ \tan x=\frac{\operatorname{sen}x}{\cos x},\qquad 1+\tan^2x=\sec^2x\end{gathered}$$
# 
# $$\operatorname{sen}2x=2\operatorname{sen}x\cos x,\qquad \cos2x=\cos^2x-\operatorname{sen}^2x .$$
# 
# **Demostración de la primera.** En el círculo unitario, el punto $(\cos x,\operatorname{sen}x)$ está a distancia $1$ del origen; por Pitágoras, $\cos^2x+\operatorname{sen}^2x=1$.
# 
# **Ejemplo resuelto.** Si $\operatorname{sen}x=\frac35$ en el primer cuadrante: $\cos x=\sqrt{1-\frac9{25}}=\frac45$ y $\tan x=\frac34$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \operatorname{sen} ^{2}x + \cos ^{2}x = 1$$
# 
# $$\displaystyle \tan x = \frac{\operatorname{sen} x}{\cos x}$$
# 
# $$\displaystyle 1 + \tan ^{2}x = \sec ^{2}x$$
# 
# $$\displaystyle \operatorname{sen} 2x = 2 \operatorname{sen} x \cos x$$
# 
# $$\displaystyle \cos 2x = \cos ^{2}x - \operatorname{sen} ^{2}x$$
# 

# ### Otro ejemplo
# 
# Si sen x = 3/5 (primer cuadrante): cos x = √(1 − 9/25) = 4/5.

# ### Problema de autoevaluación
# Simplifica (1 − cos²x)/sen x
# - A) sen x
# - B) cos x
# - C) tan x
# - D) 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 1 − cos²x = sen²x; sen²x/sen x = sen x.
# 
# </details>

# ## 5.11 · Vectores: módulo, dirección y operaciones
# 
# ### Idea intuitiva
# Un vector es una flecha: dice cuánto (tamaño) y hacia dónde (dirección). «Camina 5 pasos al norte» es un vector; «5 pasos» solo es un número. Sumar vectores es poner una flecha a continuación de la otra.
# 
# ### Desarrollo
# **Definición.** Un **vector** tiene módulo, dirección y sentido; en componentes, $\vec v=(v_x,v_y)$.
# 
# $$\begin{gathered}|\vec v|=\sqrt{v_x^2+v_y^2},\qquad \vec u+\vec v=(u_x+v_x,\,u_y+v_y) \\ k\vec v=(kv_x,kv_y),\qquad \hat v=\frac{\vec v}{|\vec v|}.\end{gathered}$$
# 
# **Ejemplo resuelto.** $\vec u=(3,4)$: $|\vec u|=5$ y el unitario es $\left(\frac35,\frac45\right)$. Además $\vec u+(1,-2)=(4,2)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle |v| = \sqrt{vx^{2} + vy^{2}}$$
# 
# $$\displaystyle u + v = (ux + vx, uy + vy)$$
# 
# $$\displaystyle k \cdot v = (k \cdot vx, k \cdot vy)$$
# 
# $$\displaystyle \text{unitario } = \frac{v}{|v|}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle u = (3, 4): |u| = 5$$
# 
# unitario (3/5, 4/5).
# 
# $$\displaystyle u + (1, - 2) = (4, 2)$$

# ### Problema de autoevaluación
# Si u = (2, −1) y v = (−3, 5), ¿cuánto es 2u + v?
# - A) (1, 3)
# - B) (−1, 4)
# - C) (7, 3)
# - D) (1, 4)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 2u = (4, −2); + (−3, 5) = (1, 3).
# 
# </details>

# ## 5.12 · Producto escalar y ángulo entre vectores
# 
# ### Idea intuitiva
# El producto escalar de dos flechas da un número que dice qué tanto apuntan en la misma dirección. Si da cero, son perpendiculares, como el piso y la pared.
# 
# ### Desarrollo
# **Definición.** El **producto escalar** da un número:
# 
# $$\vec u\cdot\vec v=u_xv_x+u_yv_y=|\vec u||\vec v|\cos\theta,\qquad \cos\theta=\frac{\vec u\cdot\vec v}{|\vec u||\vec v|}.$$
# 
# Dos vectores no nulos son **perpendiculares** si y solo si $\vec u\cdot\vec v=0$.
# 
# **Ejemplo resuelto.** $\vec u=(1,2)$, $\vec v=(4,-2)$: $\vec u\cdot\vec v=4-4=0$, perpendiculares. Para $\vec a=(1,0)$, $\vec b=(1,1)$: $\cos\theta=\frac{1}{1\cdot\sqrt2}$, $\theta=45^\circ$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle u \cdot v = ux \cdot vx + uy \cdot vy = |u||v|\cos \theta$$
# 
# $$\displaystyle \cos \theta = u \cdot \frac{v}{|u||v|}$$
# 

# ### Otro ejemplo
# 
# u = (1, 2), v = (4, −2): u·v = 4 − 4 = 0 ⇒ perpendiculares.

# ### Problema de autoevaluación
# ¿Cuál es el producto escalar de (3, −2) y (4, 5)?
# - A) 2
# - B) 22
# - C) −2
# - D) 12
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $3 \cdot 4 + (- 2) \cdot 5 = 12 - 10 = 2$.
# 
# </details>

# ## 5.13 · Ecuación de la recta, distancia y punto medio
# 
# ### Idea intuitiva
# La pendiente dice cuánto sube una recta por cada paso a la derecha. La distancia entre dos puntos sale de Pitágoras. El punto medio es el promedio de las coordenadas: el lugar justo a la mitad del camino.
# 
# ### Desarrollo
# **Fórmulas.** Distancia, punto medio y distancia de un punto a una recta:
# 
# $$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2},\qquad M=\left(\frac{x_1+x_2}2,\frac{y_1+y_2}2\right),\qquad d(P,r)=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}.$$
# 
# Formas de la recta: $y=mx+b$, $y-y_1=m(x-x_1)$, $Ax+By+C=0$, paramétrica $x=x_0+tv_x,\ y=y_0+tv_y$.
# 
# **Ejemplo resuelto.** $A(1,2)$, $B(7,10)$: $d=\sqrt{36+64}=10$; $M=(4,6)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle d = \sqrt{\left(x_{2} - x_{1}\right)^{2} + \left(y_{2} - y_{1}\right)^{2}}$$
# 
# $$\displaystyle M = (\frac{x_{1} + x_{2}}{2}, \frac{y_{1} + y_{2}}{2})$$
# 
# $$\displaystyle \text{Distancia punto-recta:}\ |Ax_{0} + By_{0} + \frac{C|}{\sqrt{A^{2} + B^{2}}}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle A(1, 2), B(7, 10): d = \sqrt{36 + 64} = 10$$
# 
# $$\displaystyle M = (4, 6)$$

# ### Problema de autoevaluación
# ¿Cuál es el punto medio entre (−2, 5) y (6, −1)?
# - A) (2, 2)
# - B) (4, 4)
# - C) (2, 3)
# - D) (4, 2)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. ((−2 + 6)/2, (5 − 1)/2) = (2, 2).
# 
# </details>

# ## 5.14 · Cónicas: circunferencia, parábola, elipse e hipérbola
# 
# ### Idea intuitiva
# Si cortas un cono de helado con un cuchillo obtienes distintas curvas: un corte horizontal da un círculo; uno inclinado, una elipse (la órbita de los planetas); uno paralelo al borde, una parábola (la antena parabólica).
# 
# ### Desarrollo
# **Definición.** Las **cónicas** son las curvas que resultan de cortar un cono con un plano.
# 
# | Cónica | Definición | Ecuación |
# |---|---|---|
# | Circunferencia | distancia fija a un centro | $(x-h)^2+(y-k)^2=r^2$ |
# | Parábola | igual distancia a foco y directriz | $(x-h)^2=4p(y-k)$ |
# | Elipse | suma de distancias a dos focos constante | $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ |
# | Hipérbola | diferencia de distancias constante | $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$ |
# 
# **Ejemplo resuelto.** $x^2+y^2-6x+4y-3=0$: completando cuadrados, $(x-3)^2+(y+2)^2=16$. Centro $(3,-2)$ y radio $4$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(x - h\right)^{2} + \left(y - k\right)^{2} = r^{2}$$
# 
# $$\displaystyle \left(x - h\right)^{2} = 4p(y - k)$$
# 
# $$\displaystyle \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$$
# 
# $$\displaystyle \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} = 1$$
# 

# ### Otro ejemplo
# 
# x² + y² − 6x + 4y − 3 = 0 ⇒ (x − 3)² + (y + 2)² = 16: centro (3, −2), radio 4.

# ### Problema de autoevaluación
# ¿Cuál es el radio de x² + y² − 4x − 5 = 0?
# - A) 3
# - B) 5
# - C) $\sqrt{5}$
# - D) 9
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. (x − 2)² + y² = 9 ⇒ $r = 3$.
# 
# </details>

# ## 5.15 · Vectores en 3D, producto vectorial, rectas y planos
# 
# ### Idea intuitiva
# Ahora las flechas pueden ir también hacia arriba o hacia abajo (eje z). El producto vectorial de dos flechas da una tercera flecha perpendicular a ambas, como un sacacorchos que avanza cuando lo giras.
# 
# ### Desarrollo
# **Definición.** En el espacio, $\vec v=(x,y,z)$ y $|\vec v|=\sqrt{x^2+y^2+z^2}$. El **producto vectorial**
# 
# $$\vec u\times\vec v=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1)$$
# 
# es perpendicular a ambos vectores y su módulo es el área del paralelogramo que forman. Un **plano** es $Ax+By+Cz+D=0$ con vector normal $(A,B,C)$.
# 
# **Ejemplo resuelto.** $(1,0,0)\times(0,1,0)=(0,0,1)$. Además $|(2,3,6)|=\sqrt{4+9+36}=7$.
# 
# #### 💬 Conversación de estudio: «Geometría y trigonometría»
# 
# **Topógrafo Iván:** Un poste proyecta una sombra de 6 m y desde el suelo ves su extremo con un ángulo de 60°. ¿Altura?
# 
# **Practicante Julia:** tan 60° = h/6, entonces h = 6√3 ≈ 10,4 m.
# 
# **Iván:** Un triángulo rectángulo tiene catetos de 3 y 4. ¿Hipotenusa?
# 
# **Julia:** Por Pitágoras, 5. Y sen = opuesto/hipotenusa = 3/5.
# 
# **Iván:** ¿Y si el triángulo no es rectángulo?
# 
# **Julia:** Uso la ley de senos o la de cosenos. Y los vectores se descomponen con seno y coseno.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle u \times v = (u_{2}v_{3} - u_{3}v_{2}, u_{3}v_{1} - u_{1}v_{3}, u_{1}v_{2} - u_{2}v_{1})$$
# 
# $$\displaystyle |v| = \sqrt{x^{2} + y^{2} + z^{2}}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (1, 0, 0) \times (0, 1, 0) = (0, 0, 1)$$
# 
# $$\displaystyle |(2, 3, 6)| = \sqrt{49} = 7$$

# ### Problema de autoevaluación
# ¿Cuál es el módulo del vector (1, 2, 2)?
# - A) 3
# - B) 5
# - C) $\sqrt{5}$
# - D) 9
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\sqrt{1 + 4 + 4} = 3$.
# 
# </details>

# # Bloque 6

# ## 6.1 · Noción de límite y límites laterales
# 
# ### Idea intuitiva
# Un límite pregunta: ¿a qué valor se acerca la función cuando x se acerca a un número? Como acercarse a una puerta paso a paso sin llegar a tocarla: igual sabes dónde está. Si al acercarte por la izquierda y por la derecha llegas a lugares distintos, el límite no existe.
# 
# ### Desarrollo
# **Definición (intuitiva).** $\displaystyle\lim_{x\to a}f(x)=L$ significa que $f(x)$ se acerca tanto como se quiera a $L$ cuando $x$ se acerca a $a$ (sin importar el valor en $x=a$). **Teorema:** el límite existe si y solo si los límites laterales coinciden:
# 
# $$\lim_{x\to a}f(x)=L\iff\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L .$$
# 
# **Ejemplo resuelto.** $\displaystyle\lim_{x\to2}(3x+1)=7$. Si $f(x)=1$ para $x<0$ y $f(x)=2$ para $x\ge0$, los laterales en $0$ son $1$ y $2$: el límite **no existe**.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \lim f(x) \text{existe } \Leftrightarrow \lim\left(x \to a^{-}\right) f(x) = \lim\left(x \to a^{+}\right) f(x)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \lim\left(x \to 2\right) (3x + 1) = 7$$
# 
# Si f(x) = 1 para $x < 0$ y 2 para $x \ge 0$, el límite en 0 no existe.

# ### Problema de autoevaluación
# ¿Cuánto vale lim(x→3) (x² − 1)?
# - A) 8
# - B) 9
# - C) 6
# - D) No existe
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Sustitución directa: $9 - 1 = 8$.
# 
# </details>

# ## 6.2 · Indeterminaciones y técnicas
# 
# ### Idea intuitiva
# Si al reemplazar sale 0/0, no significa que no haya respuesta: es una pista de que algo se puede simplificar. Factorizas, tachas lo que se repite y vuelves a reemplazar. Es como abrir un paquete atascado con la herramienta correcta.
# 
# ### Desarrollo
# **Indeterminaciones.** Si al sustituir resulta $\frac00,\ \frac\infty\infty,\ \infty-\infty,\ 0\cdot\infty,\ 1^\infty$, hay que transformar la expresión: factorizar y simplificar, racionalizar (conjugado) o dividir entre la mayor potencia. Límite notable: $\displaystyle\lim_{x\to0}\frac{\operatorname{sen}x}x=1$.
# 
# **Ejemplo resuelto.**
# 
# $$\lim_{x\to2}\frac{x^2-4}{x-2}=\lim_{x\to2}\frac{(x-2)(x+2)}{x-2}=\lim_{x\to2}(x+2)=4 .$$
# 
# **Con raíces.** $\displaystyle\lim_{x\to0}\frac{\sqrt{x+1}-1}{x}=\lim\frac{x}{x(\sqrt{x+1}+1)}=\frac12$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Indeterminaciones:}\ \frac{0}{0}, \frac{\infty }{\infty }, \infty - \infty , 0 \cdot \infty , 1^{\infty }$$
# 
# $$\displaystyle \lim\left(x \to 0\right) \operatorname{sen} x / x = 1$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \lim\left(x \to 2\right) \frac{x^{2} - 4}{x - 2} = \lim\left(x \to 2\right) (x + 2) = 4$$

# ### Problema de autoevaluación
# Calcula lim(x→1) (x² − 1)/(x − 1)
# - A) 0
# - B) 1
# - C) 2
# - D) No existe
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. (x + 1)(x − 1)/(x − 1) = x + 1 → 2.
# 
# </details>

# ## 6.3 · Límites al infinito y asíntotas
# 
# ### Idea intuitiva
# ¿Qué pasa cuando x se hace gigante? En una fracción de polinomios ganan los términos de mayor grado, como en una carrera ganan los más rápidos. Las asíntotas son líneas a las que la curva se acerca cada vez más sin tocarlas.
# 
# ### Desarrollo
# **Regla (cociente de polinomios, $x\to\infty$).** Si el grado del numerador es menor, el límite es $0$; si es igual, es el cociente de coeficientes principales; si es mayor, es $\pm\infty$:
# 
# $$\lim_{x\to\infty}\frac{ax^n+\cdots}{bx^n+\cdots}=\frac ab .$$
# 
# **Asíntotas.** Vertical $x=a$ si $f\to\pm\infty$ cuando $x\to a$; horizontal $y=L$ si $f\to L$ cuando $x\to\pm\infty$.
# 
# **Ejemplo resuelto.** $f(x)=\dfrac{2x+1}{x-3}$: asíntota vertical $x=3$ (el denominador se anula) y horizontal $y=2$ (cociente de coeficientes principales).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \lim\left(x \to \infty\right) \frac{ax^{n} + ...}{bx^{n} + ...} = \frac{a}{b}$$
# 

# ### Otro ejemplo
# 
# f(x) = (2x + 1)/(x − 3): asíntota vertical $x = 3$, horizontal y $= 2$.

# ### Problema de autoevaluación
# ¿Cuánto vale lim(x→∞) (5x² + 3)/(2x² − x)?
# - A) 0
# - B) 5/2
# - C) $\infty$
# - D) 5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Igual grado: 5/2.
# 
# </details>

# ## 6.4 · Continuidad
# 
# ### Idea intuitiva
# Una función continua se dibuja sin levantar el lápiz. Si hay un hueco, un salto o la curva se dispara al infinito, hay una discontinuidad, como un puente con un tramo roto.
# 
# ### Desarrollo
# **Definición.** $f$ es **continua en $a$** si (1) $f(a)$ existe, (2) $\lim_{x\to a}f(x)$ existe y (3) ambos son iguales: $\displaystyle\lim_{x\to a}f(x)=f(a)$. Intuitivamente, su gráfica se dibuja sin levantar el lápiz. Discontinuidades: **evitable** (hueco), **de salto** e **infinita** (asíntota).
# 
# **Ejemplo resuelto.** $f(x)=\dfrac{x^2-9}{x-3}$ no está definida en $x=3$, pero $\lim_{x\to3}(x+3)=6$: discontinuidad **evitable**; se repara definiendo $f(3)=6$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \lim\left(x \to a\right) f(x) = f(a)$$
# 

# ### Otro ejemplo
# 
# f(x) = (x² − 9)/(x − 3) tiene discontinuidad evitable en x = 3 (el límite es 6).

# ### Problema de autoevaluación
# ¿Qué tipo de discontinuidad tiene f(x) = 1/x en x = 0?
# - A) Evitable
# - B) De salto
# - C) Infinita
# - D) No es discontinua
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $f \to \pm \infty$ cerca de 0.
# 
# </details>

# ## 6.5 · Derivada: definición y tasa de variación
# 
# ### Idea intuitiva
# La derivada es la velocidad de cambio en un instante, como lo que marca el velocímetro del auto en este preciso momento (no el promedio del viaje). Geométricamente es la pendiente de la recta que toca la curva en un solo punto.
# 
# ### Desarrollo
# **Definición.** La **derivada** es la tasa de variación instantánea y, geométricamente, la pendiente de la recta tangente:
# 
# $$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h},\qquad \text{tangente en }a:\ y-f(a)=f'(a)(x-a).$$
# 
# **Ejemplo resuelto.** Para $f(x)=x^2$:
# 
# $$\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\xrightarrow[h\to0]{}2x .$$
# 
# Así $f'(x)=2x$. En $x=3$ la pendiente es $6$ y la tangente es $y-9=6(x-3)$.
# 
# ### Resultados y fórmulas
# 
# - f'(x) = lim(h→0) [f(x + h) − f(x)]/h
# $$\displaystyle \text{Recta tangente:}\ y - f(a) = f'(a)(x - a)$$
# 

# ### Otro ejemplo
# 
# f(x) = x²: [(x + h)² − x²]/h = 2x + h → 2x.
# 
# $$\displaystyle Así f'(x) = 2x$$

# ### Problema de autoevaluación
# La tasa media de variación de $f(x) = x^{2}$ entre $x = 1$ y $x = 3$ es:
# - A) 2
# - B) 4
# - C) 8
# - D) 9
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. [f(3) − f(1)]/(3 − 1) = (9 − 1)/2 $= 4$.
# 
# </details>

# ## 6.6 · Reglas de derivación
# 
# ### Idea intuitiva
# Son atajos para derivar sin usar límites. La más usada: baja el exponente a multiplicar y réstale uno: $(x^{3})' = 3x^{2}$. Para funciones dentro de funciones usa la regla de la cadena: deriva la de afuera y multiplica por la derivada de la de adentro.
# 
# ### Desarrollo
# **Reglas de derivación.**
# 
# $$\begin{gathered}(c)'=0,\qquad (x^n)'=nx^{n-1},\qquad (f\pm g)'=f'\pm g',\qquad (fg)'=f'g+fg' \\ \left(\frac fg\right)'=\frac{f'g-fg'}{g^2}\end{gathered}$$
# 
# $$\begin{gathered}\text{cadena: }(f(g(x)))'=f'(g(x))\,g'(x),\qquad (e^x)'=e^x \\ (\ln x)'=\frac1x,\qquad (\operatorname{sen}x)'=\cos x \\ (\cos x)'=-\operatorname{sen}x .\end{gathered}$$
# 
# **Ejemplo resuelto.** $(3x^4-5x+2)'=12x^3-5$. Con la cadena: $\big((2x+1)^3\big)'=3(2x+1)^2\cdot2=6(2x+1)^2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle (c)' = 0$$
# 
# $$\displaystyle (x^{n})' = n \cdot x^{n-1}$$
# 
# $$\displaystyle (f \pm g)' = f' \pm g'$$
# 
# $$\displaystyle (f \cdot g)' = f'g + fg'$$
# 
# $$\displaystyle (\frac{f}{g})' = \frac{f'g - fg'}{g^{2}}$$
# 
# $$\displaystyle \text{Cadena:}\ (f(g(x)))' = f'(g(x)) \cdot g'(x)$$
# 
# $$\displaystyle (e^{x})' = e^{x}$$
# 
# $$\displaystyle (\ln x)' = \frac{1}{x}$$
# 
# $$\displaystyle (\operatorname{sen} x)' = \cos x$$
# 
# $$\displaystyle (\cos x)' = - \operatorname{sen} x$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (3x^{4} - 5x + 2)' = 12x^{3} - 5$$
# 
# $$\displaystyle (\left(2x + 1\right)^{3})' = 3\left(2x + 1\right)^{2} \cdot 2 = 6\left(2x + 1\right)^{2}$$

# ### Problema de autoevaluación
# Deriva $f(x) = x^{2} \cdot e^{x}$
# - A) $2x \cdot e^{x}$
# - B) $x^{2} \cdot e^{x}$
# - C) $e^{x}(x^{2} + 2x)$
# - D) 2x + eˣ
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Producto: $2x \cdot e^{x} + x^{2} \cdot e^{x} = e^{x}(x^{2} + 2x)$.
# 
# </details>

# ## 6.7 · Monotonía, máximos, mínimos e inflexión
# 
# ### Idea intuitiva
# Si la derivada es positiva, la función sube (vas cuesta arriba); si es negativa, baja. Donde la derivada es cero estás en la cima de una montaña o en el fondo de un valle: un máximo o un mínimo.
# 
# ### Desarrollo
# **Criterios.** Si $f'>0$ en un intervalo, $f$ **crece**; si $f'<0$, **decrece**. Los **puntos críticos** cumplen $f'(c)=0$. *Segunda derivada:* $f''(c)>0\Rightarrow$ mínimo local; $f''(c)<0\Rightarrow$ máximo local. Donde $f''$ cambia de signo hay un **punto de inflexión**.
# 
# **Ejemplo resuelto.** $f(x)=x^3-3x$: $f'(x)=3x^2-3=0\Rightarrow x=\pm1$. $f''(x)=6x$: $f''(1)=6>0$, mínimo en $x=1$ ($f=-2$); $f''(-1)=-6<0$, máximo en $x=-1$ ($f=2$). Inflexión en $x=0$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle f'(c) = 0 \text{y } f''(c) > 0 \Rightarrow \text{mínimo}$$
# 
# $$\displaystyle f''(c) < 0 \Rightarrow \text{máximo}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle f(x) = x^{3} - 3x: f' = 3x^{2} - 3 = 0 \Rightarrow x = \pm 1$$
# 
# f''(x) = 6x: f''(1) = 6 > 0 mínimo;
# 
# f''(−1) = −6 < 0 máximo.
# 
# Inflexión en $x = 0$.

# ### Problema de autoevaluación
# ¿En qué x tiene un mínimo f(x) = x² − 6x + 1?
# - A) $x = 1$
# - B) $x = 3$
# - C) $x = 6$
# - D) $x = - 3$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. f'(x) $= 2x - 6 = 0$ ⇒ $x = 3$; f'' $= 2 > 0$.
# 
# </details>

# ## 6.8 · Velocidad, aceleración y optimización
# 
# ### Idea intuitiva
# Si la posición es una función del tiempo, su derivada es la velocidad y la derivada de la velocidad es la aceleración. Optimizar es encontrar el mejor caso, por ejemplo el rectángulo de mayor área con una cerca dada: derivas e igualas a cero.
# 
# ### Desarrollo
# **Definiciones.** Si $s(t)$ es la posición: velocidad $v=\dfrac{ds}{dt}=s'(t)$ y aceleración $a=\dfrac{dv}{dt}=s''(t)$.
# 
# **Optimización.** Se escribe la cantidad a optimizar como función de una variable (usando la restricción), se deriva, se iguala a cero y se verifica con $f''$.
# 
# **Ejemplo resuelto.** Con $40$ m de cerca, rectángulo de área máxima: lados $x$ y $20-x$, $A=x(20-x)$; $A'=20-2x=0\Rightarrow x=10$, $A''=-2<0$ (máximo). Es un cuadrado de $10\times10$, $A=100\ \mathrm m^2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v = \frac{ds}{dt}$$
# 
# $$\displaystyle a = \frac{dv}{dt}$$
# 

# ### Otro ejemplo
# 
# Con 40 m de cerca, rectángulo de área máxima: A = x(20 − x);
# 
# $$\displaystyle A' = 20 - 2x = 0 \Rightarrow x = 10$$
# 
# Un cuadrado de 100 m².

# ### Problema de autoevaluación
# Si s(t) = t³ − 6t² + 9t, ¿cuál es la velocidad en t = 2?
# - A) −3
# - B) 0
# - C) 3
# - D) 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $v = 3t^{2} - 12t + 9; v(2) = 12 - 24 + 9 = - 3$.
# 
# </details>

# ## 6.9 · Integrales indefinidas (primitivas)
# 
# ### Idea intuitiva
# Integrar es hacer la operación contraria a derivar, como armar un rompecabezas cuando ya conoces cómo se ven las piezas. Se agrega + C porque al derivar una constante desaparece, así que no sabemos cuál era.
# 
# ### Desarrollo
# **Definición.** La **primitiva** de $f$ es una función $F$ con $F'=f$; la **integral indefinida** es
# 
# $$\int f(x)\,dx=F(x)+C .$$
# 
# $$\begin{gathered}\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\ (n\ne-1),\qquad \int\frac{dx}x=\ln|x|+C \\ \int e^x dx=e^x+C,\qquad \int\operatorname{sen}x\,dx=-\cos x+C \\ \int\cos x\,dx=\operatorname{sen}x+C .\end{gathered}$$
# 
# **Ejemplo resuelto.** $\displaystyle\int(6x^2-4x+3)\,dx=2x^3-2x^2+3x+C$. Se verifica derivando el resultado.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \int x^{n}dx = \frac{x^{n+1}}{n + 1} + C (n \ne - 1)$$
# 
# $$\displaystyle \frac{\int 1}{x} dx = \ln |x| + C$$
# 
# $$\displaystyle \int e^{x}dx = e^{x} + C$$
# 
# $$\displaystyle \int \operatorname{sen} x dx = - \cos x + C$$
# 
# $$\displaystyle \int \cos x dx = \operatorname{sen} x + C$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \int (6x^{2} - 4x + 3)dx = 2x^{3} - 2x^{2} + 3x + C$$

# ### Problema de autoevaluación
# ¿Cuánto es ∫(4x³ + 2)dx?
# - A) $x^{4} + 2x + C$
# - B) $12x^{2} + C$
# - C) $4x^{4} + 2x + C$
# - D) $x^{4} + C$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $4 \cdot \frac{x^{4}}{4} + 2x = x^{4} + 2x + C$.
# 
# </details>

# ## 6.10 · Métodos de integración
# 
# ### Idea intuitiva
# Hay técnicas para integrales difíciles. Sustitución: le das un nombre más simple a una parte que se repite. Por partes: para productos, como polinomio por exponencial; es la regla del producto de las derivadas al revés.
# 
# ### Desarrollo
# **Métodos.** *Sustitución:* $\int f(g(x))g'(x)dx=\int f(u)\,du$ con $u=g(x)$. *Por partes:* $\int u\,dv=uv-\int v\,du$ (regla ILATE para elegir $u$: Inversa, Logarítmica, Algebraica, Trigonométrica, Exponencial).
# 
# **Ejemplo resuelto (sustitución).** $\int2x(x^2+1)^5dx$, con $u=x^2+1$, $du=2x\,dx$: $\int u^5du=\dfrac{(x^2+1)^6}6+C$.
# 
# **Ejemplo resuelto (por partes).** $\int xe^x dx$ con $u=x$, $dv=e^xdx$: $=xe^x-\int e^xdx=xe^x-e^x+C$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Sustitución:}\ \int f(g(x))g'(x)dx = \int f(u)du$$
# 
# $$\displaystyle \text{Por partes:}\ \int u dv = uv - \int v du (\mathrm{ILATE} \text{para elegir } u)$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle \int 2x\left(x^{2} + 1\right)^{5}dx, \text{con } u = x^{2} + 1: \int u^{5}du = \frac{\left(x^{2} + 1\right)^{6}}{6} + C$$
# 
# $$\displaystyle \int x \cdot e^{x}dx = x \cdot e^{x} - e^{x} + C$$

# ### Problema de autoevaluación
# Para $\int x \cdot \cos\left(x\right)dx$ el método más adecuado es:
# - A) Sustitución
# - B) Por partes
# - C) Descomposición
# - D) Fracciones parciales
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es producto de polinomio por trigonométrica: u = x, dv = cos x dx.
# 
# </details>

# ## 6.11 · Integral definida y teorema fundamental
# 
# ### Idea intuitiva
# La integral definida es el área debajo de una curva entre dos puntos. Imagina rellenar con agua el espacio bajo la curva: la integral te dice cuánta agua cabe. Se calcula restando la primitiva en los dos extremos.
# 
# ### Desarrollo
# **Teorema fundamental del cálculo.** Si $F'=f$, entonces
# 
# $$\int_a^bf(x)\,dx=F(b)-F(a),$$
# 
# que es el área con signo entre la curva y el eje $x$. El área entre curvas $f\ge g$ es $\displaystyle\int_a^b[f(x)-g(x)]\,dx$.
# 
# **Ejemplo resuelto.** $\displaystyle\int_0^2x^2dx=\left[\frac{x^3}3\right]_0^2=\frac83\approx2{,}67$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \int _{a}^{b} f(x)dx = F(b) - F(a)$$
# - Área entre curvas = ∫ₐᵇ [f(x) − g(x)]dx con f ≥ g
# 

# ### Otro ejemplo
# 
# ∫₀² x² dx = [x³/3]₀² = 8/3 ≈ 2,67.

# ### Problema de autoevaluación
# ¿Cuánto vale $\int _{1}^{3} 2x$ dx?
# - A) 4
# - B) 8
# - C) 9
# - D) 6
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\left[x^{2}\right]_{1}^{3} = 9 - 1 = 8$.
# 
# </details>

# ## 6.12 · Aplicaciones físicas e integración numérica
# 
# ### Idea intuitiva
# Si conoces la velocidad en cada momento, integrando sabes cuánto recorriste, como sumar todos los pequeños tramos de un viaje. Cuando la integral no se puede calcular exacto, se aproxima con trapecios o rectángulos pequeños.
# 
# ### Desarrollo
# **Aplicaciones.** La integral de la velocidad es el desplazamiento; la de la aceleración, la velocidad; el trabajo de una fuerza variable es $W=\int F(x)\,dx$. Si no hay primitiva elemental, se usa **integración numérica**; regla del trapecio:
# 
# $$\int_a^bf\approx\frac h2\big[f(x_0)+2f(x_1)+\cdots+2f(x_{n-1})+f(x_n)\big],\qquad h=\frac{b-a}n .$$
# 
# **Ejemplo resuelto.** $v(t)=3t^2$ m/s: distancia en $[0,2]$ s $=\int_0^23t^2dt=\big[t^3\big]_0^2=8$ m.
# 
# ### Resultados y fórmulas
# 
# - Trapecio: ∫ₐᵇ f ≈ (h/2)[f(x₀) + 2f(x₁) + ... + 2f(xₙ₋₁) + f(xₙ)], h = (b − a)/n
# 

# ### Otro ejemplo
# 
# v(t) = 3t² m/s: distancia de 0 a 2 s = ∫₀² 3t²dt = 8 m.

# ### Problema de autoevaluación
# Si la velocidad es $v(t) = 4t$ (m/s), ¿cuál es la distancia recorrida de $t = 0$ a t = 3?
# - A) 12 m
# - B) 18 m
# - C) 36 m
# - D) 9 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\int _{0}^{3} 4t dt = 2t^{2} |_{0}^{3} = 18 m$.
# 
# </details>

# ## 6.13 · Cálculo multivariable
# 
# ### Idea intuitiva
# Cuando una función depende de varias cosas (el precio de una pizza depende del tamaño y de los ingredientes), la derivada parcial mide cómo cambia si mueves solo una de ellas. El gradiente es la flecha que apunta hacia donde la función sube más rápido.
# 
# ### Desarrollo
# **Definiciones.** Para $f(x,y)$, la **derivada parcial** $\frac{\partial f}{\partial x}$ deriva respecto a $x$ dejando $y$ constante. El **gradiente** $\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)$ apunta en la dirección de máximo crecimiento (base del *descenso de gradiente* en aprendizaje automático). Con restricción $g=0$, los óptimos cumplen $\nabla f=\lambda\nabla g$ (multiplicadores de Lagrange). Las integrales dobles calculan volúmenes.
# 
# **Ejemplo resuelto.** $f(x,y)=x^2y+3y$: $\ \frac{\partial f}{\partial x}=2xy$ y $\ \frac{\partial f}{\partial y}=x^2+3$.
# 
# #### 💬 Conversación de estudio: «Cambio y acumulación»
# 
# **Profesor Rodrigo:** ¿Cuál es la derivada de x²?
# 
# **Estudiante Paula:** 2x. Representa la pendiente de la recta tangente en cada punto.
# 
# **Rodrigo:** ¿Cómo hallas el mínimo de f(x) = x² − 4x + 3?
# 
# **Paula:** Derivo: 2x − 4 = 0, x = 2. La segunda derivada es positiva, así que es un mínimo, y vale f(2) = −1.
# 
# **Rodrigo:** ¿Y la integral de 2x?
# 
# **Paula:** x² + C. Y la integral definida de 0 a 3 de 2x es 9: el área bajo la recta.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \nabla f = (\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y})$$
# 
# $$\displaystyle \text{Lagrange:}\ \nabla f = \lambda \nabla g$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle f(x, y) = x^{2}y + 3y: \frac{\partial f}{\partial x} = 2xy$$
# 
# $$\displaystyle \frac{\partial f}{\partial y} = x^{2} + 3$$

# ### Problema de autoevaluación
# Si f(x, y) = 3x² + 2xy, ¿cuánto vale $\frac{\partial f}{\partial x}$?
# - A) $6x + 2y$
# - B) 6x
# - C) 2x
# - D) $6x + 2$
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Derivando respecto a x con y constante: $6x + 2y$.
# 
# </details>

# # Bloque 7

# ## 7.1 · Matrices: concepto, tipos e igualdad
# 
# ### Idea intuitiva
# Una matriz es una tabla de números en filas y columnas, como una hoja de cálculo o la cartelera de notas de un curso. Una matriz $3 \times 4$ tiene 3 filas y 4 columnas. La transpuesta voltea la tabla: las filas se vuelven columnas.
# 
# ### Desarrollo
# **Definición.** Una **matriz** $m\times n$ es un arreglo rectangular de números con $m$ filas y $n$ columnas; $a_{ij}$ es el elemento de la fila $i$ y columna $j$. Tipos: cuadrada ($m=n$), fila, columna, nula, diagonal, **identidad** $I$ (unos en la diagonal), triangular y simétrica ($A=A^{\top}$). Dos matrices son iguales si tienen el mismo tamaño y los mismos elementos. La **transpuesta** cumple $(A^\top)_{ij}=a_{ji}$.
# 
# **Ejemplo resuelto.**
# 
# $$A=\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\ (2\times3),\quad a_{23}=6,\quad A^{\top}=\begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}.$$
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a_{ij} = \text{elemento de la fila } i, \text{columna } j$$
# 
# $$\displaystyle \text{Transpuesta:}\ \left(A^{\top }\right)_{ij} = a_{ji}$$
# 

# ### Otro ejemplo
# 
# A = [[1, 2, 3], [4, 5, 6]] es $2 \times 3$;
# 
# $$\displaystyle a_{23} = 6$$
# 
# Aᵀ = [[1, 4], [2, 5], [3, 6]].

# ### Problema de autoevaluación
# Si A es una matriz $3 \times 4$, ¿cuál es el tamaño de Aᵀ?
# - A) $3 \times 4$
# - B) $4 \times 3$
# - C) $3 \times 3$
# - D) $4 \times 4$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La transpuesta intercambia filas y columnas.
# 
# </details>

# ## 7.2 · Suma, escalar y producto de matrices
# 
# ### Idea intuitiva
# Sumar matrices es sumar casilla por casilla. Multiplicarlas es distinto: cada fila de la primera se multiplica con cada columna de la segunda, como calcular el precio total de varias compras multiplicando cantidades por precios.
# 
# ### Desarrollo
# **Definiciones.** Suma: elemento a elemento (mismo tamaño). Escalar: $kA$ multiplica cada elemento. **Producto** $AB$: solo si las columnas de $A$ igualan las filas de $B$; el elemento $(i,j)$ es la fila $i$ de $A$ por la columna $j$ de $B$:
# 
# $$(AB)_{ij}=\sum_{k}a_{ik}b_{kj},\qquad (m\times n)(n\times p)=(m\times p).$$
# 
# El producto **no es conmutativo**: en general $AB\neq BA$.
# 
# **Ejemplo resuelto.**
# 
# $$\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5\\6\end{pmatrix}=\begin{pmatrix}1\cdot5+2\cdot6\\3\cdot5+4\cdot6\end{pmatrix}=\begin{pmatrix}17\\39\end{pmatrix}.$$
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \left(A \cdot B\right)_{ij} = \sum _{k} a_{ik} \cdot b_{kj}$$
# 
# $$\displaystyle (m \times n) \cdot (n \times p) = (m \times p)$$
# 

# ### Otro ejemplo
# 
# [[1, 2], [3, 4]]·[[5], [6]] = [[1·5 + 2·6], [3·5 + 4·6]] = [[17], [39]].

# ### Problema de autoevaluación
# Si A es $2 \times 3$ y B es $3 \times 5$, ¿qué tamaño tiene $A \cdot B$?
# - A) $2 \times 5$
# - B) $3 \times 3$
# - C) $5 \times 2$
# - D) No se puede
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $(2 \times 3)(3 \times 5) = 2 \times 5$.
# 
# </details>

# ## 7.3 · Matriz identidad, inversa y Gauss-Jordan
# 
# ### Idea intuitiva
# La matriz identidad es como el número 1: multiplicar por ella no cambia nada. La inversa es como dividir: deshace lo que hizo la matriz. No todas tienen inversa, igual que no se puede dividir entre cero.
# 
# ### Desarrollo
# **Definición.** La **inversa** $A^{-1}$ cumple $AA^{-1}=A^{-1}A=I$ y existe solo si $\det A\neq0$. Para $2\times2$:
# 
# $$A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\Rightarrow A^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$
# 
# **Gauss–Jordan.** Se forma $[A\,|\,I]$ y, con operaciones elementales de fila, se llega a $[I\,|\,A^{-1}]$.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}2&1\\5&3\end{pmatrix}$: $\det A=6-5=1$, así que $A^{-1}=\begin{pmatrix}3&-1\\-5&2\end{pmatrix}$. Comprobación: la primera fila de $AA^{-1}$ es $(2\cdot3+1\cdot(-5),\ 2(-1)+1\cdot2)=(1,0)$ ✓.
# 
# ### Resultados y fórmulas
# 
# - Para 2×2: A = [[a, b], [c, d]] ⇒ A⁻¹ = (1/(ad − bc))·[[d, −b], [−c, a]]
# 

# ### Otro ejemplo
# 
# A = [[2, 1], [5, 3]]: det = 6 − 5 = 1 ⇒ A⁻¹ = [[3, −1], [−5, 2]].

# ### Problema de autoevaluación
# ¿Tiene inversa A = [[2, 4], [1, 2]]?
# - A) Sí
# - B) No, porque det(A) $= 0$
# - C) Sí, es la identidad
# - D) Solo si se transpone
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. det $= 2 \cdot 2 - 4 \cdot 1 = 0$.
# 
# </details>

# ## 7.4 · Sistemas lineales y eliminación de Gauss
# 
# ### Idea intuitiva
# Un sistema de ecuaciones se puede escribir como una tabla de coeficientes. La eliminación de Gauss va «limpiando» la tabla fila por fila hasta que se lee la solución, como ordenar un cajón poniendo cada cosa en su lugar.
# 
# ### Desarrollo
# **Definición.** Un sistema lineal se escribe $A\mathbf x=\mathbf b$. La **eliminación de Gauss** usa operaciones de fila (intercambiar, multiplicar una fila, sumar a una fila un múltiplo de otra) para llegar a una forma escalonada y resolver hacia atrás. Si $A$ es invertible, $\mathbf x=A^{-1}\mathbf b$.
# 
# **Ejemplo resuelto.** $x+y=3,\ 2x-y=0$:
# 
# $$\left(\begin{array}{cc|c}1&1&3\\2&-1&0\end{array}\right)\xrightarrow{F_2-2F_1}\left(\begin{array}{cc|c}1&1&3\\0&-3&-6\end{array}\right)\Rightarrow y=2,\ x=1 .$$
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle A \cdot x = b \Rightarrow x = A^{-1} \cdot b (\text{si } A \text{es invertible})$$
# 

# ### Otro ejemplo
# 
# x + y $= 3$, 2x − y $= 0$: matriz aumentada [[1, 1 | 3], [2, −1 | 0]];
# 
# F2 − 2F1: [0, −3 | −6] ⇒ y = 2, x = 1.

# ### Problema de autoevaluación
# En la eliminación de Gauss, ¿cuál NO es una operación de fila válida?
# - A) Intercambiar dos filas
# - B) Multiplicar una fila por 3
# - C) Sumar a una fila el doble de otra
# - D) Multiplicar una fila por 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Multiplicar por 0 destruye información; el escalar debe ser distinto de cero.
# 
# </details>

# ## 7.5 · Determinantes
# 
# ### Idea intuitiva
# El determinante es un número que resume una matriz cuadrada. Si es cero, la matriz «aplasta» el espacio y no se puede deshacer (no tiene inversa); en un sistema, significa que no hay una única solución.
# 
# ### Desarrollo
# **Definición.** El **determinante** asigna un número a una matriz cuadrada. Si $\det A=0$, $A$ no es invertible y el sistema no tiene solución única.
# 
# $$\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc,\qquad \det(AB)=\det A\cdot\det B,\qquad \text{Cramer: }x_i=\frac{\det A_i}{\det A}.$$
# 
# Para $3\times3$ se usa la regla de Sarrus o el desarrollo por cofactores.
# 
# **Ejemplo resuelto.** $\det\begin{pmatrix}3&2\\1&4\end{pmatrix}=12-2=10$. Geométricamente, $|\det|$ es el área del paralelogramo formado por las columnas.
# 
# ### Resultados y fórmulas
# 
# - det[[a, b], [c, d]] = ad − bc
# $$\displaystyle \det\left(AB\right) = \det\left(A\right) \cdot \det\left(B\right)$$
# $$\displaystyle \text{Regla de Cramer:}\ x = \frac{\det\left(A_{x}\right)}{\det\left(A\right)}$$
# 

# ### Otro ejemplo
# 
# det[[3, 2], [1, 4]] = 12 − 2 = 10.

# ### Problema de autoevaluación
# ¿Cuánto vale det[[5, 3], [2, 1]]?
# - A) −1
# - B) 1
# - C) 11
# - D) −11
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $5 \cdot 1 - 3 \cdot 2 = - 1$.
# 
# </details>

# ## 7.6 · Espacios vectoriales, independencia, base y rango
# 
# ### Idea intuitiva
# Vectores independientes apuntan a direcciones realmente distintas. Si uno es solo una versión estirada de otro, son dependientes y no aportan información nueva. Una base es el grupo mínimo de direcciones con el que llegas a cualquier lugar.
# 
# ### Desarrollo
# **Definiciones.** Vectores son **linealmente independientes** si ninguno es combinación lineal de los otros. Una **base** es un conjunto independiente que genera el espacio; su número de elementos es la **dimensión**. El **rango** de una matriz es el número de filas (o columnas) independientes: es el número de pivotes de su forma escalonada.
# 
# **Ejemplo resuelto.** $(1,0)$ y $(0,1)$ forman una base de $\mathbb R^2$. En cambio $(1,2)$ y $(2,4)$ son dependientes, porque $(2,4)=2(1,2)$; la matriz que los tiene como filas tiene rango $1$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Rango}(A) = \text{número de pivotes en la forma escalonada}$$
# 

# ### Otro ejemplo
# 
# (1, 0) y (0, 1) son base de ℝ².
# 
# (1, 2) y (2, 4) son dependientes: (2, 4) = 2·(1, 2).

# ### Problema de autoevaluación
# ¿Son linealmente independientes (1, 3) y (2, 6)?
# - A) Sí
# - B) No
# - C) Solo en $\mathbb{R} ^{3}$
# - D) Depende del orden
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. (2, 6) $= 2 \cdot (1, 3)$.
# 
# </details>

# ## 7.7 · Valores y vectores propios, diagonalización
# 
# ### Idea intuitiva
# Al multiplicar una matriz por la mayoría de vectores, estos giran y cambian. Los vectores propios son especiales: solo se estiran o encogen, sin girar. El valor propio dice cuánto se estiran. Google los usó para ordenar páginas web.
# 
# ### Desarrollo
# **Definición.** Un **vector propio** $\mathbf v\neq\mathbf0$ de $A$ solo cambia de tamaño al multiplicarlo: $A\mathbf v=\lambda\mathbf v$, donde $\lambda$ es el **valor propio**. Se hallan resolviendo
# 
# $$\det(A-\lambda I)=0 .$$
# 
# **Diagonalización.** Si hay una base de vectores propios, $A=PDP^{-1}$ con $D$ diagonal. Es la base del análisis de componentes principales (PCA) y de PageRank.
# 
# **Ejemplo resuelto.** $A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$: valores propios $2$ y $3$, con vectores propios $(1,0)$ y $(0,1)$. Otro: $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ tiene $\det(A-\lambda I)=(1-\lambda)^2-4=0\Rightarrow\lambda=3,\,-1$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \det\left(A - \lambda I\right) = 0$$
# 
# $$\displaystyle A \cdot v = \lambda v$$
# 

# ### Otro ejemplo
# 
# A = [[2, 0], [0, 3]]: valores propios 2 y 3, vectores (1, 0) y (0, 1).

# ### Problema de autoevaluación
# ¿Cuáles son los valores propios de [[4, 1], [0, 2]]?
# - A) 4 y 1
# - B) 4 y 2
# - C) 1 y 2
# - D) 0 y 4
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es triangular: los valores propios son los de la diagonal.
# 
# </details>

# ## 7.8 · Álgebra lineal en datos y machine learning
# 
# ### Idea intuitiva
# Una tabla de datos (clientes × variables) es una matriz. Las fotos son matrices de píxeles. Las redes neuronales multiplican matrices millones de veces. Por eso el álgebra lineal es el idioma de la inteligencia artificial.
# 
# ### Desarrollo
# **Idea.** Un conjunto de datos es una matriz $X$: filas $=$ observaciones, columnas $=$ variables. La **regresión lineal** busca $\beta$ que minimiza $\|y-X\beta\|^2$, y cumple las **ecuaciones normales**
# 
# $$X^\top X\,\beta=X^\top y\ \Rightarrow\ \beta=(X^\top X)^{-1}X^\top y .$$
# 
# Las redes neuronales son productos de matrices con funciones no lineales; los *embeddings* representan palabras como vectores, y su parecido se mide con la **similitud coseno** $\dfrac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|}$.
# 
# **Ejemplo.** Una imagen de $28\times28$ píxeles es un vector de $784$ números.
# 
# #### 💬 Conversación de estudio: «Matrices que transforman»
# 
# **Tutor Hugo:** Multiplica A = [[1, 2], [3, 4]] por el vector (1, 1).
# 
# **Alumna Mariana:** Fila por columna: (1+2, 3+4) = (3, 7).
# 
# **Hugo:** ¿Cuál es el determinante de A?
# 
# **Mariana:** 1·4 − 2·3 = −2. Como es distinto de cero, A es invertible.
# 
# **Hugo:** ¿Y qué son los valores propios?
# 
# **Mariana:** Los λ tales que A v = λ v para un vector v no nulo: direcciones que la matriz solo estira. Se usan en PCA y en machine learning.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \beta = \left(X^{\top }X\right)^{-1}X^{\top }y$$
# 
# $$\displaystyle \text{Similitud coseno } = u \cdot \frac{v}{|u||v|}$$
# 

# ### Otro ejemplo
# 
# Una imagen de 28×28 píxeles es un vector de 784 números.

# ### Problema de autoevaluación
# En una tabla de datos con 1000 clientes y 12 variables, la matriz X tiene tamaño:
# - A) $12 \times 1000$
# - B) $1000 \times 12$
# - C) $1000 \times 1000$
# - D) $12 \times 12$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Filas = observaciones (1000), columnas = variables (12).
# 
# </details>

# # Bloque 8

# ## 8.1 · Datos, tablas de frecuencia y gráficos
# 
# ### Idea intuitiva
# Una tabla de frecuencias es contar y ordenar: de 30 estudiantes, 12 prefieren manzana, 10 pera y 8 uva. La frecuencia relativa es la parte del total: 12/30 = 40%. Un gráfico muestra lo mismo pero se entiende de un vistazo.
# 
# ### Desarrollo
# **Definiciones.** Una variable es **cualitativa** (categorías) o **cuantitativa** (números; discreta o continua). La **tabla de frecuencias** muestra la frecuencia absoluta $f_i$, la relativa $h_i=\frac{f_i}{n}$ (con $\sum h_i=1$), la acumulada y el porcentaje. En datos agrupados la **marca de clase** es $\frac{L_i+L_s}{2}$. Gráficos: barras (categorías), histograma (continuos), circular (proporciones), caja (dispersión).
# 
# **Ejemplo resuelto.** Notas $6,7,7,8,8,8,9,10$ ($n=8$): $f(8)=3$ y $h(8)=\frac38=37{,}5\%$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Frecuencia relativa } h_{i} = \frac{f_{i}}{n}$$
# 
# $$\displaystyle \text{Marca de clase } = \frac{L_{i} + L_{s}}{2}$$
# 
# $$\displaystyle \sum h_{i} = 1$$
# 

# ### Otro ejemplo
# 
# Notas: 6, 7, 7, 8, 8, 8, 9, 10 → f(8) = 3, h(8) = 3/8 = 37,5%.

# ### Problema de autoevaluación
# En una encuesta a 40 personas, 10 prefieren té. ¿Cuál es su frecuencia relativa?
# - A) 0,10
# - B) 0,25
# - C) 0,40
# - D) 4
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 10/40 = 0,25.
# 
# </details>

# ## 8.2 · Media, mediana y moda
# 
# ### Idea intuitiva
# La media es repartir todo por igual: si 3 amigos tienen 2, 4 y 9 manzanas, juntas son 15 y a cada uno le tocarían 5. La mediana es el del medio al ordenar (4). La moda es lo que más se repite. Si alguien tiene 100 manzanas, la media se dispara, la mediana casi no cambia.
# 
# ### Desarrollo
# **Definiciones.** **Media:** $\bar x=\dfrac{\sum x_i}{n}$ (en datos agrupados, $\dfrac{\sum x_if_i}{n}$). **Mediana:** valor central de los datos ordenados (si $n$ es par, promedio de los dos centrales). **Moda:** valor más frecuente. La media es sensible a valores extremos; la mediana, no.
# 
# **Ejemplo resuelto.** Datos $2,4,4,5,10$: media $=\frac{25}{5}=5$; mediana $=4$; moda $=4$. Si el $10$ fuese $100$, la media subiría a $23$ pero la mediana seguiría en $4$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \bar{x} = \frac{\sum x_{i}}{n}$$
# 
# $$\displaystyle \text{Datos agrupados:}\ \bar{x} = \frac{\sum (x_{i} \cdot f_{i})}{n}$$
# 
# $$\displaystyle \text{Mediana } (n \text{par}) = \text{promedio de los dos centrales}$$
# 

# ### Otro ejemplo
# 
# Datos: 2, 4, 4, 5, 10.
# 
# Media = 25/5 $= 5$;
# 
# mediana $= 4$;
# 
# moda $= 4$.

# ### Problema de autoevaluación
# ¿Cuál es la mediana de 3, 9, 1, 7, 5, 11?
# - A) 5
# - B) 6
# - C) 7
# - D) 5,5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Ordenados: 1, 3, 5, 7, 9, 11 → (5 + 7)/2 $= 6$.
# 
# </details>

# ## 8.3 · Varianza, desviación típica y cuartiles
# 
# ### Idea intuitiva
# Dos cursos pueden tener la misma nota promedio, 7, pero en uno todos sacan entre 6 y 8 y en el otro unos sacan 2 y otros 10. La varianza y la desviación típica miden esa dispersión: qué tan lejos están los datos del promedio.
# 
# ### Desarrollo
# **Definiciones.**
# 
# $$\sigma^2=\frac{\sum(x_i-\bar x)^2}{n},\qquad \sigma=\sqrt{\sigma^2},\qquad s^2=\frac{\sum(x_i-\bar x)^2}{n-1}\ (\text{muestral}),\qquad \mathrm{RIC}=Q_3-Q_1 .$$
# 
# La desviación típica tiene las mismas unidades que los datos. Los cuartiles dividen los datos ordenados en cuatro partes.
# 
# **Ejemplo resuelto.** Datos $2,4,6$: $\bar x=4$; $\sigma^2=\frac{4+0+4}{3}=\frac83$; $\sigma\approx1{,}63$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sigma ^{2} = \frac{\sum \left(x_{i} - \bar{x}\right)^{2}}{n}$$
# 
# $$\displaystyle \sigma = \sqrt{\sigma }^{2}$$
# 
# $$\displaystyle \text{Muestral:}\ s^{2} = \frac{\sum \left(x_{i} - \bar{x}\right)^{2}}{n - 1}$$
# 
# $$\displaystyle \mathrm{RIC} = Q3 - Q1$$
# 

# ### Otro ejemplo
# 
# Datos 2, 4, 6: media 4;
# 
# $$\displaystyle \sigma ^{2} = \frac{4 + 0 + 4}{3} = \frac{8}{3}$$
# 
# $$\displaystyle \sigma \approx 1{,}63$$

# ### Problema de autoevaluación
# Si la varianza de unos datos es 25, ¿cuál es la desviación típica?
# - A) 5
# - B) 25
# - C) 625
# - D) 12,5
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $\sigma = \sqrt{25} = 5$.
# 
# </details>

# ## 8.4 · Experimentos aleatorios, espacio muestral y sucesos
# 
# ### Idea intuitiva
# Lanzar un dado es un experimento aleatorio: no sabes qué saldrá. El espacio muestral es la lista de todo lo que puede pasar: {1, 2, 3, 4, 5, 6}. Un suceso es una parte de esa lista, como «sale par» = {2, 4, 6}.
# 
# ### Desarrollo
# **Definiciones.** Un **experimento aleatorio** no tiene resultado predecible. El **espacio muestral** $\Omega$ es el conjunto de todos los resultados; un **suceso** es un subconjunto de $\Omega$. Seguro $=\Omega$, imposible $=\varnothing$; sucesos **incompatibles** cumplen $A\cap B=\varnothing$. Operaciones: $A\cup B$ (ocurre $A$ o $B$), $A\cap B$ (ambos), $A^c$ (no $A$).
# 
# **Ejemplo resuelto.** Un dado: $\Omega=\{1,\ldots,6\}$; $A=$ «par» $=\{2,4,6\}$, $B=$ «mayor que 4» $=\{5,6\}$; $A\cap B=\{6\}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Operaciones:}\ A \cup B (\text{ocurre } A \text{o } B), A \cap B (\text{ambos}), A^{c} (\text{no ocurre } A)$$
# 

# ### Otro ejemplo
# 
# Lanzar un dado: Ω = {1, 2, 3, 4, 5, 6}.
# 
# A = «par» = {2, 4, 6};
# 
# B = «mayor que 4» = {5, 6};
# 
# A ∩ B = {6}.

# ### Problema de autoevaluación
# Al lanzar dos monedas, ¿cuántos elementos tiene el espacio muestral?
# - A) 2
# - B) 3
# - C) 4
# - D) 8
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. {CC, CS, SC, SS}.
# 
# </details>

# ## 8.5 · Probabilidad: regla de Laplace y axiomas
# 
# ### Idea intuitiva
# Probabilidad = casos que me sirven / casos posibles. En una bolsa con 3 peras y 7 manzanas, la probabilidad de sacar una pera sin mirar es 3/10. Siempre es un número entre 0 (imposible) y 1 (seguro).
# 
# ### Desarrollo
# **Regla de Laplace.** Si los resultados son equiprobables, $P(A)=\dfrac{\text{casos favorables}}{\text{casos posibles}}$.
# 
# **Axiomas de Kolmogórov.** $0\le P(A)\le1$; $P(\Omega)=1$; si $A\cap B=\varnothing$, $P(A\cup B)=P(A)+P(B)$. De ellos:
# 
# $$P(A^c)=1-P(A),\qquad P(A\cup B)=P(A)+P(B)-P(A\cap B).$$
# 
# **Ejemplo resuelto.** Sacar un as de una baraja de $52$: $P=\frac4{52}=\frac1{13}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P(A) = \frac{\text{favorables}}{\text{posibles}}$$
# 
# $$\displaystyle P(A^{c}) = 1 - P(A)$$
# 
# $$\displaystyle P(A \cup B) = P(A) + P(B) - P(A \cap B)$$
# 

# ### Otro ejemplo
# 
# Probabilidad de sacar un as en una baraja de 52: 4/52 = 1/13.

# ### Problema de autoevaluación
# Al lanzar dos dados, ¿cuál es la probabilidad de que sumen 7?
# - A) 1/6
# - B) 1/12
# - C) 7/36
# - D) 1/36
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Casos: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) $= 6$ de 36 = 1/6.
# 
# </details>

# ## 8.6 · Probabilidad condicionada e independencia
# 
# ### Idea intuitiva
# La probabilidad condicionada cambia cuando tienes información. Si sabes que la fruta que sacaron es roja, ya no puede ser una pera verde. Dos sucesos son independientes cuando saber uno no cambia el otro, como lanzar dos monedas.
# 
# ### Desarrollo
# **Definición.** La probabilidad de $A$ sabiendo que ocurrió $B$ es
# 
# $$P(A\mid B)=\frac{P(A\cap B)}{P(B)}\qquad(P(B)>0).$$
# 
# $A$ y $B$ son **independientes** si $P(A\cap B)=P(A)P(B)$ (saber $B$ no cambia la probabilidad de $A$).
# 
# **Ejemplo resuelto.** Urna con $3$ rojas y $2$ azules; se sacan $2$ sin reposición. $P(\text{ambas rojas})=\frac35\cdot\frac24=\frac3{10}$ (la segunda extracción depende de la primera).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P(A|B) = \frac{P(A \cap B)}{P(B)}$$
# 
# $$\displaystyle \text{Independientes:}\ P(A \cap B) = P(A) \cdot P(B)$$
# 

# ### Otro ejemplo
# 
# Una urna con 3 rojas y 2 azules;
# 
# se sacan 2 sin reposición.
# 
# P(ambas rojas) = 3/5 · 2/4 = 3/10.

# ### Problema de autoevaluación
# Se lanza una moneda 3 veces. ¿Cuál es la probabilidad de 3 caras?
# - A) 1/3
# - B) 1/6
# - C) 1/8
# - D) 3/8
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Son independientes: (1/2)³ = 1/8.
# 
# </details>

# ## 8.7 · Probabilidad total y teorema de Bayes
# 
# ### Idea intuitiva
# Bayes responde «dado que pasó esto, ¿cuál fue la causa probable?». Si un test da positivo, ¿qué tan probable es estar enfermo? Depende mucho de qué tan común es la enfermedad. Un árbol de ramas con probabilidades lo hace muy fácil.
# 
# ### Desarrollo
# **Teoremas.** Si $B_1,B_2,\ldots$ dividen el espacio (partición):
# 
# $$P(A)=\sum_iP(A\mid B_i)P(B_i)\ \text{(total)},\qquad P(B_i\mid A)=\frac{P(A\mid B_i)P(B_i)}{P(A)}\ \text{(Bayes)}.$$
# 
# **Ejemplo resuelto.** La máquina 1 hace el $60\%$ de las piezas ($2\%$ defectuosas) y la 2 el $40\%$ ($5\%$ defectuosas):
# 
# $$P(D)=0{,}6\cdot0{,}02+0{,}4\cdot0{,}05=0{,}032,\qquad P(M_2\mid D)=\frac{0{,}4\cdot0{,}05}{0{,}032}=0{,}625 .$$
# 
# **Observación.** Bayes invierte la condición: de «$P(\text{defectuosa}\mid\text{máquina})$» a «$P(\text{máquina}\mid\text{defectuosa})$».
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P(A) = \sum P(A|B_{i}) \cdot P(B_{i})$$
# 
# $$\displaystyle P(B_{i}|A) = P(A|B_{i}) \cdot \frac{P(B_{i})}{P(A)}$$
# 

# ### Otro ejemplo
# 
# Máquina 1 hace el 60% de piezas con 2% defectuosas;
# 
# máquina 2 el 40% con 5%.
# 
# P(defectuosa) = 0,6·0,02 + 0,4·0,05 = 0,032.
# 
# P(M2|defectuosa) = 0,02/0,032 = 0,625.

# ### Problema de autoevaluación
# Una enfermedad afecta al 1%. Un test detecta al 90% de enfermos y da falso positivo al 10% de sanos. Si das positivo, la probabilidad de estar enfermo es aproximadamente:
# - A) 90%
# - B) 8,3%
# - C) 50%
# - D) 1%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. P(+) = 0,01·0,9 + 0,99·0,1 = 0,108. P(E|+) = 0,009/0,108 ≈ 0,083.
# 
# </details>

# ## 8.8 · Variables aleatorias, esperanza y varianza
# 
# ### Idea intuitiva
# Una variable aleatoria pone un número a cada resultado de un experimento. La esperanza es lo que ganarías en promedio si repitieras el juego muchísimas veces. Si una rifa vende boletos de \$1 y el premio esperado por boleto es \$0,60, en promedio pierdes.
# 
# ### Desarrollo
# **Definiciones.** Una **variable aleatoria** asigna un número a cada resultado. Discreta: función de probabilidad con $\sum P(x_i)=1$. Continua: función de densidad (la probabilidad es un área).
# 
# $$E[X]=\sum x_iP(x_i),\qquad \operatorname{Var}(X)=E[X^2]-(E[X])^2 .$$
# 
# **Ejemplo resuelto.** Un juego paga $\$10$ con probabilidad $0{,}2$ y $\$0$ con $0{,}8$: $E=10\cdot0{,}2=\$2$. Pagar menos de $\$2$ por jugar da ventaja al jugador.
# 
# ### Resultados y fórmulas
# 
# - E[X] = Σ xᵢ·P(xᵢ)
# - Var(X) = E[X²] − (E[X])²
# $$\displaystyle \sum P(x_{i}) = 1$$
# 

# ### Otro ejemplo
# 
# Un juego paga \$10 con probabilidad 0,2 y \$0 con 0,8: E = 10·0,2 = \$2.

# ### Problema de autoevaluación
# Si X toma los valores 1, 2 y 3 con probabilidades 0,2, 0,5 y 0,3, ¿cuánto vale E[X]?
# - A) 2
# - B) 2,1
# - C) 1,9
# - D) 2,5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 0,2 + 1,0 + 0,9 = 2,1.
# 
# </details>

# ## 8.9 · Distribuciones binomial, Bernoulli y Poisson
# 
# ### Idea intuitiva
# Binomial: cuántos éxitos hay en varios intentos, como cuántas caras salen en 10 lanzamientos de moneda. Poisson: cuántos eventos pasan en un tiempo, como cuántos clientes llegan a una tienda por hora.
# 
# ### Desarrollo
# **Distribuciones.** *Bernoulli:* un ensayo con éxito (prob. $p$) o fracaso. *Binomial* $B(n,p)$: número de éxitos en $n$ ensayos independientes. *Poisson* $(\lambda)$: número de eventos en un intervalo con tasa media $\lambda$.
# 
# $$P(X=k)=\binom nk p^k(1-p)^{n-k},\ \ E=np,\ \operatorname{Var}=np(1-p);\qquad P(X=k)=\frac{\lambda^ke^{-\lambda}}{k!},\ \ E=\operatorname{Var}=\lambda .$$
# 
# **Ejemplo resuelto.** $4$ lanzamientos de moneda, $P(2\text{ caras})=\binom42(0{,}5)^4=\frac6{16}=0{,}375$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Binomial:}\ P(X = k) = C(n,k) \cdot p^{k} \cdot \left(1 - p\right)^{n-k}, E = np, \operatorname{Var} = np(1 - p)$$
# 
# $$\displaystyle \text{Poisson:}\ P(X = k) = \frac{\lambda ^{k}e^{- \lambda}}{k!}, E = \operatorname{Var} = \lambda$$
# 

# ### Otro ejemplo
# 
# Se lanza una moneda 4 veces: P(2 caras) = C(4,2)·0,5⁴ = 6/16 = 0,375.

# ### Problema de autoevaluación
# Un examen tiene 10 preguntas con 4 opciones. Si respondes al azar, ¿cuántas aciertas en promedio?
# - A) 2
# - B) 2,5
# - C) 4
# - D) 5
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. E = np = 10·0,25 = 2,5.
# 
# </details>

# ## 8.10 · Distribución normal
# 
# ### Idea intuitiva
# Si mides la estatura de mil personas, la mayoría estará cerca del promedio y pocas serán muy altas o muy bajas: se forma una campana. En la campana normal, casi todos (95%) están a menos de dos desviaciones del promedio.
# 
# ### Desarrollo
# **Definición.** La **distribución normal** $N(\mu,\sigma)$ tiene forma de campana, simétrica respecto a $\mu$. **Regla 68–95–99,7:** aproximadamente el $68\%$, $95\%$ y $99{,}7\%$ de los datos están a menos de $1$, $2$ y $3$ desviaciones típicas de la media. Se **estandariza** con
# 
# $$z=\frac{x-\mu}{\sigma}\sim N(0,1).$$
# 
# **Ejemplo resuelto.** Estaturas con $\mu=170$ cm y $\sigma=8$ cm: el $95\%$ mide entre $170\pm16$, es decir $154$ y $186$ cm. Una persona de $186$ cm tiene $z=2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle z = \frac{x - \mu}{\sigma }$$
# 
# $$\displaystyle P(\mu - \sigma < X < \mu + \sigma) \approx 68\%$$
# 
# $$\displaystyle \pm 2\sigma \approx 95\%$$
# 
# $$\displaystyle \pm 3\sigma \approx 99{,}7\%$$
# 

# ### Otro ejemplo
# 
# Estaturas con μ = 170 cm y σ = 8 cm: el 95% mide entre 154 y 186 cm.

# ### Problema de autoevaluación
# Si una nota tiene $\mu = 70$ y $\sigma = 10$, ¿cuál es el valor z de una nota de 85?
# - A) 1
# - B) 1,5
# - C) 2
# - D) 15
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. z = (85 − 70)/10 = 1,5.
# 
# </details>

# ## 8.11 · Muestreo, inferencia e intervalos de confianza
# 
# ### Idea intuitiva
# No puedes probar toda la olla de sopa, pero con una cucharada bien revuelta sabes cómo está. Eso es una muestra. Un intervalo de confianza es decir: «la sal está entre tal y tal nivel, y estoy 95% seguro».
# 
# ### Desarrollo
# **Definiciones.** *Población* es el total; *muestra*, una parte. Un *parámetro* describe la población; un *estadístico*, la muestra. Por el **teorema central del límite**, la media muestral es aproximadamente normal con **error estándar** $\sigma/\sqrt n$. Un **intervalo de confianza** del $95\%$ para la media es
# 
# $$\bar x\pm1{,}96\,\frac{\sigma}{\sqrt n}.$$
# 
# **Ejemplo resuelto.** $n=100$, $\bar x=50$, $\sigma=10$: error estándar $=1$, IC $=50\pm1{,}96=(48{,}04;\ 51{,}96)$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{IC 95\% para la media:}\ \bar{x} \pm 1{,}96 \cdot \frac{\sigma }{\sqrt{n}}$$
# 
# $$\displaystyle \text{Error estándar } = \frac{\sigma }{\sqrt{n}}$$
# 

# ### Otro ejemplo
# 
# Muestra de 100 con x̄ = 50 y σ = 10: IC 95% = 50 ± 1,96 = (48,04;
# 
# 51,96).

# ### Problema de autoevaluación
# Si se aumenta el tamaño de la muestra, el intervalo de confianza se vuelve:
# - A) Más ancho
# - B) Más estrecho
# - C) Igual
# - D) Imposible de calcular
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El error $\frac{\sigma }{\sqrt{n}}$ disminuye al crecer n.
# 
# </details>

# ## 8.12 · Pruebas de hipótesis y A/B testing
# 
# ### Idea intuitiva
# Una prueba de hipótesis es un juicio: se supone inocente (no hay efecto) hasta que la evidencia demuestre lo contrario. El p-valor dice qué tan sorprendentes serían los datos si fuera inocente; si es muy pequeño, se rechaza la inocencia.
# 
# ### Desarrollo
# **Método.** Se plantean $H_0$ (no hay efecto) y $H_1$ (sí lo hay). El **p-valor** es la probabilidad de observar datos tan extremos o más si $H_0$ fuera cierta. Si $p<\alpha$ (usualmente $0{,}05$), se rechaza $H_0$. *Error tipo I:* rechazar $H_0$ siendo cierta; *tipo II:* no rechazarla siendo falsa.
# 
# **Ejemplo resuelto (A/B).** Una web prueba dos botones: A convierte $5{,}0\%$ y B $5{,}8\%$, con $p=0{,}01<0{,}05$: la diferencia es estadísticamente significativa.
# 
# **Aviso.** Un $p$ pequeño no mide la *importancia* práctica del efecto, solo que es poco probable que sea azar.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Rechazar } H_{0} \text{si } p - \text{valor } < \alpha$$
# $$\displaystyle \text{Error tipo I:}\ \text{rechazar } H_{0} \text{siendo cierta}$$
# - Error tipo II: no rechazarla siendo falsa
# 

# ### Otro ejemplo
# 
# Una web prueba dos botones: A convierte 5,0% y B 5,8%, p = 0,01 < 0,05 ⇒ la diferencia es significativa.

# ### Problema de autoevaluación
# Con α = 0,05 se obtiene p-valor = 0,20. ¿Qué se concluye?
# - A) Se rechaza $H_{0}$
# - B) No se rechaza $H_{0}$
# - C) Se acepta $H_{1}$
# - D) El test es inválido
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 0,20 > 0,05: no hay evidencia suficiente.
# 
# </details>

# ## 8.13 · Correlación y coeficiente de Pearson
# 
# ### Idea intuitiva
# La correlación mide si dos cosas suben o bajan juntas, como las horas de estudio y las notas. Cuidado: que vayan juntas no significa que una cause la otra. En verano suben las ventas de helados y también los ahogamientos, pero el helado no causa ahogamientos: los dos dependen del calor.
# 
# ### Desarrollo
# **Definición.** El **coeficiente de correlación de Pearson** mide la relación lineal entre dos variables:
# 
# $$r=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\cdot\sum(y_i-\bar y)^2}},\qquad -1\le r\le1 .$$
# 
# $r\approx1$: relación positiva fuerte; $r\approx-1$: negativa fuerte; $r\approx0$: sin relación *lineal*.
# 
# **Ejemplo.** Horas de estudio y nota suelen tener $r\approx0{,}8$. **Correlación no implica causalidad:** las ventas de helados y los ahogamientos se correlacionan porque ambos aumentan en verano.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle r = \frac{\sum (x_{i} - \bar{x})(y_{i} - ȳ)}{\sqrt{\sum \left(x_{i} - \bar{x}\right)^{2} \cdot \sum \left(y_{i} - ȳ\right)^{2}}}$$
# 
# $$\displaystyle - 1 \le r \le 1$$
# 

# ### Otro ejemplo
# 
# Horas de estudio y nota suelen tener r ≈ 0,8: relación positiva fuerte.

# ### Problema de autoevaluación
# Un coeficiente de correlación r = −0,92 indica:
# - A) Relación positiva fuerte
# - B) Relación negativa fuerte
# - C) No hay relación
# - D) Causalidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cerca de −1: cuando una sube, la otra baja.
# 
# </details>

# ## 8.14 · Regresión lineal y evaluación de predicciones
# 
# ### Idea intuitiva
# La regresión traza la recta que mejor pasa entre los puntos para predecir. Si cada hora de estudio sube la nota en promedio 5 puntos, puedes estimar la nota de quien estudie 8 horas. $R^{2}$ dice qué tan bien predice la recta.
# 
# ### Desarrollo
# **Definición.** La **recta de regresión** $\hat y=a+bx$ minimiza la suma de los errores al cuadrado (mínimos cuadrados):
# 
# $$b=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2},\qquad a=\bar y-b\bar x,\qquad R^2=r^2,\qquad \mathrm{MSE}=\frac{\sum(y_i-\hat y_i)^2}{n}.$$
# 
# $R^2$ es la fracción de la variación explicada por el modelo.
# 
# **Ejemplo resuelto.** Con $\hat y=20+5x$ (nota según horas de estudio), para $8$ horas se predice $20+40=60$ puntos.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle b = \frac{\sum (x_{i} - \bar{x})(y_{i} - ȳ)}{\sum \left(x_{i} - \bar{x}\right)^{2}}$$
# 
# $$\displaystyle a = ȳ - b \cdot \bar{x}$$
# 
# $$\displaystyle R^{2} = r^{2}$$
# 
# $$\displaystyle \mathrm{MSE} = \frac{\sum \left(y_{i} - ŷ_{i}\right)^{2}}{n}$$
# 

# ### Otro ejemplo
# 
# Si ŷ = 20 + 5x (nota según horas), con 8 horas se predice 20 + 40 = 60 puntos.

# ### Problema de autoevaluación
# Si r = 0,9, ¿qué porcentaje de la variación de y explica el modelo?
# - A) 90%
# - B) 81%
# - C) 9%
# - D) 0,9%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. R² = 0,9² = 0,81.
# 
# </details>

# ## 8.15 · Estadística bayesiana
# 
# ### Idea intuitiva
# El enfoque bayesiano es pensar como un detective: empiezas con una sospecha (prior), encuentras pistas (datos) y actualizas tu creencia (posterior). Cada pista nueva te acerca más a la verdad.
# 
# ### Desarrollo
# **Idea.** En estadística **bayesiana** el parámetro tiene una distribución que se actualiza con los datos:
# 
# $$\underbrace{P(\theta\mid\text{datos})}_{\text{posterior}}\ \propto\ \underbrace{P(\text{datos}\mid\theta)}_{\text{verosimilitud}}\ \cdot\ \underbrace{P(\theta)}_{\text{prior}}.$$
# 
# **Ejemplo.** Un filtro de spam empieza creyendo que el $20\%$ de los correos son spam (prior) y actualiza esa creencia según las palabras que aparecen. Es la base de muchos modelos de inteligencia artificial.
# 
# #### 💬 Conversación de estudio: «Datos y azar»
# 
# **Profesora Sandra:** Se lanzan dos dados. ¿Probabilidad de que sumen 7?
# 
# **Alumno Tomás:** Hay 6 combinaciones de 36: 1/6.
# 
# **Sandra:** ¿Y la media de 4, 6 y 8?
# 
# **Tomás:** 6. La varianza es ((−2)² + 0 + 2²)/3 = 8/3 y la desviación ≈ 1,63.
# 
# **Sandra:** ¿Y si te dicen que una prueba positiva…?
# 
# **Tomás:** Uso Bayes: no basta la sensibilidad; importa cuánta gente tiene la enfermedad.
# 
# ### Resultados y fórmulas
# 
# - Posterior ∝ Verosimilitud × Prior
# 

# ### Otro ejemplo
# 
# Un filtro de spam empieza creyendo que 20% de correos son spam y actualiza esa creencia según las palabras que aparecen.

# ### Problema de autoevaluación
# En el enfoque bayesiano, la distribución a posteriori se obtiene combinando:
# - A) Media y moda
# - B) El prior y la verosimilitud
# - C) Dos muestras
# - D) La varianza y el rango
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Posterior $\propto$ verosimilitud × prior.
# 
# </details>

# # Bloque 11

# ## 11.1 · Números complejos
# 
# ### Idea intuitiva
# Durante siglos se dijo que no existe la raíz de un número negativo. Los matemáticos inventaron i, un número «imaginario» con $i^{2} = - 1$, y con él todo encaja. Un complejo es como una dirección en un mapa: un paso hacia el este (parte real) y otro hacia el norte (parte imaginaria).
# 
# ### Desarrollo
# **Definición.** Un **número complejo** es $z=a+bi$ con $a,b\in\mathbb R$ e $i^2=-1$. Se representa en el plano ($a$ en el eje real, $b$ en el imaginario).
# 
# $$\begin{gathered}|z|=\sqrt{a^2+b^2},\qquad \bar z=a-bi,\qquad (a+bi)(c+di)=(ac-bd)+(ad+bc)i \\ e^{i\theta}=\cos\theta+i\operatorname{sen}\theta\ \text{(Euler)}.\end{gathered}$$
# 
# **Ejemplo resuelto.** $(2+3i)(1-i)=2-2i+3i-3i^2=2+i+3=5+i$. Sirven en electricidad, señales y física cuántica.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle |z| = \sqrt{a^{2} + b^{2}}$$
# 
# $$\displaystyle \text{conjugado } \bar{z} = a - bi$$
# 
# $$\displaystyle (a + bi)(c + di) = (ac - bd) + (ad + bc)i$$
# 
# $$\displaystyle \text{Euler:}\ e^{i\theta} = \cos \theta + i \operatorname{sen} \theta$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle (2 + 3i)(1 - i) = 2 - 2i + 3i - 3i^{2} = 5 + i$$

# ### Problema de autoevaluación
# ¿Cuánto vale $i^{4}$?
# - A) −1
# - B) i
# - C) 1
# - D) −i
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $i^{2} = - 1$ ⇒ $i^{4} = \left(- 1\right)^{2} = 1$.
# 
# </details>

# ## 11.2 · Ecuaciones diferenciales ordinarias
# 
# ### Idea intuitiva
# Una ecuación diferencial describe cómo cambia algo. «La población crece en proporción a cuántos hay» es una; su solución dice cuántos habrá en cualquier momento. Es como conocer la velocidad en cada instante y querer saber dónde estarás.
# 
# ### Desarrollo
# **Definición.** Una **ecuación diferencial ordinaria** relaciona una función con sus derivadas. Dos modelos básicos: $\dfrac{dy}{dt}=ky$ (crecimiento o decaimiento) y $y''+\omega^2y=0$ (oscilaciones). Métodos: separación de variables $\int\frac{dy}{g(y)}=\int f(t)\,dt$, factor integrante y ecuación característica.
# 
# $$\frac{dy}{dt}=ky\ \Rightarrow\ y=y_0e^{kt}.$$
# 
# **Ejemplo (enfriamiento de Newton).** $\dfrac{dT}{dt}=-k(T-T_{\text{amb}})$: la solución es $T=T_{\text{amb}}+(T_0-T_{\text{amb}})e^{-kt}$; un café se enfría exponencialmente hacia la temperatura ambiente.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{dy}{dt} = ky \Rightarrow \text{y } = y_{0}e^{kt}$$
# 
# $$\displaystyle \text{Separables:}\ \frac{\int dy}{g(y)} = \int f(t)dt$$
# 

# ### Otro ejemplo
# 
# Enfriamiento de Newton: dT/dt = −k(T − T_amb).
# 
# Un café se enfría exponencialmente hacia la temperatura ambiente.

# ### Problema de autoevaluación
# ¿Cuál es la solución de dy/dt $= 3y$ con y(0) = 2?
# - A) y $= 3e^{2t}$
# - B) y $= 2e^{3t}$
# - C) y $= 2 + 3t$
# - D) y $= e^{3t}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. y $= y_{0}e^{kt} = 2e^{3t}$.
# 
# </details>

# ## 11.3 · Sistemas de EDO, Laplace y Fourier
# 
# ### Idea intuitiva
# Fourier descubrió que cualquier sonido es una mezcla de ondas simples, como un jugo de frutas mezcladas que puedes separar en cada fruta. Así funcionan los ecualizadores y la compresión MP3. Laplace convierte problemas de cambio en álgebra más fácil.
# 
# ### Desarrollo
# **Ideas.** Un **sistema de EDO** modela varias variables que interactúan (depredador–presa). La **transformada de Laplace**
# 
# $$\begin{gathered}\mathcal L\{f(t)\}=\int_0^\infty e^{-st}f(t)\,dt \\ \mathcal L\{1\}=\frac1s,\qquad \mathcal L\{e^{at}\}=\frac1{s-a}\end{gathered}$$
# 
# convierte ecuaciones diferenciales en ecuaciones algebraicas (control, circuitos). Las **series de Fourier** descomponen una señal periódica en senos y cosenos; son la base del procesamiento de audio e imagen (MP3, JPEG).
# 
# **Ejemplo.** Un ecualizador de audio usa Fourier para separar graves (baja frecuencia) de agudos (alta).
# 
# ### Resultados y fórmulas
# 
# - ℒ{f(t)} = ∫₀^∞ e^(−st)f(t)dt
# - ℒ{1} = 1/s
# - ℒ{e^(at)} = 1/(s − a)
# 

# ### Otro ejemplo
# 
# Un ecualizador de audio usa Fourier para separar graves (baja frecuencia) de agudos (alta frecuencia).

# ### Problema de autoevaluación
# La herramienta que descompone una señal periódica en senos y cosenos es:
# - A) Transformada de Laplace
# - B) Serie de Fourier
# - C) Regla de Cramer
# - D) Método de Newton
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Fourier.
# 
# </details>

# ## 11.4 · Métodos numéricos y análisis de errores
# 
# ### Idea intuitiva
# Cuando una ecuación no se puede resolver exacto, la computadora prueba y corrige, acercándose cada vez más, como jugar «frío o caliente» buscando un objeto escondido. Newton-Raphson se acerca muy rápido usando rectas tangentes.
# 
# ### Desarrollo
# **Métodos.** *Bisección:* se divide a la mitad un intervalo donde $f$ cambia de signo. *Newton–Raphson:* usa la tangente y converge rápido:
# 
# $$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)} .$$
# 
# **Errores.** *Redondeo* (precisión finita del computador) y *truncamiento* (cortar un proceso infinito).
# 
# **Ejemplo resuelto.** Para $\sqrt2$ se resuelve $x^2-2=0$ desde $x_0=1$: $x_1=1-\frac{-1}{2}=1{,}5$; $x_2=1{,}5-\frac{0{,}25}{3}\approx1{,}4167$ (el valor real es $1{,}4142\ldots$).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Newton:}\ x_{n+1} = x_{n} - \frac{f(x_{n})}{f'(x_{n})}$$
# 

# ### Otro ejemplo
# 
# Para $\sqrt{2}$ resolvemos x² − 2 = 0 desde x₀ = 1: x₁ = 1 − (−1)/2 = 1,5;
# 
# $$\displaystyle x_{2} = 1{,}5 - \frac{0{,}25}{3} \approx 1{,}4167$$

# ### Problema de autoevaluación
# El método de bisección requiere que $f(a)$ y $f(b)$ tengan:
# - A) El mismo signo
# - B) Signos opuestos
# - C) Valor cero
# - D) Derivada cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Así el teorema de Bolzano garantiza una raíz en medio.
# 
# </details>

# ## 11.5 · Optimización con restricciones
# 
# ### Idea intuitiva
# Optimizar es encontrar lo mejor posible con lo que tienes, como armar la mejor dieta con un presupuesto. El descenso de gradiente baja una montaña con niebla dando pasos siempre hacia donde el suelo baja más: así aprenden las inteligencias artificiales.
# 
# ### Desarrollo
# **Idea.** Encontrar el mejor valor de una función sujeto a condiciones. Con restricciones de igualdad se usan **multiplicadores de Lagrange**; hay también programación lineal y convexa. El **descenso de gradiente** minimiza paso a paso:
# 
# $$\theta\leftarrow\theta-\alpha\,\nabla f(\theta),\qquad \alpha=\text{tasa de aprendizaje}.$$
# 
# **Ejemplo resuelto.** Minimizar $f(x)=x^2$ con $\alpha=0{,}1$ desde $x=5$: $f'(x)=2x$, así $x\leftarrow5-0{,}1\cdot10=4$, luego $3{,}2$, $2{,}56,\ldots\to0$. Así se entrenan los modelos de IA.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Descenso de gradiente:}\ \theta \leftarrow \theta - \alpha \cdot \nabla f(\theta), \alpha = \text{tasa de aprendizaje}$$
# 

# ### Otro ejemplo
# 
# Minimizar $f(x) = x^{2}$ con α = 0,1 desde $x = 5$: x ← 5 − 0,1·10 = 4;
# 
# luego 3,2;
# 
# 2,56...
# 
# tiende a 0.

# ### Problema de autoevaluación
# En el descenso de gradiente, si la tasa de aprendizaje es demasiado grande:
# - A) Converge más lento
# - B) Puede no converger y oscilar
# - C) Siempre llega al mínimo exacto
# - D) No cambia nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los pasos saltan por encima del mínimo.
# 
# </details>

# ## 11.6 · Procesos estocásticos y cadenas de Markov
# 
# ### Idea intuitiva
# Una cadena de Markov es un sistema que salta entre estados y solo recuerda dónde está ahora, no cómo llegó. El clima de mañana depende del de hoy, no del de la semana pasada. Con suficientes saltos se llega a un equilibrio.
# 
# ### Desarrollo
# **Definición.** Una **cadena de Markov** pasa entre estados con probabilidades que dependen solo del estado actual. Se describe con una **matriz de transición** $P$ y su distribución evoluciona como $\pi_{n+1}=\pi_nP$. La **distribución estacionaria** cumple $\pi=\pi P$.
# 
# **Ejemplo resuelto.** Si hoy hay sol, mañana hay sol con $0{,}8$ y lluvia con $0{,}2$; si llueve, sol con $0{,}4$ y lluvia con $0{,}6$. En equilibrio, $0{,}2\,\pi_{\text{sol}}=0{,}4\,\pi_{\text{lluvia}}\Rightarrow\pi_{\text{sol}}=2\pi_{\text{lluvia}}$, y como suman $1$: $\pi_{\text{sol}}=\frac23$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \pi _{n+1} = \pi _{n} \cdot P$$
# 
# $$\displaystyle \text{Estacionaria:}\ \pi = \pi \cdot P$$
# 

# ### Otro ejemplo
# 
# Clima: si hoy hay sol, mañana hay sol con 0,8 y lluvia con 0,2;
# 
# si llueve, sol 0,4 y lluvia 0,6.
# 
# A largo plazo: 2/3 de días soleados.

# ### Problema de autoevaluación
# La propiedad de Markov dice que el futuro depende:
# - A) De todo el pasado
# - B) Solo del estado actual
# - C) Del estado inicial
# - D) De nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es la propiedad de 'falta de memoria'.
# 
# </details>

# ## 11.7 · Teoría de la información y entropía
# 
# ### Idea intuitiva
# La entropía mide la sorpresa o incertidumbre. Lanzar una moneda justa tiene más sorpresa que una moneda con dos caras iguales (siempre sabes el resultado). Se mide en bits: preguntas de sí o no necesarias para adivinar.
# 
# ### Desarrollo
# **Definición.** La **entropía** mide la incertidumbre de una variable en bits:
# 
# $$H(X)=-\sum_ip_i\log_2p_i .$$
# 
# Una moneda justa tiene $1$ bit; una moneda que siempre sale cara, $0$. Se usa en compresión de datos y en árboles de decisión (ganancia de información).
# 
# **Ejemplo resuelto.** Dado justo: $H=-6\cdot\frac16\log_2\frac16=\log_26\approx2{,}58$ bits.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle H(X) = - \sum p_{i} \cdot \log _{2}p_{i}$$
# 

# ### Otro ejemplo
# 
# Dado justo: H = log₂ 6 ≈ 2,58 bits.

# ### Problema de autoevaluación
# ¿Cuál es la entropía de una moneda justa?
# - A) 0 bits
# - B) 0,5 bits
# - C) 1 bit
# - D) 2 bits
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $- 2 \cdot (0{,}5 \cdot \log _{2}0{,}5) = 1$.
# 
# </details>

# ## 11.8 · Matemática discreta y teoría de grafos
# 
# ### Idea intuitiva
# Un grafo es un mapa de puntos unidos por líneas: ciudades y carreteras, personas y amistades, páginas web y enlaces. Con grafos tu GPS encuentra la ruta más corta y las redes sociales te sugieren amigos.
# 
# ### Desarrollo
# **Definiciones.** Un **grafo** tiene vértices (nodos) y aristas (conexiones); puede ser dirigido o no, con pesos o sin ellos. El **grado** de un vértice es el número de aristas que lo tocan. Un **árbol** es un grafo conexo sin ciclos.
# 
# $$\sum_v\deg(v)=2\cdot\#\text{aristas},\qquad \text{un árbol con }n\text{ vértices tiene }n-1\text{ aristas}.$$
# 
# **Aplicación.** Google Maps modela las calles como un grafo con pesos (distancias o tiempos) y busca el camino más corto con el algoritmo de Dijkstra.
# 
# #### 💬 Conversación de estudio: «Más allá del cálculo»
# 
# **Profesor Emilio:** Define i.
# 
# **Estudiante Valentina:** i² = −1, y un número complejo es a + bi.
# 
# **Emilio:** ¿Para qué sirven?
# 
# **Valentina:** Para las raíces de x² + 1 = 0, y en señales, circuitos y vibraciones.
# 
# **Emilio:** ¿Y las cadenas de Markov?
# 
# **Valentina:** Modelan sistemas que pasan de un estado a otro con probabilidades que solo dependen del estado actual, como el clima o PageRank.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sum \text{grados } = 2 \times \text{número de aristas}$$
# - Árbol con n vértices tiene n − 1 aristas
# 

# ### Otro ejemplo
# 
# Google Maps modela calles como un grafo con pesos (distancias o tiempos) y busca el camino más corto.

# ### Problema de autoevaluación
# Un árbol con 10 vértices tiene:
# - A) 10 aristas
# - B) 9 aristas
# - C) 11 aristas
# - D) 45 aristas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $n - 1 = 9$.
# 
# </details>
