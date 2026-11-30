#!/usr/bin/env python
# coding: utf-8

# # Lógica de Programación
# 
# Algoritmos, variables, pseudocódigo, decisiones, ciclos, listas, funciones, depuración, búsqueda y ordenamiento, Big-O, recursión y estructuras de datos.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **LP1**: 1. Qué es un algoritmo y el pensamiento computacional; 2. Datos, variables y operaciones; 3. Pseudocódigo y diagramas de flujo; 4. Decisiones: si… entonces… sino; 5. Repeticiones: ciclos MIENTRAS y PARA
# - **LP2**: 1. Listas (arreglos) y cómo recorrerlas; 2. Funciones y descomposición de problemas; 3. Prueba de escritorio y depuración; 4. Búsqueda y ordenamiento
# - **LP3**: 1. Complejidad: cuánto tarda un algoritmo (Big-O); 2. Recursión; 3. Estructuras de datos: pilas, colas, diccionarios y árboles; 4. Cómo resolver problemas de programación (método senior)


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


# # Bloque LP1

# ## LP1.1 · Qué es un algoritmo y el pensamiento computacional
# 
# ### Explicado fácil
# Una receta de cocina es un algoritmo: pasos claros, en orden, que siempre llevan al mismo plato. Programar es escribir recetas para que la computadora las siga.
# 
# ### Desarrollo
# **Algoritmo.** Es una secuencia **finita, ordenada y no ambigua** de pasos que resuelve un problema. Propiedades: tiene entrada, salida, definitud (cada paso es preciso), finitud (termina) y efectividad (cada paso es realizable). Un **programa** es un algoritmo escrito en un lenguaje que la máquina entiende.
# 
# **Pensamiento computacional.** (1) *Descomposición:* dividir el problema; (2) *reconocimiento de patrones;* (3) *abstracción:* ignorar detalles; (4) *diseño del algoritmo.* Método de trabajo: entender, planear, escribir, probar, mejorar.
# 
# **Ejemplo.** Cocer arroz: 1) poner agua a hervir; 2) agregar el arroz; 3) esperar 15 minutos; 4) apagar y servir. Son pasos claros, en orden y finitos.
# 
# ### Sintaxis clave
# 
# ```
# entrada → proceso → salida
# finito
# no ambiguo
# descomposición
# ```
# 


pasos = ["Poner agua a hervir", "Agregar el arroz", "Esperar 15 minutos", "Apagar y servir"]
for i, p in enumerate(pasos, 1): print(f"{i}. {p}")
print("→ Un algoritmo son pasos claros, en orden y finitos.")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1. Poner agua a hervir
# 2. Agregar el arroz
# 3. Esperar 15 minutos
# 4. Apagar y servir
# → Un algoritmo son pasos claros, en orden y finitos.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es descomposición?
# 2. ¿Qué es una abstracción?
# 3. ¿Qué tiene todo algoritmo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dividir un problema en partes más pequeñas
# 2. Ignorar detalles irrelevantes
# 3. Entrada, proceso y salida
# 
# </details>
# 
# ### Pregunta de práctica
# Un algoritmo debe ser…
# - A) Infinito
# - B) Ambiguo
# - C) Secreto
# - D) Finito y no ambiguo
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Termina y cada paso es claro.
# 
# </details>

# ## LP1.2 · Datos, variables y operaciones
# 
# ### Explicado fácil
# Una variable es una cajita con etiqueta donde guardas un dato para usarlo luego.
# 
# ### Desarrollo
# **Datos y variables.** Tipos básicos: **entero**, **real**, **texto** (cadena) y **lógico** (verdadero/falso). Una *variable* es un nombre asociado a una posición de memoria cuyo valor puede cambiar; una *constante* no cambia. Asignación: `x ← 5` (en Python, `x = 5`).
# 
# **Operadores.** Aritméticos (`+ - * /`, división entera `//`, módulo `%`), de comparación (`<  >  ==  !=`) y lógicos (`y`, `o`, `no`). El orden de operaciones es el de las matemáticas. Usa nombres claros: `precio_total`, no `x2`.
# 
# **Ejemplo resuelto.** `precio = 12.5`, `cantidad = 4` → `total = 50.0`. Además `17 // 5 = 3` (cociente) y `17 % 5 = 2` (residuo). La expresión `total > 40 and cantidad == 4` es verdadera.
# 
# ### Sintaxis clave
# 
# ```
# variable ← valor
# tipos: entero, real, texto, lógico
# operadores
# módulo %
# ```
# 


