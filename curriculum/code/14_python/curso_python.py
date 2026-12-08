#!/usr/bin/env python
# coding: utf-8

# # Python
# 
# Programa desde cero: variables, estructuras, funciones, clases y análisis de datos con NumPy y pandas. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **PY1**: 1. Qué es programar y tu primer programa; 2. Variables y tipos de datos; 3. Operadores y entrada de datos; 4. Condicionales: if, elif y else; 5. Bucles: for y while
# - **PY2**: 1. Listas; 2. Tuplas y conjuntos; 3. Diccionarios; 4. Funciones; 5. Comprensiones de lista y lambda; 6. Archivos y manejo de errores
# - **PY3**: 1. Módulos y librerías; 2. Clases y objetos; 3. Herencia y polimorfismo; 4. Generadores y decoradores; 5. NumPy: cálculo con arreglos; 6. pandas: tablas de datos; 7. Pruebas y buenas prácticas; 8. Mini proyecto: analizar ventas
# - **PY4**: 1. Type hints y dataclasses; 2. Iteradores y gestores de contexto; 3. Concurrencia: hilos, procesos y asyncio; 4. Expresiones regulares, fechas y texto; 5. Bases de datos desde Python; 6. Pruebas automáticas con unittest y mocks
# - **PY5**: 1. Patrones de diseño en Python; 2. Rendimiento: medir antes de optimizar; 3. Empaquetado, logging y configuración; 4. APIs web con FastAPI; 5. Seguridad y buenas prácticas; 6. Criterio senior: diseño, revisión y liderazgo técnico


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


# # Bloque PY1

# ## PY1.1 · Qué es programar y tu primer programa
# 
# ### Explicado fácil
# Programar es darle instrucciones a la computadora, como una receta de cocina: paso a paso y sin ambigüedades. La computadora hace exactamente lo que dices, ni más ni menos, y por eso las instrucciones deben ser claras. Python es un lenguaje que se lee casi como inglés, ideal para empezar.
# 
# ### Desarrollo
# **Qué es un programa.** Una lista de instrucciones que la computadora ejecuta **de arriba hacia abajo**. Python es un lenguaje *interpretado*: el intérprete lee el código y lo ejecuta línea por línea, por eso es ideal para aprender, probar ideas y automatizar. Se usa en análisis de datos, inteligencia artificial, web, automatización y ciencia.
# 
# **Primer programa.** `print()` muestra información en pantalla. Los comentarios empiezan con `#`; la computadora los ignora y son notas para personas.
# 
# ```python
# # Mi primer programa
# print("¡Hola, mundo!")
# print(2 + 3)
# ```
# 
# Salida: `¡Hola, mundo!` y `5`.
# 
# **Errores comunes.** Python distingue mayúsculas de minúsculas (`Print` falla; `print` funciona); olvidar comillas o paréntesis produce un `SyntaxError`. Leer el mensaje de error, que indica la línea, es la mitad de la solución.
# 
# ### Sintaxis clave
# 
# ```python
# print(valor) muestra en pantalla
# # comentario
# Python distingue mayúsculas y minúsculas
# Se ejecuta de arriba hacia abajo
# ```
# 


# Mi primer programa
print("Hola, mundo")
print("Aprendo Python")
print(2 + 3)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Aprendo Python
# 5
# ```
# 
# </details>

# ### Ejercicios
# 1. Escribe un programa que muestre tu nombre.
# 2. ¿Para qué sirve el símbolo #?
# 3. ¿Qué muestra print(10 - 4)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. print("Tu nombre")
# 2. Para escribir comentarios que Python ignora
# 3. 6
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace la función print()?
# - A) Suma números
# - B) Guarda un archivo
# - C) Muestra información en pantalla
# - D) Borra una variable
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. print() escribe en la pantalla el valor que le des.
# 
# </details>

# ## PY1.2 · Variables y tipos de datos
# 
# ### Explicado fácil
# Una variable es una cajita con etiqueta donde guardas algo para usarlo después. Si escribes edad = 25, estás poniendo el número 25 en una caja llamada edad. Después puedes pedirle a la caja su contenido las veces que quieras. Cada caja guarda un tipo de cosa: números, texto o verdadero/falso.
# 
# ### Desarrollo
# **Variables.** Una variable asocia un **nombre** a un **valor** con `=`. Tipos básicos: `int` (enteros), `float` (decimales), `str` (texto entre comillas) y `bool` (`True`/`False`). `type(x)` muestra el tipo; `int()`, `float()` y `str()` convierten.
# 
# ```python
# edad = 20          # int
# altura = 1.68      # float
# nombre = "Ana"     # str
# activo = True      # bool
# print(type(altura))          # <class 'float'>
# print(int("15") + 5)         # 20
# ```
# 
# **Nombres.** Empiezan con letra o guion bajo, sin espacios; se recomienda `minusculas_con_guion_bajo` (`nombre_completo`). Se puede cambiar el valor en cualquier momento (`edad = 21`). **Error típico:** `"5" + 3` falla porque mezcla texto y número; hay que convertir: `int("5") + 3`.
# 
# ### Sintaxis clave
# 
# ```python
# nombre = valor
# int: 5
# float: 3.14
# str: "texto"
# bool: True / False
# type(x)
# convertir: int(), float(), str()
# ```
# 


nombre = "Ana"
edad = 28
altura = 1.65
es_estudiante = True
print(nombre, edad, altura, es_estudiante)
print(type(edad), type(altura), type(nombre))
print(int("12") + 3)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28 1.65 True
# <class 'int'> <class 'float'> <class 'str'>
# 15
# ```
# 
# </details>

# ### Ejercicios
# 1. Crea una variable ciudad con el valor "Quito".
# 2. ¿Qué tipo es True?
# 3. ¿Qué resultado da int("7") + 1?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. ciudad = "Quito"
# 2. bool
# 3. 8
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo de dato es 3.14?
# - A) bool
# - B) int
# - C) float
# - D) str
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Los números con punto decimal son float.
# 
# </details>

# ## PY1.3 · Operadores y entrada de datos
# 
# ### Explicado fácil
# Los operadores son los signos de la calculadora: más, menos, por, entre. Python además puede preguntar cosas al usuario con input(), como un camarero que toma tu pedido. Lo que el usuario escribe llega siempre como texto, aunque sean números, así que hay que convertirlo.
# 
# ### Desarrollo
# **Operadores aritméticos.** `+ - *`, `/` (división decimal), `//` (cociente entero), `%` (resto) y `**` (potencia). Precedencia: potencias, luego `* / // %`, luego `+ -`.
# 
# ```python
# print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)   # 3.5 3 1 8
# ```
# 
# **Comparación y lógica.** `== != < > <= >=` devuelven `True` o `False`; se combinan con `and`, `or`, `not`.
# 
# **Entrada.** `input()` **siempre** devuelve `str`; se convierte con `int()` o `float()`. Las **f-strings** insertan valores en un texto.
# 
# ```python
# n = int(input("Edad: "))
# print(f"Dentro de 5 años tendrás {n + 5}")
# ```
# 
# ### Sintaxis clave
# 
# ```python
# 7 // 2 = 3
# 7 % 2 = 1
# 2 ** 3 = 8
# f"Hola {nombre}"
# and / or / not
# ```
# 