precio = 12.5; cantidad = 4
total = precio * cantidad
print("total =", total)
print("17 // 5 =", 17 // 5, "(cociente)   17 % 5 =", 17 % 5, "(residuo)")
print("¿total > 40 y cantidad == 4?", total > 40 and cantidad == 4)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# total = 50.0
# 17 // 5 = 3 (cociente)   17 % 5 = 2 (residuo)
# ¿total > 40 y cantidad == 4? True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una variable?
# 2. ¿Qué tipo es 3.14?
# 3. ¿Qué hace la asignación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un nombre que guarda un valor
# 2. Real
# 3. Guarda un valor en una variable
# 
# </details>
# 
# ### Pregunta de práctica
# El operador módulo (%) da…
# - A) El doble
# - B) El cociente
# - C) El residuo de una división
# - D) La raíz
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. 17 % 5 = 2.
# 
# </details>

# ## LP1.3 · Pseudocódigo y diagramas de flujo
# 
# ### Explicado fácil
# Antes de construir una casa haces planos. Antes de programar escribes los pasos en español sencillo o con un diagrama.
# 
# ### Desarrollo
# **Pseudocódigo.** Describe el algoritmo en lenguaje casi natural con estructuras estándar: INICIO, LEER, ESCRIBIR, SI…ENTONCES, MIENTRAS, PARA, FIN. Separa el *pensar* del *escribir código*.
# 
# **Diagrama de flujo.** Óvalo: inicio o fin; paralelogramo: entrada o salida; rectángulo: proceso; rombo: decisión; flechas: flujo.
# 
# **Prueba de escritorio.** Se ejecuta el algoritmo a mano con valores concretos para validarlo.
# 
# **Ejemplo resuelto (promedio de tres notas).**
# 
# ```
# INICIO
#   LEER n1, n2, n3
#   promedio ← (n1 + n2 + n3) / 3
#   ESCRIBIR promedio
# FIN
# ```
# 
# Con $14, 16, 18$: $\dfrac{14+16+18}{3}=16$.
# 
# ### Sintaxis clave
# 
# ```
# INICIO
# LEER
# ESCRIBIR
# SI
# MIENTRAS
# PARA
# FIN
# rombo = decisión
# ```
# 


print("INICIO")
print("  LEER n1, n2, n3")
print("  promedio ← (n1 + n2 + n3) / 3")
print("  ESCRIBIR promedio")
print("FIN")
n1, n2, n3 = 14, 16, 18
print("Prueba de escritorio con 14, 16, 18 → promedio =", (n1 + n2 + n3) / 3)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# INICIO
#   LEER n1, n2, n3
#   promedio ← (n1 + n2 + n3) / 3
#   ESCRIBIR promedio
# FIN
# Prueba de escritorio con 14, 16, 18 → promedio = 16.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el pseudocódigo?
# 2. ¿Qué forma es el inicio/fin?
# 3. ¿Qué es una prueba de escritorio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pasos en lenguaje casi natural
# 2. Óvalo
# 3. Simular el algoritmo con valores concretos
# 
# </details>
# 
# ### Pregunta de práctica
# En un diagrama de flujo, el rombo representa…
# - A) El inicio
# - B) Una decisión
# - C) Un proceso
# - D) Una entrada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tiene salidas Sí / No.
# 
# </details>

# ## LP1.4 · Decisiones: si… entonces… sino
# 
# ### Explicado fácil
# Si hay sol, salgo sin paraguas; si no, llevo paraguas. Los programas también eligen caminos.
# 
# ### Desarrollo
# **Condicionales.** Simple (`SI`), doble (`SI … SINO`) y múltiple (`SI … SINO SI …` o `SEGÚN`). La condición es una expresión lógica; se pueden anidar o combinar con `Y`, `O`, `NO`. Cuidado con el **orden** de las condiciones y con los **casos límite**.
# 
# **Buenas prácticas.** Cubrir todos los casos, evitar condiciones redundantes y probar los límites.
# 
# **Ejemplo resuelto (clasificar una nota).**
# 
# ```python
# def clasifica(n):
#     if n >= 14: return "Aprobado"
#     elif n >= 10: return "Supletorio"
#     return "Reprobado"
# ```
# 
# $9\to$ Reprobado; $10\to$ Supletorio; $13{,}9\to$ Supletorio; $14\to$ Aprobado; $20\to$ Aprobado. Si se invirtiera el orden de las condiciones, todos serían «Supletorio».
# 
# ### Sintaxis clave
# 
# ```
# SI cond ENTONCES … SINO …
# Y / O / NO
# casos límite
# ```
# 


def clasifica(n):
    if n >= 14: return "Aprobado"
    elif n >= 10: return "Supletorio"
    return "Reprobado"
for n in (9, 10, 13.9, 14, 20): print(n, "→", clasifica(n))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 9 → Reprobado
# 10 → Supletorio
# 13.9 → Supletorio
# 14 → Aprobado
# 20 → Aprobado
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace SI/SINO?
# 2. ¿Qué es un caso límite?
# 3. ¿Qué es anidar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Elige entre dos caminos
# 2. Un valor en el borde de una condición
# 3. Poner una decisión dentro de otra
# 
# </details>
# 
# ### Pregunta de práctica
# En condiciones encadenadas, conviene probar…
# - A) Solo valores grandes
# - B) Solo el primero
# - C) Ninguno
# - D) Los valores límite
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Allí suelen estar los errores.
# 
# </details>

# ## LP1.5 · Repeticiones: ciclos MIENTRAS y PARA
# 
# ### Explicado fácil
# Si tienes que escribir tu nombre 100 veces, no lo escribes: dices «repite 100 veces».
# 
# ### Desarrollo
# **Ciclos.** `MIENTRAS` (while) repite mientras la condición sea verdadera (no se sabe cuántas veces); `PARA` (for) repite un número conocido de veces o recorre una colección. Partes: inicialización, condición, cuerpo, actualización.
# 
# **Peligros.** *Ciclo infinito* (la condición nunca se vuelve falsa) y *error por uno* (off-by-one).
# 
# **Patrones.** Contador, acumulador (sumas), bandera, máximo y mínimo.
# 
# **Ejemplo resuelto.** Suma $1+2+3+4+5=15$ con acumulador. Con `n = 1; while n < 100: n *= 2` se llega a $128$, la primera potencia de $2$ que supera $100$. Para el máximo de $[4,9,2,7]$ se inicia con `None` y se actualiza si $x>$ máximo: resultado $9$.
# 
# #### 💬 Conversación de estudio: «Pensar como programador»
# 
# **Instructor Joel:** Un algoritmo es una secuencia finita de pasos. En pseudocódigo: SI edad >= 18 ENTONCES mostrar «mayor».
# 
# **Alumna Daniela:** Y MIENTRAS repite mientras la condición sea verdadera, y PARA un número fijo de veces.
# 
# **Joel:** Antes de programar, dibuja un diagrama de flujo.
# 
# ### Sintaxis clave
# 
# ```
# MIENTRAS cond
# PARA i DESDE a HASTA b
# contador
# acumulador
# bucle infinito
# ```
# 


suma = 0
for i in range(1, 6): suma += i
print("suma 1..5 =", suma)
n = 1
while n < 100: n *= 2
print("primer potencia de 2 que supera 100:", n)
maximo = None
for x in [4, 9, 2, 7]:
    if maximo is None or x > maximo: maximo = x
print("máximo =", maximo)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# suma 1..5 = 15
# primer potencia de 2 que supera 100: 128
# máximo = 9
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuándo usar MIENTRAS?
# 2. ¿Qué es un acumulador?
# 3. ¿Qué es off-by-one?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando no se sabe cuántas veces repetir
# 2. Una variable que va sumando valores
# 3. Un error de una unidad en los límites del ciclo
# 
# </details>
# 
# ### Pregunta de práctica
# Un ciclo infinito ocurre cuando…
# - A) El ciclo es corto
# - B) Hay un contador
# - C) Se usa PARA
# - D) La condición nunca se vuelve falsa
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Nada cambia la condición.
# 
# </details>

# # Bloque LP2

# ## LP2.1 · Listas (arreglos) y cómo recorrerlas
# 
# ### Explicado fácil
# Una lista es una fila de casilleros numerados. Para saber qué hay en cada uno, los recorres uno por uno.
# 
# ### Desarrollo
# **Listas (arreglos).** Guardan varios valores bajo un nombre; cada posición tiene un **índice** (empieza en $0$ en la mayoría de lenguajes). Operaciones: acceder, modificar, agregar, quitar, longitud, recorrer. Patrones de recorrido: suma, promedio, contar con condición, buscar, máximo y mínimo, filtrar, transformar. Listas bidimensionales: matrices `m[i][j]`. Error típico: índice fuera de rango.
# 
# **Ejemplo resuelto.** `notas = [14, 8, 17, 12, 19]`: promedio $\frac{70}{5}=14$; aprobados ($\ge14$): $[14,17,19]$; el máximo $19$ está en la posición $4$. En `[[1,2],[3,4]]`, `m[1][0]` es $3$.
# 
# ### Sintaxis clave
# 
# ```
# a[0]
# len(a)
# recorrer
# filtrar
# matriz a[i][j]
# ```
# 


notas = [14, 8, 17, 12, 19]
print("promedio:", sum(notas) / len(notas))
print("aprobados (≥ 14):", [n for n in notas if n >= 14])
print("posición del máximo:", notas.index(max(notas)))
matriz = [[1, 2], [3, 4]]
print("matriz[1][0] =", matriz[1][0])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# promedio: 14.0
# aprobados (≥ 14): [14, 17, 19]
# posición del máximo: 4
# matriz[1][0] = 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un índice?
# 2. ¿Qué es un error de rango?
# 3. ¿Qué es una matriz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La posición de un elemento
# 2. Acceder a una posición que no existe
# 3. Una lista de listas con filas y columnas
# 
# </details>
# 
# ### Pregunta de práctica
# El primer elemento de una lista suele tener índice…
# - A) −1
# - B) 0
# - C) Depende del azar
# - D) 1
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. En la mayoría de lenguajes se cuenta desde 0.
# 
# </details>

# ## LP2.2 · Funciones y descomposición de problemas
# 
# ### Explicado fácil
# Una función es una mini-máquina: le das datos, hace su trabajo y te devuelve un resultado. Así divides un problema grande en partes manejables.
# 
# ### Desarrollo
# **Funciones.** Tienen nombre, **parámetros** (entradas) y **valor de retorno**. Ventajas: reutilizar código, probarlo por separado y leerlo mejor (principio **DRY**: no te repitas). Las variables locales viven solo dentro de la función (*alcance*). Una función hace **una sola cosa** y su nombre dice qué hace.
# 
# **Descomposición top-down.** Se divide el problema en subproblemas y cada uno se resuelve con una función.
# 
# **Ejemplo resuelto.** `promedio(lista)` y `es_aprobado(n)` se combinan en `reporte(notas)`: con $[14,16,18]$ → «promedio 16,0 → aprobado»; con $[8,10,12]$ → «promedio 10,0 → no aprobado».
# 
# ### Sintaxis clave
# 
# ```
# función nombre(parámetros) → retorno
# DRY
# alcance local
# ```
# 


def promedio(lista): return sum(lista) / len(lista)
def es_aprobado(n): return n >= 14
def reporte(notas):
    p = promedio(notas)
    return f"promedio {p:.1f} → " + ("aprobado" if es_aprobado(p) else "no aprobado")
print(reporte([14, 16, 18]))
print(reporte([8, 10, 12]))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# promedio 16.0 → aprobado
# promedio 10.0 → no aprobado
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un parámetro?
# 2. ¿Qué significa DRY?
# 3. ¿Qué es una variable local?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un dato de entrada de la función
# 2. No repetir código
# 3. Una que solo existe dentro de la función
# 
# </details>
# 
# ### Pregunta de práctica
# Una buena función…
# - A) Hace todo
# - B) No tiene nombre
# - C) Usa variables globales
# - D) Hace una sola cosa
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Responsabilidad única.
# 
# </details>

# ## LP2.3 · Prueba de escritorio y depuración
# 
# ### Explicado fácil
# Cuando algo no sale bien, no adivines: sigue el programa paso a paso con un lápiz y mira cómo cambian las variables.
# 
# ### Desarrollo
# **Prueba de escritorio.** Tabla con una fila por paso y una columna por variable.
# 
# **Tipos de error.** *Sintaxis* (el lenguaje no lo entiende), *ejecución* (falla al correr) y *lógica* (corre, pero el resultado es incorrecto: el más difícil).
# 
# **Depurar.** (1) Reproducir el error; (2) aislarlo (dividir y vencer); (3) imprimir valores o usar un depurador con puntos de ruptura; (4) corregir y volver a probar. **Casos de prueba:** normales, límite y erróneos. Conviene escribir pruebas automáticas.
# 
# **Ejemplo resuelto.** `suma_hasta(4)` imprime la traza $i=1,\ total=1$; $i=2,\ 3$; $i=3,\ 6$; $i=4,\ 10$ y devuelve $10$. El caso límite `suma_hasta(0)` devuelve $0$.
# 
# ### Sintaxis clave
# 
# ```
# sintaxis
# ejecución
# lógica
# punto de ruptura
# casos de prueba
# ```
# 


def suma_hasta(n):
    total = 0
    for i in range(1, n + 1):
        total += i
        print(f"  i={i}  total={total}")      # traza (prueba de escritorio)
    return total
print("resultado:", suma_hasta(4))
print("caso límite n = 0 →", suma_hasta(0))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#   i=1  total=1
#   i=2  total=3
#   i=3  total=6
#   i=4  total=10
# resultado: 10
# caso límite n = 0 → 0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un punto de ruptura?
# 2. ¿Qué casos probar?
# 3. ¿Qué es dividir y vencer al depurar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una pausa del programa para inspeccionar valores
# 2. Normales, límite y erróneos
# 3. Aislar la parte que falla
# 
# </details>
# 
# ### Pregunta de práctica
# El error de lógica es el que…
# - A) Es de ortografía
# - B) Corre pero da un resultado equivocado
# - C) No existe
# - D) Impide ejecutar
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. No hay mensaje de error: hay que razonar.
# 
# </details>

# ## LP2.4 · Búsqueda y ordenamiento
# 
# ### Explicado fácil
# Buscar una palabra en un diccionario ordenado es rapidísimo: abres por la mitad y descartas la mitad cada vez.
# 
# ### Desarrollo
# **Búsqueda.** *Lineal:* revisa uno por uno ($n$ pasos). *Binaria:* exige lista ordenada; compara con el medio y descarta la mitad ($\log_2n$ pasos).
# 
# **Ordenamiento.** Simples: burbuja, selección, inserción ($\approx n^2$ pasos). Eficientes: mezcla (*merge sort*) y rápido (*quick sort*), $\approx n\log n$. En la práctica se usa el `sort` del lenguaje. Un orden es **estable** si respeta el orden de los iguales.
# 
# **Ejemplo resuelto.** Burbuja ordena $[9,3,7,1,5]$ en $[1,3,5,7,9]$. La búsqueda binaria de $7$ compara con el medio ($5$), descarta la mitad izquierda y lo encuentra en la posición $3$ en solo $2$ pasos.
# 
# #### 💬 Conversación de estudio: «Buenas prácticas»
# 
# **Mentora Lucía:** Divide un problema en funciones pequeñas y haz una prueba de escritorio con valores sencillos.
# 
# **Alumno Hugo:** ¿Y para buscar en una lista ordenada?
# 
# **Lucía:** Búsqueda binaria: descartas la mitad en cada paso, en lugar de revisar elemento por elemento.
# 
# ### Sintaxis clave
# 
# ```
# lineal O(n)
# binaria O(log n)
# burbuja O(n²)
# merge sort O(n log n)
# ```
# 


def burbuja(a):
    a = a[:]
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j+1]: a[j], a[j+1] = a[j+1], a[j]
    return a
def binaria(a, x):
    lo, hi, pasos = 0, len(a) - 1, 0
    while lo <= hi:
        pasos += 1; mid = (lo + hi) // 2
        if a[mid] == x: return mid, pasos
        lo, hi = (mid + 1, hi) if a[mid] < x else (lo, mid - 1)
    return -1, pasos
d = burbuja([9, 3, 7, 1, 5]); print("ordenada:", d)
print("buscar 7 →", binaria(d, 7), "(posición, pasos)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ordenada: [1, 3, 5, 7, 9]
# buscar 7 → (3, 2) (posición, pasos)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuántos pasos aprox. toma binaria en 1 000 000?
# 2. ¿Qué es merge sort?
# 3. ¿Qué es un orden estable?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 20
# 2. Un ordenamiento eficiente que divide y mezcla
# 3. Uno que mantiene el orden relativo de iguales
# 
# </details>
# 
# ### Pregunta de práctica
# La búsqueda binaria necesita…
# - A) Una lista vacía
# - B) Texto
# - C) Un bucle infinito
# - D) Una lista ordenada
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Se descarta la mitad con cada comparación.
# 
# </details>

# # Bloque LP3

# ## LP3.1 · Complejidad: cuánto tarda un algoritmo (Big-O)
# 
# ### Explicado fácil
# Si tu amigo busca un nombre en una lista de 10 personas o de 10 millones, ¿tarda lo mismo? Big-O mide cómo crece el trabajo cuando crecen los datos.
# 
# ### Desarrollo
# **Big-O.** Describe el crecimiento del tiempo (o la memoria) según el tamaño $n$ de la entrada, ignorando constantes:
# 
# $$O(1)<O(\log n)<O(n)<O(n\log n)<O(n^2)<O(2^n).$$
# 
# Se cuentan bucles anidados y llamadas recursivas. Hay un compromiso tiempo–espacio. Medir antes de optimizar.
# 
# **Ejemplo resuelto.**
# 
# | $n$ | $\log_2 n$ | $n\log_2 n$ | $n^2$ |
# |---|---|---|---|
# | $10$ | $3{,}3$ | $33$ | $100$ |
# | $1000$ | $10{,}0$ | $9966$ | $10^6$ |
# | $10^6$ | $19{,}9$ | $\approx2\times10^7$ | $10^{12}$ |
# 
# Con un millón de datos, $O(n^2)$ es inviable (billones de operaciones) y $O(n\log n)$ sí.
# 
# ### Sintaxis clave
# 
# ```
# O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)
# ```
# 


import math
print(f"{'n':>10} {'log n':>8} {'n log n':>12} {'n²':>16}")
for n in (10, 1000, 1_000_000):
    print(f"{n:>10} {math.log2(n):>8.1f} {n*math.log2(n):>12.0f} {n*n:>16}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#          n    log n      n log n               n²
#         10      3.3           33              100
#       1000     10.0         9966          1000000
#    1000000     19.9     19931569    1000000000000
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ignora Big-O?
# 2. ¿Qué es O(1)?
# 3. ¿Qué es mejor, O(n log n) u O(n²)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las constantes
# 2. Tiempo constante
# 3. O(n log n)
# 
# </details>
# 
# ### Pregunta de práctica
# Dos bucles anidados que recorren n elementos dan…
# - A) O(n)
# - B) O(log n)
# - C) O(1)
# - D) O(n²)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. n veces n.
# 
# </details>

# ## LP3.2 · Recursión
# 
# ### Explicado fácil
# Las muñecas rusas: abres una y dentro hay otra igual, más pequeña, hasta que llegas a la más chica.
# 
# ### Desarrollo
# **Recursión.** Una función se llama a sí misma resolviendo un caso más pequeño. Necesita un **caso base** (detiene la recursión) y un **caso recursivo** que se acerque al base. Ejemplos: factorial, Fibonacci, suma de una lista, torres de Hanoi, árboles. La **pila de llamadas** guarda cada paso; una recursión muy profunda causa desbordamiento de pila. Se puede reescribir con ciclos; la **memoización** evita recalcular.
# 
# $$n!=n\cdot(n-1)!,\quad 0!=1;\qquad F_n=F_{n-1}+F_{n-2},\quad F_0=0,\ F_1=1 .$$
# 
# **Ejemplo resuelto.** $5!=120$; $10!=3\,628\,800$; Fibonacci: $0,1,1,2,3,5,8,13,21,34,55,89$. Con memoización, $F_{80}=23\,416\,728\,348\,467\,685$ se calcula al instante.
# 
# ### Sintaxis clave
# 
# ```
# caso base + caso recursivo
# pila de llamadas
# memoización
# ```
# 


from functools import lru_cache
def fact(n): return 1 if n <= 1 else n * fact(n - 1)
@lru_cache(None)
def fib(n): return n if n < 2 else fib(n - 1) + fib(n - 2)
print("5! =", fact(5), "  10! =", fact(10))
print("Fibonacci:", [fib(i) for i in range(12)])
print("fib(80) con memoización =", fib(80))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5! = 120   10! = 3628800
# Fibonacci: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
# fib(80) con memoización = 23416728348467685
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el caso recursivo?
# 2. ¿Qué es memoización?
# 3. ¿Qué es desbordamiento de pila?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La parte que se llama a sí misma con un problema menor
# 2. Guardar resultados para no recalcularlos
# 3. Demasiadas llamadas sin terminar
# 
# </details>
# 
# ### Pregunta de práctica
# Toda recursión necesita…
# - A) Un ciclo
# - B) Una lista
# - C) Un error
# - D) Un caso base
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Para detenerse.
# 
# </details>

# ## LP3.3 · Estructuras de datos: pilas, colas, diccionarios y árboles
# 
# ### Explicado fácil
# Una pila de platos (el último que pones es el primero que sacas), una fila del banco (el primero que llega es el primero que sale): cada estructura sirve para un problema.
# 
# ### Desarrollo
# **Estructuras de datos.**
# 
# | Estructura | Idea | Usos |
# |---|---|---|
# | Pila (LIFO) | último en entrar, primero en salir | deshacer, paréntesis, recursión |
# | Cola (FIFO) | primero en entrar, primero en salir | turnos, procesos |
# | Diccionario (hash) | clave $\to$ valor, búsqueda $\approx O(1)$ | índices, conteos |
# | Conjunto | sin repetidos | pertenencia |
# | Árbol | jerarquía | carpetas, decisiones |
# | Grafo | nodos y aristas | redes, mapas |
# 
# Elegir la estructura adecuada es la mitad del problema.
# 
# **Ejemplo resuelto.** Con una pila se valida el balance de paréntesis: `(())` $\to$ verdadero; `(()` $\to$ falso (queda un `(` sin cerrar). Una cola atiende a Ana antes que a Luis y Eva.
# 
# ### Sintaxis clave
# 
# ```
# pila LIFO
# cola FIFO
# diccionario clave→valor
# árbol
# grafo
# ```
# 


from collections import deque
pila = []; [pila.append(x) for x in "abc"]; print("pila sale:", pila.pop(), "(último en entrar)")
cola = deque(["Ana", "Luis", "Eva"]); print("cola sale:", cola.popleft(), "(primero en entrar)")
def balanceado(s):
    st = []
    for ch in s:
        if ch == "(": st.append(ch)
        elif ch == ")":
            if not st: return False
            st.pop()
    return not st
print("(()) →", balanceado("(())"), "   (() →", balanceado("(()"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# pila sale: c (último en entrar)
# cola sale: Ana (primero en entrar)
# (()) → True    (() → False
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es FIFO?
# 2. ¿Cuál es la ventaja del diccionario?
# 3. ¿Dónde se usa una pila?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El primero en entrar es el primero en salir
# 2. Búsqueda por clave casi inmediata
# 3. Deshacer, paréntesis, recursión
# 
# </details>
# 
# ### Pregunta de práctica
# Una pila funciona con el principio…
# - A) FIFO
# - B) Aleatorio
# - C) Alfabético
# - D) LIFO (último en entrar, primero en salir)
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Como una pila de platos.
# 
# </details>

# ## LP3.4 · Cómo resolver problemas de programación (método senior)
# 
# ### Explicado fácil
# Un programador experto no empieza a escribir de inmediato: primero entiende, luego planea, luego prueba. Ese método sirve para cualquier problema.
# 
# ### Desarrollo
# **Método para resolver problemas.** (1) *Entender:* reformular, identificar entradas, salidas y restricciones. (2) *Ejemplos:* resolver a mano casos pequeños y límite. (3) *Plan:* dividir en subproblemas, elegir estructuras y escribir pseudocódigo. (4) *Implementar* en pasos pequeños y probar cada uno. (5) *Revisar:* casos extremos, complejidad, legibilidad. (6) *Mejorar:* refactorizar.
# 
# **Patrones frecuentes.** Dos punteros, ventana deslizante, contar con diccionario, dividir y vencer, programación dinámica.
# 
# **Ejemplo resuelto.** «Hallar dos números de una lista que sumen $10$». Para $[2,7,8,3]$ las parejas son $(2,8)$ y $(7,3)$. Plan: recorrer la lista guardando en un diccionario los valores vistos y buscar $10-x$. Costo $O(n)$ en lugar de $O(n^2)$. Pruebas: lista vacía, un solo elemento, sin pareja.
# 
# #### 💬 Conversación de estudio: «Eficiencia y recursión»
# 
# **Profesor Pablo:** Un algoritmo O(n) crece linealmente y uno O(n²) mucho más rápido.
# 
# **Alumna Rosa:** Una recursión necesita un caso base y un paso recursivo, como el factorial. Y las pilas, colas, diccionarios y árboles se eligen según el problema.
# 
# **Pablo:** Primero entiende el problema, luego diseña y al final optimiza.
# 
# ### Sintaxis clave
# 
# ```
# entender → ejemplos → plan → implementar → revisar → mejorar
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Ejemplo: «hallar los dos números de una lista que suman 10»
# 1) Entender → entrada: lista; salida: pareja; ¿hay repetidos?
# 2) Ejemplo → [2, 7, 8, 3] → (2, 8) y (7, 3)
# 3) Plan → recorrer; guardar en un diccionario los vistos; buscar 10 − x
# 4) Costo → O(n) en lugar de O(n²)
# 5) Probar → lista vacía, un solo elemento, sin pareja
# ```

# ### Ejercicios
# 1. ¿Qué es el patrón de dos punteros?
# 2. ¿Por qué probar casos extremos?
# 3. ¿Cómo se mejora la lógica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Recorrer una lista con dos índices a la vez
# 2. Ahí suelen estar los errores
# 3. Practicando todos los días
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de escribir código conviene…
# - A) Copiar una solución
# - B) Entender el problema y probar a mano ejemplos
# - C) Usar muchas variables
# - D) Escribir sin pensar
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El método ahorra horas de depuración.
# 
# </details>