a = 17
b = 5
print(a + b, a - b, a * b)
print(a / b, a // b, a % b, a ** 2)
print(a > b and b > 10)
nombre = "Luis"
print(f"Hola {nombre}, tienes {a} años")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 22 12 85
# 3.4 3 2 289
# False
# Hola Luis, tienes 17 años
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Resultado de 2 ** 4?
# 2. ¿Qué tipo devuelve input()?
# 3. ¿Cuánto es 20 // 6?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 16
# 2. str (texto)
# 3. 3
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuánto vale 17 % 5?
# - A) 12
# - B) 3
# - C) 2
# - D) 3.4
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 17 dividido entre 5 da 3 y sobran 2: el resto es 2.
# 
# </details>

# ## PY1.4 · Condicionales: if, elif y else
# 
# ### Explicado fácil
# Un condicional es una bifurcación en el camino: si llueve, llevo paraguas; si no, llevo gorra. La computadora evalúa una pregunta que se responde con verdadero o falso y elige un camino. Python usa la sangría (los espacios al inicio de línea) para saber qué instrucciones pertenecen a cada camino.
# 
# ### Desarrollo
# **Condicionales.** Estructura:
# 
# ```python
# if nota >= 14:
#     print("Aprobado")
# elif nota >= 10:
#     print("Supletorio")
# else:
#     print("Reprobado")
# ```
# 
# Cada bloque va con **4 espacios de sangría**; los dos puntos `:` son obligatorios. Solo se ejecuta el **primer** bloque cuya condición sea verdadera, por lo que el orden importa. Se combinan condiciones con `and`, `or`, `not`.
# 
# **Errores comunes.** Usar `=` (asignar) en vez de `==` (comparar); sangría inconsistente; olvidar casos límite (¿qué pasa con $14$ exacto?).
# 
# ### Sintaxis clave
# 
# ```python
# if cond:
# elif cond:
# else:
# == compara, = asigna
# sangría de 4 espacios
# ```
# 


nota = 15
if nota >= 18:
    print("Excelente")
elif nota >= 14:
    print("Aprobado")
else:
    print("Reprobado")
edad = 20
print("Mayor de edad" if edad >= 18 else "Menor")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Aprobado
# Mayor de edad
# ```
# 
# </details>

# ### Ejercicios
# 1. Escribe un if que imprima "par" si n % 2 == 0.
# 2. ¿Qué imprime el ejemplo si nota = 10?
# 3. ¿Se ejecutan varios elif a la vez?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. if n % 2 == 0:
#     print("par")
# 2. Reprobado
# 3. No, solo el primero verdadero
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador compara si dos valores son iguales?
# - A) =
# - B) !=
# - C) =>
# - D) ==
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. == compara; = asigna un valor.
# 
# </details>

# ## PY1.5 · Bucles: for y while
# 
# ### Explicado fácil
# Un bucle repite una tarea sin que tengas que escribirla muchas veces: es como decir 'da 10 vueltas a la pista'. for se usa cuando sabes cuántas veces repetir; while cuando repites hasta que algo cambie, como 'sigue echando agua hasta que el vaso esté lleno'.
# 
# ### Desarrollo
# **for.** Recorre cada elemento de una secuencia. `range(n)` genera $0,1,\dots,n-1$; `range(a, b, paso)` permite empezar en $a$ y saltar de a `paso`.
# 
# ```python
# for i in range(1, 6):
#     print(i * i)      # 1 4 9 16 25
# ```
# 
# **while.** Repite mientras la condición sea verdadera y **debe cambiar algo** dentro para no ser infinito.
# 
# ```python
# n = 1
# while n < 100:
#     n *= 2
# print(n)   # 128
# ```
# 
# `break` sale del bucle; `continue` salta a la siguiente vuelta. Errores típicos: bucle infinito y error por uno (`range(5)` llega hasta $4$, no hasta $5$).
# 
# #### 💬 Conversación de estudio: «Primeros programas»
# 
# **Instructora Elena:** En Python no hay llaves: la sangría define el bloque.
# 
# **Alumno Jorge:** Para mostrar algo uso print("Hola") y para leer, input().
# 
# **Elena:** ¿Qué tipos hay?
# 
# **Jorge:** int, float, str y bool. Con if, elif y else decido, y con for o while repito.
# 
# **Elena:** Prueba con un programa que pida tu edad y diga si eres mayor de edad.
# 
# **Jorge:** edad = int(input("Edad: ")) y un if edad >= 18.
# 
# ### Sintaxis clave
# 
# ```python
# for i in range(5):
# for x in lista:
# while cond:
# break
# continue
# ```
# 


for i in range(1, 6):
    print(i, end=" ")
print()
total = 0
n = 1
while n <= 5:
    total += n
    n += 1
print("Suma 1..5 =", total)
for fruta in ["pera", "manzana", "uva"]:
    print("Me gusta la", fruta)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 2 3 4 5 
# Suma 1..5 = 15
# Me gusta la pera
# Me gusta la manzana
# Me gusta la uva
# ```
# 
# </details>

# ### Ejercicios
# 1. Imprime los números del 1 al 3 con for.
# 2. ¿Qué pasa con while True: sin break?
# 3. ¿Qué hace continue?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. for i in range(1, 4):
#     print(i)
# 2. Es un bucle infinito
# 3. Salta a la siguiente repetición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué valores genera range(3)?
# - A) 0, 1, 2, 3
# - B) 0, 1, 2
# - C) 3
# - D) 1, 2, 3
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. range(3) empieza en 0 y termina antes de 3.
# 
# </details>

# # Bloque PY2

# ## PY2.1 · Listas
# 
# ### Explicado fácil
# Una lista es como una canasta con fruta ordenada: puedes ver qué hay en cada posición, agregar más fruta o sacar alguna. La primera posición es la 0, no la 1, igual que un edificio donde la planta baja es el piso 0.
# 
# ### Desarrollo
# **Listas.** Guardan varios valores en orden entre corchetes; son **mutables**. Índices desde $0$ (`-1` es el último); rebanadas `lista[a:b]` (incluye $a$, excluye $b$).
# 
# ```python
# notas = [14, 8, 17]
# notas.append(19)         # [14, 8, 17, 19]
# print(notas[0], notas[-1], notas[1:3])   # 14 19 [8, 17]
# notas.sort()             # ordena en el lugar
# print(len(notas), sum(notas)/len(notas))
# ```
# 
# Métodos clave: `append`, `insert`, `remove`, `pop`, `sort`, `reverse`. **Error típico:** `IndexError` al usar un índice fuera de rango.
# 
# ### Sintaxis clave
# 
# ```python
# lista[0] primero
# lista[-1] último
# lista[1:3] rebanada
# append(x)
# remove(x)
# pop()
# sort()
# len(lista)
# ```
# 


frutas = ["pera", "manzana", "uva"]
frutas.append("mango")
print(frutas)
print(frutas[0], frutas[-1], len(frutas))
print(frutas[1:3])
frutas.remove("uva")
frutas.sort()
print(frutas)
numeros = [4, 1, 7]
print(sum(numeros), max(numeros), min(numeros))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['pera', 'manzana', 'uva', 'mango']
# pera mango 4
# ['manzana', 'uva']
# ['mango', 'manzana', 'pera']
# 12 7 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo agregas "kiwi" al final de una lista?
# 2. ¿Cuál es el índice del primer elemento?
# 3. ¿Qué devuelve len([5, 6, 7])?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. lista.append("kiwi")
# 2. 0
# 3. 3
# 
# </details>
# 
# ### Pregunta de práctica
# Si nums = [10, 20, 30], ¿cuánto vale nums[-1]?
# - A) 10
# - B) 20
# - C) Error
# - D) 30
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El índice -1 es el último elemento.
# 
# </details>

# ## PY2.2 · Tuplas y conjuntos
# 
# ### Explicado fácil
# Una tupla es una lista que se cierra con candado: una vez creada no se cambia, como las coordenadas de tu casa. Un conjunto es como un saco de bolas distintas: no importa el orden y si metes la misma bola dos veces solo queda una.
# 
# ### Desarrollo
# **Tuplas.** Se escriben con paréntesis y son **inmutables**; sirven para datos fijos como `(latitud, longitud)`.
# 
# **Conjuntos.** Se escriben con llaves; no guardan duplicados ni orden y permiten operaciones de conjuntos: unión `|`, intersección `&`, diferencia `-`. `set(lista)` elimina repetidos rápidamente.
# 
# ```python
# a, b = {1, 2, 3}, {3, 4}
# print(a | b, a & b, a - b)         # {1,2,3,4} {3} {1,2}
# print(set([1, 1, 2, 2, 3]))        # {1, 2, 3}
# punto = (-0.18, -78.47)            # tupla: no se modifica
# ```
# 
# Buscar en un conjunto es mucho más rápido que en una lista grande.
# 
# ### Sintaxis clave
# 
# ```python
# tupla = (1, 2)
# conjunto = {1, 2, 3}
# a | b unión
# a & b intersección
# a - b diferencia
# set(lista)
# ```
# 


punto = (2, 5)
x, y = punto
print(x, y)
numeros = [1, 2, 2, 3, 3, 3]
unicos = set(numeros)
print(unicos)
a = {1, 2, 3}
b = {2, 3, 4}
print(a | b, a & b, a - b)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 2 5
# {1, 2, 3}
# {1, 2, 3, 4} {2, 3} {1}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Se puede modificar una tupla?
# 2. ¿Qué es {1,2} & {2,3}?
# 3. Quita los repetidos de [1,1,2].
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No, es inmutable
# 2. {2}
# 3. set([1,1,2]) → {1, 2}
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué estructura elimina automáticamente los duplicados?
# - A) set (conjunto)
# - B) tupla
# - C) lista
# - D) str
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Un set solo guarda valores únicos.
# 
# </details>

# ## PY2.3 · Diccionarios
# 
# ### Explicado fácil
# Un diccionario es como una agenda: buscas por el nombre (la clave) y obtienes el teléfono (el valor). No buscas por el número de página, sino por la etiqueta, y es muy rápido.
# 
# ### Desarrollo
# **Diccionarios.** Guardan pares **clave: valor**. Las claves son únicas e inmutables (texto o números). Son la base de los datos tipo JSON.
# 
# ```python
# alumno = {"nombre": "Ana", "edad": 20}
# alumno["nota"] = 17                  # agrega o cambia
# print(alumno.get("telefono", "n/d")) # n/d: no falla si no existe
# for k, v in alumno.items():
#     print(k, v)
# print("edad" in alumno)               # True
# ```
# 
# Acceso con `d[clave]` (lanza `KeyError` si no existe) o `d.get(clave, por_defecto)`. Métodos: `keys()`, `values()`, `items()`. Patrón muy útil: contar con un diccionario (`conteo[x] = conteo.get(x, 0) + 1`).
# 
# ### Sintaxis clave
# 
# ```python
# d = {"clave": valor}
# d[clave]
# d.get(clave, 0)
# d.items()
# d[clave] = nuevo
# clave in d
# ```
# 


persona = {"nombre": "Ana", "edad": 28, "ciudad": "Quito"}
print(persona["nombre"])
persona["edad"] = 29
persona["pais"] = "Ecuador"
print(persona)
print(persona.get("telefono", "sin dato"))
for clave, valor in persona.items():
    print(clave, "->", valor)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana
# {'nombre': 'Ana', 'edad': 29, 'ciudad': 'Quito', 'pais': 'Ecuador'}
# sin dato
# nombre -> Ana
# edad -> 29
# ciudad -> Quito
# pais -> Ecuador
# ```
# 
# </details>

# ### Ejercicios
# 1. Crea un diccionario con tu nombre y edad.
# 2. ¿Cómo sabes si "edad" está en el diccionario d?
# 3. ¿Qué recorre items()?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. {"nombre": "Ana", "edad": 28}
# 2. "edad" in d
# 3. Pares clave y valor
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué devuelve d.get("x", 0) si la clave x no existe?
# - A) None
# - B) 0
# - C) "x"
# - D) Error
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. get devuelve el valor por defecto que le indiques.
# 
# </details>

# ## PY2.4 · Funciones
# 
# ### Explicado fácil
# Una función es una receta con nombre: la escribes una vez y la usas cuando quieras. Le das ingredientes (parámetros) y te devuelve el plato (resultado). Así no repites los mismos pasos cien veces.
# 
# ### Desarrollo
# **Funciones.** Se definen con `def nombre(parámetros):` y devuelven un valor con `return`. Pueden tener valores por defecto y llamarse con argumentos con nombre. Las variables creadas dentro son **locales**.
# 
# ```python
# def area(base, altura=1):
#     """Calcula el área de un rectángulo."""
#     return base * altura
# 
# print(area(3, 4), area(base=5))   # 12 5
# ```
# 
# **Buenas prácticas.** Una función hace **una sola cosa** y tiene un nombre claro; se documenta con una cadena triple (*docstring*). **Error típico:** olvidar `return` (la función devuelve `None`).
# 
# ### Sintaxis clave
# 
# ```python
# def f(a, b=0):
# return valor
# f(3, 4)
# argumentos con nombre f(a=3, b=4)
# ```
# 


def area_rectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    return base * altura

def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

print(area_rectangulo(4, 5))
print(saludar("Ana"))
print(saludar("Luis", saludo="Buenos días"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 20
# Hola, Ana
# Buenos días, Luis
# ```
# 
# </details>

# ### Ejercicios
# 1. Escribe una función que devuelva el doble de un número.
# 2. ¿Qué es un parámetro por defecto?
# 3. ¿Una variable local se ve fuera de la función?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. def doble(n):
#     return n * 2
# 2. Un valor que se usa si no se envía argumento
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra devuelve un resultado desde una función?
# - A) def
# - B) return
# - C) give
# - D) print
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. return entrega el valor a quien llamó la función.
# 
# </details>

# ## PY2.5 · Comprensiones de lista y lambda
# 
# ### Explicado fácil
# Una comprensión es una forma corta de armar una lista nueva a partir de otra, como pasar toda la fruta por una licuadora en una sola línea. Una lambda es una mini función sin nombre para usar una sola vez.
# 
# ### Desarrollo
# **Comprensiones.** `[expresión for x in secuencia if condición]` crea una lista en una línea. Hay comprensiones de diccionario y de conjunto.
# 
# ```python
# cuadrados = [x**2 for x in range(1, 6)]            # [1, 4, 9, 16, 25]
# pares = [x for x in range(10) if x % 2 == 0]       # [0, 2, 4, 6, 8]
# ```
# 
# **lambda.** Función anónima de una línea; útil con `sorted(key=...)`, `map` y `filter`.
# 
# ```python
# alumnos = [("Ana", 17), ("Luis", 12)]
# print(sorted(alumnos, key=lambda a: a[1]))   # por nota
# ```
# 
# Prioriza la claridad: si la comprensión es difícil de leer, usa un `for` normal.
# 
# ### Sintaxis clave
# 
# ```python
# [x*2 for x in lista]
# [x for x in lista if x > 0]
# lambda x: x + 1
# sorted(lista, key=...)
# ```
# 


nums = [1, 2, 3, 4, 5, 6]
cuadrados = [n ** 2 for n in nums]
pares = [n for n in nums if n % 2 == 0]
print(cuadrados)
print(pares)
palabras = ["pera", "uva", "manzana"]
print(sorted(palabras, key=lambda p: len(p)))
print({p: len(p) for p in palabras})


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1, 4, 9, 16, 25, 36]
# [2, 4, 6]
# ['uva', 'pera', 'manzana']
# {'pera': 4, 'uva': 3, 'manzana': 7}
# ```
# 
# </details>

# ### Ejercicios
# 1. Lista con los cubos de 1 a 4.
# 2. ¿Qué es lambda?
# 3. ¿Qué devuelve [x for x in range(6) if x % 2]?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. [n ** 3 for n in range(1, 5)] → [1, 8, 27, 64]
# 2. Una función anónima de una línea
# 3. [1, 3, 5]
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué genera [x*2 for x in [1,2,3]]?
# - A) [1, 4, 9]
# - B) [2, 4, 6]
# - C) [3, 6, 9]
# - D) [1, 2, 3]
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cada elemento se multiplica por 2.
# 
# </details>

# ## PY2.6 · Archivos y manejo de errores
# 
# ### Explicado fácil
# Los archivos son como cuadernos: puedes abrirlos para leer o escribir, y debes cerrarlos al terminar. Los errores pueden pasar, como que el cuaderno no exista, y try/except es el plan B: si algo sale mal, tu programa no se rompe sino que responde con calma.
# 
# ### Desarrollo
# **Archivos.** `with open(ruta, modo) as f:` abre el archivo y lo **cierra solo** al salir. Modos: `r` (leer), `w` (escribir; borra lo anterior), `a` (agregar).
# 
# ```python
# with open("notas.txt", "w", encoding="utf-8") as f:
#     f.write("Ana,17\n")
# with open("notas.txt", encoding="utf-8") as f:
#     print(f.read())
# ```
# 
# **Errores.** `try … except Tipo: … finally: …` captura excepciones como `FileNotFoundError`, `ValueError` o `ZeroDivisionError`; `finally` se ejecuta siempre; `raise` lanza una. Captura **solo** los errores que esperas, no un `except:` vacío.
# 
# #### 💬 Conversación de estudio: «Estructuras de datos»
# 
# **Mentor Raúl:** ¿Qué diferencia hay entre lista y tupla?
# 
# **Alumna Paula:** La lista se puede modificar; la tupla no. Un conjunto no repite elementos y un diccionario guarda pares clave–valor.
# 
# **Raúl:** ¿Y las funciones?
# 
# **Paula:** Con def, parámetros y return. Las comprensiones de lista simplifican bucles. Y los errores con try/except, y los archivos con with open(...).
# 
# ### Sintaxis clave
# 
# ```python
# with open("a.txt", "w") as f:
# f.write(texto)
# f.read()
# try/except/finally
# raise Error
# ```
# 


with open("notas.txt", "w") as f:
    f.write("pera\nmanzana\n")
with open("notas.txt") as f:
    for linea in f:
        print(linea.strip())
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("No se puede dividir entre cero")
finally:
    print("Fin")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# pera
# manzana
# No se puede dividir entre cero
# Fin
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué modo agrega al final de un archivo?
# 2. ¿Qué ventaja da with open?
# 3. ¿Qué error da int("hola")?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. "a"
# 2. Cierra el archivo automáticamente
# 3. ValueError
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve try/except?
# - A) Para importar módulos
# - B) Para repetir código
# - C) Para manejar errores sin que el programa se detenga
# - D) Para definir funciones
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. except captura el error y permite continuar.
# 
# </details>

# # Bloque PY3

# ## PY3.1 · Módulos y librerías
# 
# ### Explicado fácil
# Una librería es una caja de herramientas que alguien más ya armó. En lugar de fabricar un martillo, lo importas. Python trae miles listos y puedes instalar más con pip.
# 
# ### Desarrollo
# **Módulos.** Un módulo es un archivo `.py` con código reutilizable. Se importa con `import modulo`, `from modulo import nombre` o `import modulo as alias`. La biblioteca estándar trae `math`, `random`, `datetime`, `json`, `collections`, `csv`. Las externas se instalan con `pip install paquete`.
# 
# ```python
# import math
# from random import randint
# print(math.sqrt(16), math.pi, randint(1, 6))
# ```
# 
# **Entornos virtuales.** `python -m venv .venv` crea un entorno aislado para que las librerías de un proyecto no choquen con las de otro; se activa antes de instalar paquetes.
# 
# ### Sintaxis clave
# 
# ```python
# import math
# from math import sqrt
# import pandas as pd
# pip install paquete
# python -m venv .venv
# ```
# 


import math
from datetime import date
import json
print(math.sqrt(49), math.pi)
print(date(2026, 10, 19).strftime("%d/%m/%Y"))
datos = {"a": 1, "b": [2, 3]}
texto = json.dumps(datos)
print(texto)
print(json.loads(texto)["b"])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 7.0 3.141592653589793
# 19/10/2026
# {"a": 1, "b": [2, 3]}
# [2, 3]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo importas pandas con alias pd?
# 2. ¿Para qué sirve venv?
# 3. ¿Qué módulo sirve para números aleatorios?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. import pandas as pd
# 2. Para aislar las librerías de cada proyecto
# 3. random
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando instala una librería externa?
# - A) python get
# - B) pip install
# - C) load
# - D) import
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. pip es el instalador de paquetes de Python.
# 
# </details>

# ## PY3.2 · Clases y objetos
# 
# ### Explicado fácil
# Una clase es el molde de las galletas y cada objeto es una galleta hecha con ese molde. El molde define qué forma tienen (atributos) y qué pueden hacer (métodos); cada galleta tiene sus propios adornos.
# 
# ### Desarrollo
# **POO.** Agrupa **datos y comportamiento** en clases. `__init__` inicializa el objeto y `self` es la referencia a sí mismo. Los **atributos** guardan datos; los **métodos** son funciones de la clase. Se crea un objeto llamando a la clase.
# 
# ```python
# class Cuenta:
#     def __init__(self, titular, saldo=0):
#         self.titular = titular
#         self.saldo = saldo
#     def depositar(self, monto):
#         self.saldo += monto
# 
# c = Cuenta("Ana")
# c.depositar(100)
# print(c.saldo)    # 100
# ```
# 
# **Error típico:** olvidar `self` como primer parámetro de un método.
# 
# ### Sintaxis clave
# 
# ```python
# class Nombre:
# def __init__(self, ...):
# self.atributo
# objeto = Nombre(...)
# objeto.metodo()
# ```
# 


class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
    def depositar(self, monto):
        self.saldo += monto
    def __str__(self):
        return f"{self.titular}: ${self.saldo}"

c = Cuenta("Ana", 100)
c.depositar(50)
print(c)
print(c.saldo)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana: $150
# 150
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué método inicializa un objeto?
# 2. ¿Cómo se crea un objeto de la clase Perro?
# 3. ¿Qué diferencia hay entre clase y objeto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. __init__
# 2. p = Perro()
# 3. La clase es el molde; el objeto es una instancia
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué representa self dentro de un método?
# - A) La clase
# - B) El módulo
# - C) Un parámetro opcional
# - D) El propio objeto
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. self es la referencia al objeto sobre el que se llama el método.
# 
# </details>

# ## PY3.3 · Herencia y polimorfismo
# 
# ### Explicado fácil
# La herencia funciona como en las familias: un hijo hereda rasgos de sus padres y puede añadir o cambiar los suyos. Un 'Perro' es un 'Animal': ya sabe comer y dormir, y solo se agrega ladrar.
# 
# ### Desarrollo
# **Herencia.** `class Hija(Padre):` hereda atributos y métodos y puede **sobrescribirlos**; `super()` llama al método del padre. **Polimorfismo:** objetos distintos responden de forma diferente al mismo método.
# 
# ```python
# class Animal:
#     def hablar(self): return "..."
# class Perro(Animal):
#     def hablar(self): return "Guau"
# class Gato(Animal):
#     def hablar(self): return "Miau"
# print([a.hablar() for a in (Perro(), Gato())])   # ['Guau', 'Miau']
# ```
# 
# Reduce código repetido. Regla útil: prefiere **composición sobre herencia** cuando la relación no sea realmente «es un». `isinstance(obj, Clase)` verifica el tipo.
# 
# ### Sintaxis clave
# 
# ```python
# class Hija(Padre):
# super().__init__(...)
# sobrescribir método
# isinstance(obj, Clase)
# ```
# 


class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    def hablar(self):
        return "..."

class Perro(Animal):
    def hablar(self):
        return "Guau"

class Gato(Animal):
    def hablar(self):
        return "Miau"

for a in [Perro("Rex"), Gato("Misu")]:
    print(a.nombre, a.hablar())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Rex Guau
# Misu Miau
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo declaras que Gato hereda de Animal?
# 2. ¿Qué es el polimorfismo?
# 3. ¿Una hija puede sobrescribir un método?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. class Gato(Animal):
# 2. Que objetos distintos respondan de forma distinta al mismo método
# 3. Sí
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función llama al método de la clase padre?
# - A) super()
# - B) parent()
# - C) base()
# - D) self()
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. super() da acceso a la clase padre.
# 
# </details>

# ## PY3.4 · Generadores y decoradores
# 
# ### Explicado fácil
# Un generador es como una máquina expendedora: no saca todos los productos juntos sino uno cada vez que lo pides, y ahorra espacio. Un decorador es como envolver un regalo: no cambias el regalo, solo le agregas una capa extra.
# 
# ### Desarrollo
# **Generadores.** Con `yield` una función produce valores **uno a uno** y recuerda dónde se quedó; no carga todo en memoria, ideal para grandes volúmenes.
# 
# ```python
# def cuenta(n):
#     i = 0
#     while i < n:
#         yield i
#         i += 1
# print(list(cuenta(3)))   # [0, 1, 2]
# ```
# 
# **Decoradores.** Una función que recibe otra y devuelve una versión ampliada; se aplica con `@nombre`. Sirven para medir tiempos, registrar eventos o validar permisos.
# 
# ```python
# import time, functools
# def medir(f):
#     @functools.wraps(f)
#     def interior(*a, **k):
#         t = time.perf_counter(); r = f(*a, **k)
#         print(f"{f.__name__}: {time.perf_counter()-t:.4f} s"); return r
#     return interior
# ```
# 
# ### Sintaxis clave
# 
# ```python
# def gen(): yield valor
# next(gen)
# @decorador
# functools.wraps
# ```
# 


def contar(n):
    for i in range(1, n + 1):
        yield i

print(list(contar(4)))

def anunciar(funcion):
    def envoltura(*args):
        print("Llamando a", funcion.__name__)
        return funcion(*args)
    return envoltura

@anunciar
def sumar(a, b):
    return a + b

print(sumar(2, 3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1, 2, 3, 4]
# Llamando a sumar
# 5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ventaja tienen los generadores?
# 2. ¿Cómo se aplica un decorador?
# 3. ¿Qué devuelve list(contar(2))?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No cargan todo en memoria
# 2. Con @nombre encima de la función
# 3. [1, 2]
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra convierte una función en generador?
# - A) yield
# - B) return
# - C) gen
# - D) lazy
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. yield entrega un valor y pausa la función.
# 
# </details>

# ## PY3.5 · NumPy: cálculo con arreglos
# 
# ### Explicado fácil
# NumPy es como una hoja de cálculo ultrarrápida: en lugar de operar número por número, aplicas una operación a toda la columna de una vez. Es la base del análisis de datos y la inteligencia artificial.
# 
# ### Desarrollo
# **NumPy.** Ofrece el arreglo `ndarray`, homogéneo y muy eficiente. Las operaciones se aplican a **todos los elementos a la vez** (*vectorización*), sin bucles.
# 
# ```python
# import numpy as np
# a = np.array([1, 2, 3, 4, 5, 6])
# print(a * 2, a.mean(), a.std())
# print(a[a > 3])                     # [4 5 6] (filtro booleano)
# m = a.reshape(2, 3)                 # matriz 2x3
# print(m.sum(axis=0))                # suma por columnas: [5 7 9]
# ```
# 
# Funciones clave: `array`, `arange`, `linspace`, `zeros`, `ones`, `reshape`, `sum`, `mean`, `std`, `max`. Los arreglos 2D representan matrices y tablas.
# 
# ### Sintaxis clave
# 
# ```python
# import numpy as np
# np.array([...])
# a.mean()
# a.reshape(2,3)
# a[a > 3]
# np.arange(0, 10, 2)
# ```
# 


import numpy as np
a = np.array([2, 4, 6, 8, 10])
print(a * 2)
print(a.mean(), a.sum(), a.max())
print(a[a > 5])
m = np.arange(1, 7).reshape(2, 3)
print(m)
print(m.sum(axis=0))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [ 4  8 12 16 20]
# 6.0 30 10
# [ 6  8 10]
# [[1 2 3]
#  [4 5 6]]
# [5 7 9]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo calculas el promedio de a?
# 2. ¿Qué hace a[a > 5]?
# 3. ¿Qué forma tiene np.arange(6).reshape(2,3)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. a.mean()
# 2. Filtra los elementos mayores a 5
# 3. 2 filas y 3 columnas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace a * 2 si a es un arreglo NumPy?
# - A) Repite el arreglo
# - B) Da error
# - C) Suma 2 al total
# - D) Multiplica cada elemento por 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. NumPy vectoriza: opera elemento a elemento.
# 
# </details>

# ## PY3.6 · pandas: tablas de datos
# 
# ### Explicado fácil
# pandas es Excel con superpoderes dentro de Python: manejas tablas de miles o millones de filas con unas pocas líneas. Una Serie es una columna y un DataFrame es la tabla completa.
# 
# ### Desarrollo
# **pandas.** Un **DataFrame** es una tabla con filas y columnas con nombre. Se crea desde diccionarios o con `pd.read_csv`.
# 
# ```python
# import pandas as pd
# df = pd.DataFrame({"prod": ["A", "B", "A"], "ventas": [10, 20, 30]})
# print(df.describe())
# print(df[df["ventas"] > 15])
# print(df.groupby("prod")["ventas"].sum())   # A 40, B 20
# ```
# 
# Operaciones clave: `head`, `describe`, seleccionar `df["col"]`, filtrar, `sort_values`, `groupby`, agregar con `sum`/`mean`. Datos faltantes: `isna()`, `fillna()`, `dropna()`.
# 
# ### Sintaxis clave
# 
# ```python
# import pandas as pd
# pd.read_csv("a.csv")
# df.head()
# df["col"]
# df[df.col > 3]
# df.groupby("col")["x"].sum()
# ```
# 


import pandas as pd
df = pd.DataFrame({
    "producto": ["Laptop", "Mouse", "Laptop", "Silla"],
    "ciudad": ["Quito", "Quito", "Guayaquil", "Cuenca"],
    "ventas": [800, 15, 800, 60],
})
print(df)
print(df[df["ventas"] > 50])
print(df.groupby("producto")["ventas"].sum())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   producto     ciudad  ventas
# 0   Laptop      Quito     800
# 1    Mouse      Quito      15
# 2   Laptop  Guayaquil     800
# 3    Silla     Cuenca      60
#   producto     ciudad  ventas
# 0   Laptop      Quito     800
# 2   Laptop  Guayaquil     800
# 3    Silla     Cuenca      60
# producto
# Laptop    1600
# Mouse       15
# Silla       60
# Name: ventas, dtype: int64
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo lees un archivo CSV?
# 2. ¿Qué muestra df.head()?
# 3. ¿Cómo filtras ventas mayores a 100?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. pd.read_csv("archivo.csv")
# 2. Las primeras 5 filas
# 3. df[df["ventas"] > 100]
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método agrupa filas para resumirlas?
# - A) head
# - B) groupby
# - C) fillna
# - D) sort_values
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. groupby agrupa por una columna y permite sumar o promediar.
# 
# </details>

# ## PY3.7 · Pruebas y buenas prácticas
# 
# ### Explicado fácil
# Probar el código es como probar el freno de un auto antes de salir a la carretera. Una prueba automática te avisa de inmediato si algo que antes funcionaba se rompió al modificar otra parte.
# 
# ### Desarrollo
# **Pruebas.** Una prueba automática verifica que una función devuelva lo esperado; con `assert` se afirma que algo es verdadero. Se ejecutan con **pytest**.
# 
# ```python
# def suma(a, b): return a + b
# def test_suma():
#     assert suma(2, 3) == 5
#     assert suma(-1, 1) == 0
# ```
# 
# **Buenas prácticas.** Nombres claros; funciones cortas; comentarios solo donde aportan; guía de estilo **PEP 8**; control de versiones (Git); pruebas para casos normales y extremos.
# 
# ### Sintaxis clave
# 
# ```python
# assert condición
# def test_nombre():
# pytest
# PEP 8
# funciones cortas
# ```
# 


def es_par(n):
    return n % 2 == 0

def test_es_par():
    assert es_par(4) is True
    assert es_par(7) is False
    assert es_par(0) is True

test_es_par()
print("Todas las pruebas pasaron")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Todas las pruebas pasaron
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es PEP 8?
# 2. Escribe un assert que compruebe que 2 + 2 == 4.
# 3. ¿Por qué probar casos extremos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La guía de estilo de Python
# 2. assert 2 + 2 == 4
# 3. Porque ahí aparecen los errores ocultos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué instrucción verifica que algo sea verdadero en una prueba?
# - A) assert
# - B) check
# - C) verify
# - D) try
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. assert lanza un error si la condición es falsa.
# 
# </details>

# ## PY3.8 · Mini proyecto: analizar ventas
# 
# ### Explicado fácil
# Ahora juntas todo: cargas datos, los limpias, haces cuentas y cuentas la historia. Es como hacer un pastel completo después de aprender a batir, hornear y decorar por separado.
# 
# ### Desarrollo
# **Flujo de un análisis.** (1) Cargar los datos; (2) revisar y limpiar; (3) transformar; (4) calcular métricas; (5) comunicar con tablas o gráficos.
# 
# ```python
# import pandas as pd
# df = pd.read_csv("ventas.csv")
# df["total"] = df["cantidad"] * df["precio"]
# print(df.groupby("producto")["total"].sum().sort_values(ascending=False))
# ```
# 
# Un buen proyecto vive en un repositorio con `README` y lista de requisitos, para que otra persona lo reproduzca.
# 
# #### 💬 Conversación de estudio: «Datos con Python»
# 
# **Analista Sofía:** NumPy calcula con arreglos de forma vectorizada; pandas trabaja con tablas: df.groupby("mes")["ventas"].sum().
# 
# **Mentor Camilo:** ¿Y cuando el código crece?
# 
# **Sofía:** Lo organizo en módulos y clases, uso herencia solo cuando tiene sentido y lo protejo con pruebas de pytest.
# 
# **Camilo:** Para el mini proyecto de ventas: cargas, limpias, agrupas y graficas.
# 
# ### Sintaxis clave
# 
# ```python
# read_csv → limpiar → columna nueva → groupby → resumen → gráfico
# ```
# 


import pandas as pd
ventas = pd.DataFrame({
    "mes": ["Ene", "Ene", "Feb", "Feb", "Mar"],
    "producto": ["A", "B", "A", "B", "A"],
    "unidades": [10, 5, 12, None, 20],
    "precio": [3.0, 8.0, 3.0, 8.0, 3.0],
})
ventas["unidades"] = ventas["unidades"].fillna(0)
ventas["total"] = ventas["unidades"] * ventas["precio"]
resumen = ventas.groupby("mes")["total"].sum()
print(resumen)
print("Total general:", ventas["total"].sum())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# mes
# Ene    70.0
# Feb    36.0
# Mar    60.0
# Name: total, dtype: float64
# Total general: 166.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuál es el primer paso de un análisis?
# 2. ¿Cómo creas una columna total = unidades * precio?
# 3. ¿Para qué sirve un README?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cargar los datos
# 2. df["total"] = df["unidades"] * df["precio"]
# 3. Para explicar qué hace el proyecto y cómo usarlo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace fillna(0) en una columna?
# - A) Borra las filas
# - B) Ordena los valores
# - C) Suma la columna
# - D) Reemplaza los valores faltantes por 0
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. fillna rellena los datos que faltan con el valor indicado.
# 
# </details>

# # Bloque PY4

# ## PY4.1 · Type hints y dataclasses
# 
# ### Explicado fácil
# Los type hints son etiquetas que dicen qué tipo de dato espera cada función, como las etiquetas de los frascos de una cocina profesional: no cambian el contenido, pero evitan confusiones a todo el equipo. Una dataclass es una ficha de datos que Python rellena casi sola.
# 
# ### Desarrollo
# **Type hints.** Indican los tipos esperados: `def f(x: int) -> str`. Python no los impone al ejecutar, pero **mypy** y los editores los usan para detectar errores antes de correr. Tipos útiles: `list[int]`, `dict[str, float]`, `Optional[T]` (`T | None`), `Union`, `Callable`, `Any`.
# 
# **dataclasses.** `@dataclass` genera `__init__`, `__repr__` y `__eq__`; `frozen=True` la hace inmutable y `field(default_factory=list)` crea valores por defecto mutables de forma segura.
# 
# ```python
# from dataclasses import dataclass, field
# @dataclass
# class Pedido:
#     id: int
#     items: list[str] = field(default_factory=list)
# ```
# 
# ### Sintaxis clave
# 
# ```python
# def f(x: int) -> str
# list[int]
# dict[str, float]
# X | None
# @dataclass
# field(default_factory=list)
# mypy
# ```
# 


from dataclasses import dataclass, field

@dataclass
class Producto:
    nombre: str
    precio: float
    etiquetas: list[str] = field(default_factory=list)

    def con_iva(self, tasa: float = 0.15) -> float:
        return round(self.precio * (1 + tasa), 2)

p = Producto("Laptop", 800, ["tech"])
print(p)
print(p.con_iva())
print(p == Producto("Laptop", 800, ["tech"]))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Producto(nombre='Laptop', precio=800, etiquetas=['tech'])
# 920.0
# True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Ejecuta Python los type hints para validar tipos?
# 2. ¿Qué significa Optional[int]?
# 3. ¿Por qué field(default_factory=list)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No, los usan herramientas como mypy
# 2. Un int o None
# 3. Para no compartir la misma lista entre objetos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué genera automáticamente @dataclass?
# - A) Pruebas unitarias
# - B) Una base de datos
# - C) __init__, __repr__ y __eq__
# - D) Un servidor web
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ahorra el código repetitivo de las clases de datos.
# 
# </details>

# ## PY4.2 · Iteradores y gestores de contexto
# 
# ### Explicado fácil
# Un iterador es una cinta que entrega un elemento a la vez cuando se lo pides. Un gestor de contexto es un portero que abre la puerta al entrar y la cierra al salir, pase lo que pase en medio.
# 
# ### Desarrollo
# **Iteradores.** Un objeto es *iterable* si implementa `__iter__`; el *iterador* implementa `__next__`, que lanza `StopIteration` al terminar. `itertools` ofrece `chain`, `islice`, `groupby`, `product`, `combinations`.
# 
# **Gestores de contexto.** Implementan `__enter__` y `__exit__` y se usan con `with`; garantizan liberar recursos (archivos, conexiones, bloqueos) aunque haya errores.
# 
# ```python
# from contextlib import contextmanager
# @contextmanager
# def abrir(ruta):
#     f = open(ruta); 
#     try: yield f
#     finally: f.close()
# ```
# 
# ### Sintaxis clave
# 
# ```python
# __iter__ / __next__
# itertools.islice
# with … as …
# __enter__ / __exit__
# @contextmanager
# ```
# 


from contextlib import contextmanager
from itertools import islice, count

@contextmanager
def medir(nombre):
    print("inicio", nombre)
    try:
        yield
    finally:
        print("fin", nombre)

with medir("tarea"):
    print("trabajando")

pares = (n for n in count() if n % 2 == 0)
print(list(islice(pares, 5)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# inicio tarea
# trabajando
# fin tarea
# [0, 2, 4, 6, 8]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué métodos define un gestor de contexto?
# 2. ¿Qué hace itertools.islice?
# 3. ¿Qué excepción marca el final de un iterador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. __enter__ y __exit__
# 2. Toma un trozo de un iterador sin cargarlo todo
# 3. StopIteration
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué garantiza un gestor de contexto (with)?
# - A) Velocidad
# - B) Paralelismo
# - C) Tipado
# - D) Liberar recursos al salir
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El __exit__ se ejecuta siempre al salir del bloque.
# 
# </details>

# ## PY4.3 · Concurrencia: hilos, procesos y asyncio
# 
# ### Explicado fácil
# Hacer varias cosas a la vez puede ser de tres formas: varios cocineros en la misma cocina (hilos), varias cocinas (procesos) o un solo cocinero muy organizado que mientras espera que hierva el agua pica verduras (asyncio).
# 
# ### Desarrollo
# **Tres modelos de concurrencia.**
# 
# | Modelo | Cuándo | Idea |
# |---|---|---|
# | Hilos (`threading`) | tareas que esperan (red, disco) | comparten memoria; el **GIL** impide ejecutar dos hilos de Python puro a la vez |
# | Procesos (`multiprocessing`) | cálculo pesado | usan varios núcleos |
# | `asyncio` | miles de conexiones | concurrencia cooperativa con `async`/`await` |
# 
# `concurrent.futures` simplifica hilos y procesos con `ThreadPoolExecutor` y `ProcessPoolExecutor`. **Regla:** E/S $\to$ hilos o asyncio; CPU $\to$ procesos.
# 
# ```python
# import asyncio
# async def tarea(n): await asyncio.sleep(1); return n
# print(asyncio.run(asyncio.gather(*(tarea(i) for i in range(3)))))  # ~1 s en total
# ```
# 
# ### Sintaxis clave
# 
# ```python
# ThreadPoolExecutor
# ProcessPoolExecutor
# async def / await
# asyncio.gather
# GIL
# ```
# 


import asyncio
from concurrent.futures import ThreadPoolExecutor

async def pedir(n):
    await asyncio.sleep(0.01 * n)
    return n * n

async def main():
    return await asyncio.gather(*(pedir(i) for i in range(1, 5)))

print(asyncio.run(main()))

def cuadrado(x):
    return x * x

with ThreadPoolExecutor(max_workers=3) as ex:
    print(list(ex.map(cuadrado, range(5))))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [1, 4, 9, 16]
# [0, 1, 4, 9, 16]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el GIL?
# 2. ¿Cuándo usar asyncio?
# 3. ¿Qué hace asyncio.gather?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un candado que permite ejecutar un solo hilo de código Python a la vez
# 2. Con muchas operaciones de red o I/O
# 3. Ejecuta varias corrutinas concurrentemente y reúne sus resultados
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué conviene usar para tareas intensivas de CPU en Python?
# - A) Procesos
# - B) Hilos
# - C) asyncio
# - D) time.sleep
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Los procesos evitan el límite del GIL.
# 
# </details>

# ## PY4.4 · Expresiones regulares, fechas y texto
# 
# ### Explicado fácil
# Una expresión regular es un molde para buscar patrones de texto: 'tres letras, un guion, cuatro números'. Sirve para validar correos, extraer datos de archivos y limpiar texto.
# 
# ### Desarrollo
# **Expresiones regulares** (`re`): `search`, `match`, `findall`, `sub`, `compile`. Sintaxis: `.` cualquier carácter, `\d` dígito, `\w` letra o número, `+` una o más, `*` cero o más, `?` opcional, `[]` conjunto, `()` grupo, `^` inicio, `$` fin; grupos con nombre `(?P<nombre>…)`.
# 
# ```python
# import re
# print(re.findall(r"\d+", "Pedido 12 y 345"))     # ['12', '345']
# m = re.search(r"(?P<y>\d{4})-(?P<m>\d{2})", "2026-10-22")
# print(m["y"], m["m"])                             # 2026 10
# ```
# 
# **Fechas** (`datetime`): `strptime` convierte texto en fecha, `strftime` da formato, `timedelta` suma o resta; `zoneinfo` maneja zonas horarias.
# 
# ### Sintaxis clave
# 
# ```python
# re.findall(r"\d+", t)
# re.sub(patrón, nuevo, t)
# (?P<nombre>…)
# datetime.strptime
# timedelta
# ```
# 


import re
from datetime import datetime, timedelta

texto = "Pedidos: A-102 (2026-03-01), B-250 (2026-03-15)"
print(re.findall(r"[A-Z]-\d+", texto))
m = re.search(r"(?P<codigo>[A-Z]-\d+) \((?P<fecha>[\d-]+)\)", texto)
print(m.group("codigo"), m.group("fecha"))
f = datetime.strptime("2026-03-01", "%Y-%m-%d")
print((f + timedelta(days=45)).strftime("%d/%m/%Y"))
print(re.sub(r"\s+", " ", "a   b    c"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['A-102', 'B-250']
# A-102 2026-03-01
# 15/04/2026
# a b c
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significa \d en una regex?
# 2. ¿Qué hace strptime?
# 3. ¿Para qué sirve timedelta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un dígito
# 2. Convierte texto en fecha
# 3. Para sumar o restar tiempo a una fecha
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función extrae todas las coincidencias de un patrón?
# - A) re.escape
# - B) re.search
# - C) re.findall
# - D) re.split
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. findall devuelve la lista de coincidencias.
# 
# </details>

# ## PY4.5 · Bases de datos desde Python
# 
# ### Explicado fácil
# Conectar Python a una base de datos es como darle a tu programa una línea telefónica con el archivero: marcas (conectas), pides datos (consulta) y cuelgas. Lo más importante: nunca armes las consultas pegando texto, usa parámetros.
# 
# ### Desarrollo
# **sqlite3.** Base de datos ligera incluida en Python. Flujo: `connect` → `cursor` → `execute` → `fetch` → `commit` → `close` (o `with`). Se usan **parámetros** (`?`) en lugar de formatear texto para evitar la **inyección SQL**.
# 
# ```python
# import sqlite3
# con = sqlite3.connect(":memory:")
# con.execute("CREATE TABLE p (nombre TEXT, precio REAL)")
# con.execute("INSERT INTO p VALUES (?, ?)", ("Laptop", 800.0))
# print(con.execute("SELECT * FROM p WHERE precio > ?", (500,)).fetchall())
# ```
# 
# Otros motores: `psycopg` (PostgreSQL), `pymysql`, `pyodbc`. **SQLAlchemy** es un ORM. pandas lee y escribe con `read_sql` y `to_sql`.
# 
# ### Sintaxis clave
# 
# ```python
# sqlite3.connect("db")
# cur.execute(sql, (param,))
# fetchall()
# con.commit()
# pandas.read_sql
# SQLAlchemy
# ```
# 


import sqlite3
con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("CREATE TABLE ventas (producto TEXT, total REAL)")
cur.executemany("INSERT INTO ventas VALUES (?, ?)", [("Laptop", 800), ("Mouse", 15), ("Laptop", 800)])
con.commit()
cur.execute("SELECT producto, SUM(total) FROM ventas GROUP BY producto ORDER BY 2 DESC")
print(cur.fetchall())
nombre = "Mouse"
cur.execute("SELECT total FROM ventas WHERE producto = ?", (nombre,))
print(cur.fetchone())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [('Laptop', 1600.0), ('Mouse', 15.0)]
# (15.0,)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace con.commit()?
# 2. ¿Qué es un ORM?
# 3. ¿Qué función de pandas lee una consulta SQL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Guarda los cambios de la transacción
# 2. Una capa que traduce objetos a tablas, como SQLAlchemy
# 3. read_sql
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se evita la inyección SQL en Python?
# - A) Con f-strings
# - B) Usando parámetros (?)
# - C) Con eval()
# - D) Concatenando texto
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los parámetros separan el código SQL de los datos.
# 
# </details>

# ## PY4.6 · Pruebas automáticas con unittest y mocks
# 
# ### Explicado fácil
# Probar código es como ensayar una obra antes del estreno. Un mock es un actor suplente: finge ser la base de datos o internet para que puedas ensayar sin depender de ellos.
# 
# ### Desarrollo
# **Patrón Arrange–Act–Assert:** preparar, ejecutar, verificar. `unittest` viene con Python (`assertEqual`, `assertTrue`, `assertRaises`); **pytest** es más cómodo. `unittest.mock.Mock` y `patch` reemplazan dependencias externas (red, base de datos, reloj).
# 
# ```python
# import unittest
# from unittest.mock import patch
# class T(unittest.TestCase):
#     def test_dividir(self):
#         with self.assertRaises(ZeroDivisionError):
#             1 / 0
# ```
# 
# **Cobertura** (`coverage.py`): mide qué porcentaje del código ejecutan las pruebas; $100\%$ no garantiza ausencia de errores. Se prueban casos normales, límites y errores.
# 
# #### 💬 Conversación de estudio: «Python avanzado»
# 
# **Ingeniero Daniel:** Los type hints documentan los tipos y los dataclasses reducen código repetitivo.
# 
# **Becaria Ana:** ¿Cómo hago varias tareas a la vez?
# 
# **Daniel:** Para esperar red o disco, hilos o asyncio; para cálculo pesado, procesos, por el GIL.
# 
# **Ana:** ¿Y las pruebas?
# 
# **Daniel:** Con unittest y mocks para no depender de servicios externos.
# 
# ### Sintaxis clave
# 
# ```python
# unittest.TestCase
# assertEqual
# assertRaises
# mock.patch
# Arrange–Act–Assert
# coverage
# ```
# 


import unittest
from unittest.mock import Mock

def dividir(a, b):
    if b == 0:
        raise ValueError("divisor cero")
    return a / b

def total_con_envio(servicio, valor):
    return valor + servicio.costo_envio()

class Pruebas(unittest.TestCase):
    def test_dividir(self):
        self.assertEqual(dividir(10, 4), 2.5)
    def test_error(self):
        with self.assertRaises(ValueError):
            dividir(1, 0)
    def test_con_mock(self):
        falso = Mock()
        falso.costo_envio.return_value = 5
        self.assertEqual(total_con_envio(falso, 100), 105)

r = unittest.main(argv=["x"], exit=False, verbosity=0).result
print("Pruebas ejecutadas:", r.testsRun, "| fallos:", len(r.failures) + len(r.errors))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Pruebas ejecutadas: 3 | fallos: 0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué patrón siguen las pruebas?
# 2. ¿Qué mide la cobertura?
# 3. ¿Qué método verifica que se lance una excepción?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Arrange, Act, Assert
# 2. El porcentaje de código ejecutado por las pruebas
# 3. assertRaises
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve un mock?
# - A) Para guardar datos
# - B) Para reemplazar una dependencia externa en una prueba
# - C) Para depurar
# - D) Para acelerar el código
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Permite probar sin depender de recursos reales.
# 
# </details>

# # Bloque PY5

# ## PY5.1 · Patrones de diseño en Python
# 
# ### Explicado fácil
# Los patrones son recetas probadas para problemas que se repiten, como los planos tipo de una escalera. Un senior no los usa por moda sino porque reconoce el problema.
# 
# ### Desarrollo
# **Patrones frecuentes.** *Strategy* (intercambiar algoritmos con funciones o clases), *Factory* (centralizar la creación), *Observer* (notificar a suscriptores), *Decorator* (añadir comportamiento), *Singleton* (en Python suele bastar un módulo) y *Adapter*.
# 
# Gracias a las funciones como objetos de primera clase y al *duck typing*, muchos patrones se simplifican. Principios: **SOLID**, composición sobre herencia y KISS (mantenerlo simple).
# 
# ```python
# descuentos = {"normal": lambda p: p, "vip": lambda p: p * 0.9}   # Strategy
# print(descuentos["vip"](100))   # 90.0
# ```
# 
# ### Sintaxis clave
# 
# ```python
# Strategy
# Factory
# Observer
# Decorator
# Adapter
# SOLID
# composición sobre herencia
# duck typing
# ```
# 


from typing import Callable

descuentos: dict[str, Callable[[float], float]] = {
    "ninguno": lambda p: p,
    "estudiante": lambda p: p * 0.9,
    "black_friday": lambda p: p * 0.7,
}

def precio_final(precio: float, estrategia: str) -> float:
    return round(descuentos[estrategia](precio), 2)

class Notificador:
    def __init__(self):
        self._suscriptores = []
    def suscribir(self, fn):
        self._suscriptores.append(fn)
    def emitir(self, evento):
        for fn in self._suscriptores:
            fn(evento)

n = Notificador()
n.suscribir(lambda e: print("Correo:", e))
n.suscribir(lambda e: print("Registro:", e))
n.emitir("pedido creado")
print(precio_final(100, "estudiante"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Correo: pedido creado
# Registro: pedido creado
# 90.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace el patrón Observer?
# 2. ¿Qué significa composición sobre herencia?
# 3. ¿Qué es duck typing?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Notifica a varios suscriptores cuando ocurre un evento
# 2. Armar comportamiento combinando objetos en vez de heredar
# 3. Importa qué métodos tiene el objeto, no su clase
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué patrón permite intercambiar algoritmos en tiempo de ejecución?
# - A) Strategy
# - B) Singleton
# - C) Adapter
# - D) Facade
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Strategy encapsula algoritmos intercambiables.
# 
# </details>

# ## PY5.2 · Rendimiento: medir antes de optimizar
# 
# ### Explicado fácil
# Optimizar sin medir es adivinar. Primero se mide dónde se pierde tiempo, como un médico que pide análisis antes de recetar. Casi siempre el problema es un algoritmo o una estructura de datos equivocada.
# 
# ### Desarrollo
# **Reglas de oro.** (1) Escribe primero código correcto y claro; (2) **mide** con `timeit` o `cProfile`; (3) optimiza solo el cuello de botella.
# 
# La complejidad pesa más que los microajustes: buscar en una lista es $O(n)$; en un `set` o `dict`, $O(1)$.
# 
# ```python
# import timeit
# print(timeit.timeit("9999 in l", "l=list(range(10000))", number=1000))
# print(timeit.timeit("9999 in s", "s=set(range(10000))", number=1000))
# ```
# 
# Técnicas: estructuras adecuadas, `functools.lru_cache`, generadores, vectorizar con NumPy; paralelizar o reescribir (Cython, Rust) solo si hace falta. Perfiladores: `cProfile`, `line_profiler`, `memory_profiler`, `py-spy`.
# 
# ### Sintaxis clave
# 
# ```python
# timeit
# cProfile
# Big-O
# lru_cache
# generadores
# NumPy
# medir antes de optimizar
# ```
# 


import timeit
from functools import lru_cache

datos_lista = list(range(100000))
datos_set = set(datos_lista)
t_lista = timeit.timeit(lambda: 99999 in datos_lista, number=200)
t_set = timeit.timeit(lambda: 99999 in datos_set, number=200)
print("set más rápido que lista:", t_set < t_lista)

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info().hits > 0)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# set más rápido que lista: True
# 23416728348467685
# True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué complejidad tiene buscar en un set?
# 2. ¿Para qué sirve lru_cache?
# 3. ¿Qué herramienta mide tiempos de funciones?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. O(1) en promedio
# 2. Para guardar resultados de llamadas repetidas
# 3. cProfile
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se debe hacer antes de optimizar un programa?
# - A) Medir dónde se gasta el tiempo
# - B) Reescribirlo en C
# - C) Quitar los comentarios
# - D) Usar más hilos
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se optimiza solo el cuello de botella medido.
# 
# </details>

# ## PY5.3 · Empaquetado, logging y configuración
# 
# ### Explicado fácil
# Un proyecto profesional no es un archivo suelto: es una carpeta ordenada con dependencias declaradas, registros de lo que pasa y configuración separada del código, para que funcione igual en tu computadora y en el servidor.
# 
# ### Desarrollo
# **Estructura típica.** `src/paquete`, `tests/`, `pyproject.toml` (metadatos y dependencias), `README`, `.gitignore` y dependencias bloqueadas. Entornos: `venv`, `uv` o `poetry`.
# 
# **Logging.** Usar `logging` con niveles (DEBUG, INFO, WARNING, ERROR, CRITICAL) en lugar de `print`.
# 
# ```python
# import logging, os
# logging.basicConfig(level=logging.INFO)
# log = logging.getLogger(__name__)
# log.info("Iniciando")
# clave = os.environ.get("API_KEY")   # nunca escribir secretos en el código
# ```
# 
# Se automatizan formato y chequeos con `black`/`ruff`, `mypy` y `pre-commit`.
# 
# ### Sintaxis clave
# 
# ```python
# pyproject.toml
# venv / uv / poetry
# logging.getLogger(__name__)
# os.environ
# ruff
# black
# pre-commit
# ```
# 


import logging, os

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")
log = logging.getLogger("tienda")

modo = os.environ.get("MODO", "desarrollo")
log.info("Iniciando en modo %s", modo)
try:
    1 / 0
except ZeroDivisionError:
    log.error("Error de cálculo", exc_info=False)
log.debug("Este mensaje no se muestra con nivel INFO")


# ### Ejercicios
# 1. ¿Por qué logging en vez de print?
# 2. ¿Qué es pyproject.toml?
# 3. ¿Qué hace pre-commit?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Permite niveles, formato y destinos configurables
# 2. El archivo de metadatos y dependencias del proyecto
# 3. Ejecuta chequeos automáticos antes de cada commit
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde deben guardarse las contraseñas de un servicio?
# - A) En el código
# - B) En el README
# - C) En GitHub
# - D) En variables de entorno o un gestor de secretos
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Los secretos nunca van en el repositorio.
# 
# </details>

# ## PY5.4 · APIs web con FastAPI
# 
# ### Explicado fácil
# Una API es un mostrador de servicio para otros programas: ellos piden por una dirección y tú respondes con datos. FastAPI es una de las formas más modernas y rápidas de construirlo en Python.
# 
# ### Desarrollo
# **FastAPI.** Usa *type hints* y **Pydantic** para validar la entrada y generar documentación interactiva en `/docs`. Cada ruta se define con un decorador.
# 
# ```python
# from fastapi import FastAPI
# from pydantic import BaseModel
# app = FastAPI()
# class Item(BaseModel):
#     nombre: str
#     precio: float
# @app.post("/items", status_code=201)
# def crear(item: Item): return item
# ```
# 
# **Buenas prácticas REST.** Sustantivos en plural, métodos HTTP correctos, códigos de estado ($200$, $201$, $400$, $404$, $422$, $500$), paginación, versionado (`/v1`) y autenticación (OAuth2, JWT). Se ejecuta con `uvicorn` (ASGI). Separar rutas, modelos, servicios y acceso a datos.
# 
# ### Sintaxis clave
# 
# ```python
# @app.get("/ruta")
# BaseModel (Pydantic)
# uvicorn
# códigos 200/201/400/404/422
# JWT
# /docs
# ```
# 


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Producto(BaseModel):
    nombre: str
    precio: float

bd: dict[int, Producto] = {}

@app.post("/productos/{id}", status_code=201)
def crear(id: int, p: Producto):
    bd[id] = p
    return p

@app.get("/productos/{id}")
def leer(id: int):
    if id not in bd:
        raise HTTPException(status_code=404, detail="No existe")
    return bd[id]


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Al ejecutar: uvicorn app:app --reload
# POST /productos/1 con {"nombre":"Laptop","precio":800} → 201
# GET /productos/1 → {"nombre":"Laptop","precio":800.0}
# GET /productos/9 → 404 {"detail":"No existe"}
# Documentación automática en http://localhost:8000/docs
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace Pydantic en FastAPI?
# 2. ¿Qué servidor ejecuta FastAPI?
# 3. ¿Qué código usar al crear un recurso?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Valida y convierte los datos de entrada
# 2. uvicorn
# 3. 201
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué código HTTP indica que un recurso no existe?
# - A) 404
# - B) 200
# - C) 500
# - D) 201
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 404 significa no encontrado.
# 
# </details>

# ## PY5.5 · Seguridad y buenas prácticas
# 
# ### Explicado fácil
# La seguridad no es un extra: es parte de escribir bien. Los errores más comunes son confiar en lo que escribe el usuario y dejar secretos a la vista.
# 
# ### Desarrollo
# **Riesgos frecuentes (OWASP).**
# 
# - **Inyección SQL:** consultas parametrizadas.
# - **XSS:** escapar la salida.
# - **Secretos expuestos:** variables de entorno o gestores de secretos.
# - **Dependencias vulnerables:** `pip-audit`, dependabot.
# - **Deserialización insegura:** no usar `pickle` con datos externos.
# - **Contraseñas:** guardar *hash* con bcrypt o argon2, nunca texto plano ni MD5.
# - **Entradas sin validar.**
# 
# Principios: mínimo privilegio, defensa en profundidad y fallar de forma segura. Para aleatoriedad criptográfica, `secrets`; para integridad, `hashlib` y `hmac`.
# 
# ### Sintaxis clave
# 
# ```python
# consultas parametrizadas
# bcrypt / argon2
# validar entradas
# secrets
# pip-audit
# mínimo privilegio
# ```
# 


import hashlib
import hmac
import secrets

# Una sal diferente por contraseña / A unique salt for each password.
ITERACIONES = 600_000

def hashear(clave: str, sal: bytes) -> str:
    return hashlib.pbkdf2_hmac("sha256", clave.encode(), sal, ITERACIONES).hex()

# Ejemplo local: guardar sal, iteraciones y hash, nunca la contraseña.
# Local example: store salt, iterations and hash; never the password.
sal = secrets.token_bytes(16)
clave_demo = secrets.token_hex(16)
guardado = hashear(clave_demo, sal)
print(len(guardado))
print(hmac.compare_digest(guardado, hashear(clave_demo, sal)))
print(hmac.compare_digest(guardado, hashear("otra", sal)))
print(len(secrets.token_hex(16)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 64
# True
# False
# 32
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué previene la consulta parametrizada?
# 2. ¿Por qué comparar con compare_digest?
# 3. ¿Qué es el mínimo privilegio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La inyección SQL
# 2. Para evitar ataques de tiempo
# 3. Dar solo los permisos estrictamente necesarios
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se deben guardar las contraseñas?
# - A) Con un hash lento y sal (bcrypt, argon2)
# - B) En texto plano
# - C) Con MD5
# - D) Codificadas en base64
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se usa un hash lento con sal.
# 
# </details>

# ## PY5.6 · Criterio senior: diseño, revisión y liderazgo técnico
# 
# ### Explicado fácil
# Ser senior no es saber más sintaxis: es tomar buenas decisiones, explicarlas, anticipar problemas y hacer mejores a los demás. Un senior piensa en las personas que leerán el código dentro de un año.
# 
# ### Desarrollo
# **Qué distingue a un senior.** Diseña sistemas **modulares y simples**; escribe código legible y probado; hace revisiones de código constructivas (explica el porqué y propone alternativas); documenta decisiones con **ADR**; estima y gestiona riesgos; elige la tecnología adecuada, no la de moda; mide con métricas (latencia, errores, costos); gestiona la deuda técnica de forma consciente y mentoriza.
# 
# **Preguntas de diseño.** ¿Qué pasa si crece $100$ veces? ¿Y si falla este servicio? ¿Cómo se prueba? ¿Cómo se despliega y se revierte? ¿Cómo lo observo (logs, métricas, trazas)?
# 
# #### 💬 Conversación de estudio: «Python profesional»
# 
# **Arquitecta Verónica:** Medimos antes de optimizar, con cProfile; empaquetamos el proyecto y usamos logging y configuración por entorno.
# 
# **Dev Esteban:** ¿Y si hago una API?
# 
# **Verónica:** FastAPI con validación de entrada mediante Pydantic. Y no dejes secretos en el código.
# 
# **Esteban:** ¿Y el criterio senior?
# 
# **Verónica:** Escribir código que otros puedan mantener y revisar con respeto el de los demás.
# 
# ### Fórmulas y reglas
# 
# ```python
# ADR
# code review
# deuda técnica
# SLAs/SLOs
# observabilidad
# mentoría
# simplicidad
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de revisión de código (checklist):
# ☐ ¿Resuelve el problema y tiene pruebas?
# ☐ ¿Los nombres explican la intención?
# ☐ ¿Maneja errores y casos límite?
# ☐ ¿Hay riesgos de seguridad o de rendimiento?
# ☐ ¿Es simple de leer y de cambiar?
# ☐ ¿Se puede desplegar y revertir sin riesgo?
# ☐ ¿Está documentado lo que no es obvio?
# ```

# ### Ejercicios
# 1. ¿Qué buscas en una buena revisión de código?
# 2. ¿Qué es la deuda técnica?
# 3. ¿Cómo ayuda un senior al equipo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Corrección, claridad, pruebas, seguridad y mantenibilidad
# 2. El costo futuro de atajos tomados hoy
# 3. Mentorizando, revisando y compartiendo criterio
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué documenta un ADR?
# - A) Las contraseñas
# - B) Errores de sintaxis
# - C) Decisiones de arquitectura y su razón
# - D) El horario del equipo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es un registro de decisiones técnicas y su contexto.
# 
# </details>
