#!/usr/bin/env python
# coding: utf-8

# # Ciencia de Datos
# 
# Programación, análisis e ingeniería de datos, inteligencia artificial y software.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **12**: 1. Pensamiento computacional, algoritmos y diagramas de flujo; 2. Variables, tipos de datos y operadores en Python; 3. Condicionales y bucles; 4. Funciones, parámetros y alcance; 5. Listas, tuplas, conjuntos y diccionarios; 6. Cadenas, archivos y excepciones; 7. Programación orientada a objetos; 8. Recursividad; 9. Complejidad algorítmica y notación Big O; 10. Estructuras de datos; 11. Búsqueda y ordenamiento; 12. Git, GitHub y control de versiones; 13. Terminal, pruebas unitarias y depuración
# - **13**: 1. Ciclo de vida de un proyecto de datos; 2. Tipos y calidad de los datos; 3. Limpieza y transformación de datos; 4. Excel: fórmulas, tablas dinámicas y Power Query; 5. SQL básico: SELECT, WHERE, GROUP BY, HAVING, ORDER BY; 6. JOIN, subconsultas, CTE y funciones de ventana; 7. Bases de datos relacionales; 8. Python para datos: NumPy y pandas; 9. Visualización con Matplotlib y Seaborn; 10. Análisis exploratorio de datos (EDA); 11. KPIs, métricas y objetivos; 12. Power BI, modelo de datos y DAX; 13. Modelado dimensional: esquema estrella; 14. Dashboards y storytelling con datos; 15. Segmentación, cohortes, embudos y retención; 16. Automatización de informes y ética de datos
# - **14**: 1. Arquitectura de sistemas de datos; 2. Diseño y normalización de bases de datos; 3. SQL avanzado, índices y transacciones; 4. Bases de datos NoSQL; 5. ETL, ELT y pipelines; 6. Data warehouse, data lake y lakehouse; 7. Formatos de archivo y APIs REST; 8. Web scraping responsable; 9. Procesamiento por lotes, streaming y Spark; 10. Orquestación con Airflow; 11. Nube, Docker y CI/CD; 12. Calidad, observabilidad, gobierno y DataOps
# - **15**: 1. Fundamentos de IA y tipos de aprendizaje; 2. Preparación de datos y división train/validación/test; 3. Regresión lineal y logística; 4. Árboles de decisión, Random Forest y Boosting; 5. KNN y máquinas de soporte vectorial; 6. Clustering y reducción de dimensionalidad (PCA); 7. Métricas de evaluación; 8. Sobreajuste, validación cruzada y regularización; 9. Ingeniería de características y series temporales; 10. Sistemas de recomendación y NLP; 11. Redes neuronales y aprendizaje profundo; 12. Visión por computadora; 13. LLM, embeddings, búsqueda semántica y RAG; 14. IA responsable, despliegue y MLOps
# - **16**: 1. Requisitos y análisis de sistemas; 2. UML y modelado; 3. Arquitectura, patrones de diseño y SOLID; 4. Desarrollo web: frontend, backend y APIs; 5. Autenticación, autorización y ciberseguridad; 6. Pruebas de software y depuración; 7. Metodologías ágiles: Scrum y Kanban; 8. Git colaborativo, CI/CD y DevOps; 9. Observabilidad, sistemas operativos y redes; 10. Escalabilidad, sistemas distribuidos y documentación; 11. Calidad de software y gestión de proyectos
# - **17**: 1. Proyecto 1: análisis exploratorio con Python; 2. Proyecto 2: base de datos, pipeline y dashboard; 3. Proyecto 3: modelo predictivo y API; 4. Proyecto 4: aplicación completa y despliegue; 5. Pruebas técnicas y entrevistas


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


# # Bloque 12

# ## 12.1 · Pensamiento computacional, algoritmos y diagramas de flujo
# 
# ### Explicado fácil
# Un algoritmo es una receta: pasos claros, en orden, que siempre llegan a un resultado. Para hacer jugo de naranja: 1) lavar, 2) cortar, 3) exprimir, 4) servir. Programar es escribir recetas que una computadora pueda seguir. Un diagrama de flujo dibuja esa receta con figuras.
# 
# ### Explicación completa
# Pensamiento computacional: descomponer un problema, reconocer patrones, abstraer lo importante y diseñar un algoritmo. Un algoritmo es una secuencia finita y ordenada de pasos. Se representa con pseudocódigo o diagramas de flujo (óvalo = inicio/fin, rectángulo = proceso, rombo = decisión).
# 

# ### Ejemplo
# 
# ```
# Algoritmo para saber si un número es par: 1) Leer n. 2) Si n mod 2 = 0, mostrar «par»; si no, «impar». 3) Fin.
# ```

# ### Pregunta de práctica
# En un diagrama de flujo, una decisión (sí/no) se representa con un:
# - A) Rectángulo
# - B) Rombo
# - C) Óvalo
# - D) Círculo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El rombo indica una condición.
# 
# </details>

# ## 12.2 · Variables, tipos de datos y operadores en Python
# 
# ### Explicado fácil
# Una variable es una caja con nombre donde guardas un dato: frutas = 5. El tipo dice qué guardas: un número entero, uno con decimales, un texto o verdadero/falso. Los operadores hacen cuentas y comparaciones con esas cajas.
# 
# ### Explicación completa
# Una variable guarda un valor. Tipos básicos: int (enteros), float (decimales), str (texto), bool (True/False). Operadores aritméticos: + − * / // (división entera) % (residuo) ** (potencia). Comparación: == != < > <= >=. Lógicos: and, or, not.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle x = 10$$
# $$\displaystyle \text{type}(x) \to \text{int}$$
# - 7 // 2 = 3
# $$\displaystyle 7 \% 2 = 1$$
# - 2 ** 3 = 8
# 

# ### Ejemplo
# 
# ```
# nombre = "Ana"; edad = 20; print(f"{nombre} tiene {edad} años")
# ```

# ### Pregunta de práctica
# ¿Qué devuelve 17 % 5 en Python?
# - A) 3
# - B) 2
# - C) 3,4
# - D) 12
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 17 = 3·5 + 2; el residuo es 2.
# 
# </details>

# ## 12.3 · Condicionales y bucles
# 
# ### Explicado fácil
# Un condicional es una decisión: «si llueve, llevo paraguas; si no, llevo gorra». Un bucle es repetir: «mientras haya platos sucios, lava uno». Con solo estas dos ideas se construyen casi todos los programas.
# 
# ### Explicación completa
# if / elif / else ejecutan código según condiciones. for recorre una secuencia; while repite mientras se cumpla una condición. break sale del bucle; continue salta a la siguiente vuelta.
# 
# ### Sintaxis clave
# 
# ```
# for i in range(5): → i = 0, 1, 2, 3, 4
# ```
# 


suma = 0
for n in range(1, 11):
    suma += n
print(suma)  # 55


# ### Pregunta de práctica
# ¿Cuántas veces se ejecuta el cuerpo de for i in range(2, 10, 2)?
# - A) 4
# - B) 5
# - C) 8
# - D) 10
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Valores: 2, 4, 6, 8.
# 
# </details>

# ## 12.4 · Funciones, parámetros y alcance
# 
# ### Explicado fácil
# Una función es una mini-receta con nombre que puedes usar muchas veces. Le das ingredientes (parámetros) y te devuelve un resultado (return). En vez de escribir diez veces cómo calcular un área, escribes calcular_area() una vez y la llamas cuando la necesites.
# 
# ### Explicación completa
# Una función agrupa código reutilizable; recibe parámetros y devuelve un valor con return. Las variables definidas dentro de una función son locales (solo existen ahí).
# 
# ### Sintaxis clave
# 
# ```
# def nombre(parametros):
#     return valor
# ```
# 


def area_circulo(r):
    return 3.1416 * r ** 2
area_circulo(2)  # 12.5664


# ### Pregunta de práctica
# Si una función no tiene return, ¿qué devuelve en Python?
# - A) 0
# - B) Un error
# - C) None
# - D) False
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Por defecto devuelve None.
# 
# </details>

# ## 12.5 · Listas, tuplas, conjuntos y diccionarios
# 
# ### Explicado fácil
# Lista: una fila de frutas que puedes cambiar. Tupla: una fila que ya no se puede modificar. Conjunto: una bolsa sin repetidos. Diccionario: una agenda donde buscas por nombre (clave) y obtienes el teléfono (valor).
# 
# ### Explicación completa
# Lista [ ]: ordenada y modificable. Tupla ( ): ordenada e inmutable. Conjunto { }: sin orden ni repetidos. Diccionario {clave: valor}: busca valores por clave muy rápido.
# 
# ### Fórmulas y reglas
# 
# - lista[0] primer elemento
# - lista[-1] último
# - lista[1:3] rebanada
# - dic["clave"]
# 

# ### Ejemplo
# 
# ```
# notas = {"Ana": 9, "Luis": 7}; notas["Ana"] → 9. set([1, 1, 2]) → {1, 2}.
# ```

# ### Pregunta de práctica
# ¿Qué estructura usarías para eliminar elementos duplicados de una lista?
# - A) Tupla
# - B) Diccionario
# - C) Conjunto (set)
# - D) String
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Un set no permite repetidos.
# 
# </details>

# ## 12.6 · Cadenas, archivos y excepciones
# 
# ### Explicado fácil
# Un texto (string) se puede cortar, juntar o convertir a mayúsculas. Los archivos guardan información aunque apagues la computadora. Las excepciones son el plan B: si el usuario escribe «hola» donde iba un número, el programa no se rompe, avisa.
# 
# ### Explicación completa
# Los strings tienen métodos: .upper(), .lower(), .split(), .strip(), .replace(). Los archivos se abren con with open(...) para cerrarse solos. try/except captura errores para que el programa no se caiga.
# 
# ### Sintaxis clave
# 
# ```
# with open("datos.txt") as f:
# try: ... except ValueError: ...
# ```
# 


try:
    n = int(input("Número: "))
except ValueError:
    print("Eso no es un número")


# ### Pregunta de práctica
# ¿Qué devuelve "hola mundo".split()?
# - A) "hola mundo"
# - B) ["hola", "mundo"]
# - C) ["h","o","l","a"]
# - D) 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. split() separa por espacios y devuelve una lista.
# 
# </details>

# ## 12.7 · Programación orientada a objetos
# 
# ### Explicado fácil
# Una clase es un molde de galletas; los objetos son las galletas. El molde «Fruta» define que toda fruta tiene color y peso; luego creas una manzana y una pera. La herencia permite que «Manzana» herede todo de «Fruta» y agregue lo suyo.
# 
# ### Explicación completa
# Una clase es un molde; un objeto es una instancia. Pilares: encapsulamiento (ocultar detalles), herencia (una clase hereda de otra), polimorfismo (mismo método, distinto comportamiento) y abstracción.
# 
# ### Sintaxis clave
# 
# ```
# class Perro:
#     def __init__(self, nombre):
#         self.nombre = nombre
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# class Animal: def hablar(self): ...
# class Gato(Animal): def hablar(self): return "Miau"  # herencia + polimorfismo
# ```

# ### Pregunta de práctica
# El mecanismo por el cual una clase obtiene atributos y métodos de otra se llama:
# - A) Encapsulamiento
# - B) Herencia
# - C) Recursividad
# - D) Compilación
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Herencia.
# 
# </details>

# ## 12.8 · Recursividad
# 
# ### Explicado fácil
# La recursividad es una función que se llama a sí misma con un problema más pequeño, como las muñecas rusas: abres una y dentro hay otra igual pero más pequeña, hasta llegar a la última, que es el caso base donde te detienes.
# 
# ### Explicación completa
# Una función recursiva se llama a sí misma. Necesita un caso base (donde se detiene) y un caso recursivo que se acerque al caso base.
# 
# ### Sintaxis clave
# 
# ```
# factorial(n) = 1 si n ≤ 1; n·factorial(n − 1) en otro caso
# ```
# 


def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)
fact(5)  # 120


# ### Pregunta de práctica
# ¿Qué pasa si una función recursiva no tiene caso base?
# - A) Devuelve 0
# - B) Se ejecuta infinitamente hasta desbordar la pila
# - C) Se vuelve iterativa
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. RecursionError: stack overflow.
# 
# </details>

# ## 12.9 · Complejidad algorítmica y notación Big O
# 
# ### Explicado fácil
# Big O mide cuánto más tarda un programa cuando los datos crecen. Buscar un nombre leyendo toda la lista es O(n): el doble de nombres, el doble de tiempo. Buscar en un diccionario de papel abriendo por la mitad es O(log n): aunque haya un millón de palabras, en unos 20 pasos llegas.
# 
# ### Explicación completa
# Big O describe cómo crece el tiempo de un algoritmo según el tamaño de la entrada n. O(1) constante, O(log n) logarítmico (búsqueda binaria), O(n) lineal, O(n log n) (buenos ordenamientos), O(n²) cuadrático (bucles anidados), O(2ⁿ) exponencial.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle O(1) < O(\log n) < O(n) < O(n \log n) < O(n^{2}) < O(2^{n})$$
# 

# ### Ejemplo
# 
# ```
# Buscar en una lista sin orden: O(n). Búsqueda binaria en lista ordenada: O(log n); en 1 millón de datos, unos 20 pasos.
# ```

# ### Pregunta de práctica
# Dos bucles for anidados que recorren n elementos cada uno tienen complejidad:
# - A) O(n)
# - B) O(2n)
# - C) O(n²)
# - D) O(log n)
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. n·n = n².
# 
# </details>

# ## 12.10 · Estructuras de datos
# 
# ### Explicado fácil
# Una pila es como una torre de platos: sacas el último que pusiste. Una cola es como la fila del banco: atienden al primero que llegó. Un árbol es como las carpetas de tu computadora. Cada estructura sirve para un tipo de problema.
# 
# ### Explicación completa
# Pila (stack): LIFO, el último en entrar es el primero en salir (deshacer en un editor). Cola (queue): FIFO (fila de impresión). Lista enlazada: nodos que apuntan al siguiente. Árbol: jerarquía (carpetas); árbol binario de búsqueda. Grafo: redes. Tabla hash: búsqueda en O(1).
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Pila:}\ \frac{\text{push}}{\text{pop}}$$
# 
# $$\displaystyle \text{Cola:}\ \frac{\text{enqueue}}{\text{dequeue}}$$
# 

# ### Ejemplo
# 
# ```
# El botón «atrás» del navegador usa una pila de páginas visitadas.
# ```

# ### Pregunta de práctica
# ¿Qué estructura sigue el principio FIFO?
# - A) Pila
# - B) Cola
# - C) Árbol
# - D) Conjunto
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. First In, First Out.
# 
# </details>

# ## 12.11 · Búsqueda y ordenamiento
# 
# ### Explicado fácil
# Buscar en una lista ordenada es como el juego «adivina el número»: preguntas por el del medio y descartas la mitad cada vez. Ordenar es como acomodar cartas en la mano; hay métodos lentos (comparar todas con todas) y métodos inteligentes (dividir en montones y luego unir).
# 
# ### Explicación completa
# Búsqueda lineal O(n); binaria O(log n) sobre datos ordenados. Ordenamientos: burbuja O(n²), selección O(n²), inserción O(n²), merge sort O(n log n), quicksort O(n log n) en promedio.
# 
# ### Fórmulas y reglas
# 
# - Búsqueda binaria: compara con el centro y descarta la mitad
# 

# ### Ejemplo
# 
# ```
# Buscar 7 en [1, 3, 5, 7, 9, 11]: centro 5 → derecha [7, 9, 11]; centro 9 → izquierda [7] ✓.
# ```

# ### Pregunta de práctica
# ¿Qué requisito necesita la búsqueda binaria?
# - A) Lista con números positivos
# - B) Lista ordenada
# - C) Lista pequeña
# - D) Lista con duplicados
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Solo funciona sobre datos ordenados.
# 
# </details>

# ## 12.12 · Git, GitHub y control de versiones
# 
# ### Explicado fácil
# Git es como la función «guardar versión» de un videojuego: cada commit es un punto al que puedes volver si algo sale mal. Las ramas permiten probar cosas nuevas sin dañar lo que funciona. GitHub guarda todo en la nube para trabajar en equipo.
# 
# ### Explicación completa
# Git guarda el historial de cambios del código. Comandos: git init, git add, git commit -m "mensaje", git status, git log, git branch, git checkout/switch, git merge, git push, git pull. GitHub aloja repositorios en la nube y permite colaborar con pull requests.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Flujo:}\ \text{editar } \to \text{git add } \to \text{git commit } \to \text{git push}$$
# 

# ### Ejemplo
# 
# ```
# git switch -c nueva-funcion crea una rama para trabajar sin afectar main.
# ```

# ### Pregunta de práctica
# ¿Qué comando guarda una instantánea de los cambios preparados en el historial?
# - A) git add
# - B) git commit
# - C) git push
# - D) git clone
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. commit registra los cambios en el repositorio local.
# 
# </details>

# ## 12.13 · Terminal, pruebas unitarias y depuración
# 
# ### Explicado fácil
# La terminal es hablar con la computadora escribiendo órdenes en vez de hacer clics. Las pruebas unitarias son controles de calidad automáticos: cada vez que cambias algo, verifican que todo siga funcionando. Depurar es ser detective de errores.
# 
# ### Explicación completa
# La terminal permite trabajar con comandos: ls/dir (listar), cd (cambiar carpeta), mkdir (crear carpeta), python archivo.py. Las pruebas unitarias verifican cada función automáticamente (pytest). Depurar es encontrar y corregir errores usando prints, breakpoints y leyendo el traceback.
# 
# ### Fórmulas y reglas
# 
# - def test_suma(): assert suma(2, 3) == 5
# 

# ### Ejemplo
# 
# ```
# pytest ejecuta todas las funciones que empiezan con test_ y avisa cuál falla.
# ```

# ### Pregunta de práctica
# Una prueba que verifica una sola función de forma aislada es una prueba:
# - A) De integración
# - B) Unitaria
# - C) De sistema
# - D) De aceptación
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Unitaria.
# 
# </details>

# # Bloque 13

# ## 13.1 · Ciclo de vida de un proyecto de datos
# 
# ### Explicado fácil
# Un proyecto de datos es como cocinar un plato para un cliente: primero entiendes qué quiere (la pregunta), consigues los ingredientes (datos), los lavas y cortas (limpieza), pruebas sabores (exploración), cocinas (análisis) y presentas bonito el plato (visualización).
# 
# ### Explicación completa
# 1) Definir la pregunta de negocio. 2) Recolectar datos. 3) Limpiar y transformar. 4) Explorar (EDA). 5) Modelar o analizar. 6) Visualizar y comunicar. 7) Tomar decisiones y monitorear. Gran parte del tiempo se va en limpiar datos.
# 

# ### Ejemplo
# 
# ```
# Pregunta: «¿Por qué bajaron las ventas en marzo?» → datos de ventas, clientes y campañas → limpieza → análisis por región → dashboard → acción.
# ```

# ### Pregunta de práctica
# ¿Cuál es el primer paso de un proyecto de datos?
# - A) Entrenar un modelo
# - B) Definir la pregunta de negocio
# - C) Hacer un dashboard
# - D) Instalar Python
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Sin una pregunta clara, el análisis no tiene rumbo.
# 
# </details>

# ## 13.2 · Tipos y calidad de los datos
# 
# ### Explicado fácil
# Datos estructurados son como una tabla ordenada (Excel); no estructurados, como fotos, audios o textos libres. Datos de calidad son como ingredientes frescos: completos, sin repetidos, correctos y actuales. Con ingredientes malos, ni el mejor chef hace un buen plato.
# 
# ### Explicación completa
# Estructurados (tablas), semiestructurados (JSON) y no estructurados (texto, imágenes). Dimensiones de calidad: exactitud, completitud (sin vacíos), consistencia, unicidad (sin duplicados), validez (formato correcto) y actualidad.
# 

# ### Ejemplo
# 
# ```
# Una columna «edad» con valores 250 o −3 tiene problemas de validez; un cliente repetido tres veces, de unicidad.
# ```

# ### Pregunta de práctica
# Un archivo JSON es un dato:
# - A) Estructurado
# - B) Semiestructurado
# - C) No estructurado
# - D) Binario puro
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tiene estructura flexible con claves.
# 
# </details>

# ## 13.3 · Limpieza y transformación de datos
# 
# ### Explicado fácil
# Los datos reales llegan sucios: nombres escritos de varias formas, celdas vacías, edades de 300 años. Limpiar es lavar las frutas antes de hacer la ensalada: quitar duplicados, corregir formatos, decidir qué hacer con los vacíos y detectar valores raros.
# 
# ### Explicación completa
# Tareas típicas: eliminar duplicados, tratar valores faltantes (eliminar, imputar con media/mediana), corregir formatos (fechas, mayúsculas), detectar atípicos, crear columnas nuevas, unir tablas y cambiar la estructura (pivotar).
# 
# ### Sintaxis clave
# 
# ```
# Atípico por IQR: x < Q1 − 1,5·RIC o x > Q3 + 1,5·RIC
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# df.drop_duplicates(); df["edad"].fillna(df["edad"].median())
# ```

# ### Pregunta de práctica
# Para imputar valores faltantes en una variable con muchos atípicos, es mejor usar:
# - A) La media
# - B) La mediana
# - C) El máximo
# - D) Cero
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La mediana no se ve afectada por extremos.
# 
# </details>

# ## 13.4 · Excel: fórmulas, tablas dinámicas y Power Query
# 
# ### Explicado fácil
# Excel es la navaja suiza de los datos. Las fórmulas calculan solas; BUSCARX encuentra información en otra tabla como buscar un nombre en la lista de contactos; la tabla dinámica resume miles de filas arrastrando campos, como pedir «ventas por mes y por ciudad» en segundos.
# 
# ### Explicación completa
# Funciones clave: SUMA, PROMEDIO, CONTAR.SI, SUMAR.SI.CONJUNTO, SI, BUSCARX (o BUSCARV), INDICE+COINCIDIR. Tablas dinámicas: resumen datos arrastrando campos. Power Query: importa y limpia datos de forma repetible.
# 
# ### Sintaxis clave
# 
# ```
# =SUMAR.SI(rango_criterio; criterio; rango_suma)
# =BUSCARX(valor; matriz_busqueda; matriz_resultado)
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# =SI(B2>=7;"Aprobado";"Reprobado")
# ```

# ### Pregunta de práctica
# ¿Qué herramienta de Excel resume miles de filas por categoría arrastrando campos?
# - A) Formato condicional
# - B) Tabla dinámica
# - C) Validación de datos
# - D) Buscar objetivo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tabla dinámica.
# 
# </details>

# ## 13.5 · SQL básico: SELECT, WHERE, GROUP BY, HAVING, ORDER BY
# 
# ### Explicado fácil
# SQL es el idioma para pedirle datos a una base de datos, casi como hablar en inglés: SELECT (dame) estas columnas FROM (de) esta tabla WHERE (donde) se cumpla esto. GROUP BY agrupa, como juntar todas las ventas de cada ciudad para sumarlas.
# 
# ### Explicación completa
# SQL consulta bases de datos relacionales. Orden de escritura: SELECT columnas FROM tabla WHERE filtro GROUP BY grupo HAVING filtro_de_grupo ORDER BY orden LIMIT n. WHERE filtra filas antes de agrupar; HAVING filtra grupos después.
# 
# ### Sintaxis clave
# 
# ```
# Funciones de agregación: COUNT, SUM, AVG, MIN, MAX
# ```
# 


ejecutar("sql", r'''SELECT ciudad, SUM(total) AS ventas
FROM pedidos
WHERE anio = 2026
GROUP BY ciudad
HAVING SUM(total) > 10000
ORDER BY ventas DESC;
''')


# ### Pregunta de práctica
# Para filtrar grupos según el resultado de COUNT(*), se usa:
# - A) WHERE
# - B) HAVING
# - C) ORDER BY
# - D) LIMIT
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. HAVING filtra después de agrupar.
# 
# </details>

# ## 13.6 · JOIN, subconsultas, CTE y funciones de ventana
# 
# ### Explicado fácil
# JOIN une dos tablas por algo en común, como juntar la lista de clientes con la de pedidos usando el número de cliente. LEFT JOIN conserva todos los clientes aunque no hayan comprado. Las funciones de ventana calculan cosas como «el puesto de cada vendedor» sin perder el detalle.
# 
# ### Explicación completa
# INNER JOIN: solo coincidencias. LEFT JOIN: todo de la izquierda y lo que coincida de la derecha. Subconsulta: una consulta dentro de otra. CTE (WITH): consulta temporal con nombre, más legible. Funciones de ventana: calculan sin agrupar filas (ROW_NUMBER, RANK, SUM OVER).
# 
# ### Sintaxis clave
# 
# ```
# SUM(x) OVER (PARTITION BY grupo ORDER BY fecha)
# ```
# 


ejecutar("sql", r'''SELECT c.nombre, p.total FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id;
''')


# ### Pregunta de práctica
# ¿Qué JOIN devuelve todos los clientes aunque no tengan pedidos?
# - A) INNER JOIN
# - B) LEFT JOIN (clientes a la izquierda)
# - C) CROSS JOIN
# - D) No es posible
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. LEFT JOIN conserva todas las filas de la tabla izquierda.
# 
# </details>

# ## 13.7 · Bases de datos relacionales
# 
# ### Explicado fácil
# Una base de datos relacional son varias tablas conectadas, como fichas de una biblioteca: una de libros, otra de socios y otra de préstamos. La clave primaria es como la cédula de cada fila; la foránea es la referencia a otra tabla.
# 
# ### Explicación completa
# Organizan datos en tablas relacionadas. Clave primaria (PK): identifica cada fila de forma única. Clave foránea (FK): referencia la PK de otra tabla. Relaciones: 1 a 1, 1 a muchos, muchos a muchos (con tabla intermedia).
# 

# ### Ejemplo
# 
# ```
# Tabla clientes (id PK) y pedidos (id PK, cliente_id FK): un cliente tiene muchos pedidos.
# ```

# ### Pregunta de práctica
# La columna que identifica de forma única cada fila de una tabla es la:
# - A) Clave foránea
# - B) Clave primaria
# - C) Índice secundario
# - D) Vista
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Primary key.
# 
# </details>

# ## 13.8 · Python para datos: NumPy y pandas
# 
# ### Explicado fácil
# pandas es como un Excel que se controla con código y que no se cuelga con un millón de filas. Lees un archivo, filtras, agrupas y calculas con pocas líneas, y puedes repetir el proceso todos los días con un clic.
# 
# ### Explicación completa
# NumPy trabaja con arreglos numéricos rápidos. pandas maneja tablas (DataFrame) con filas y columnas: leer CSV/Excel, filtrar, agrupar, unir.
# 
# ### Sintaxis clave
# 
# ```
# pd.read_csv()
# df.head()
# df.describe()
# df[df.col > 5]
# df.groupby("col").agg(...)
# pd.merge(a, b, on="id")
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# import pandas as pd
# df = pd.read_csv("ventas.csv")
# df.groupby("region")["total"].sum().sort_values(ascending=False)
# ```

# ### Pregunta de práctica
# ¿Qué método de pandas muestra media, desviación, mínimo y cuartiles de las columnas numéricas?
# - A) df.info()
# - B) df.describe()
# - C) df.head()
# - D) df.shape
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. describe() da el resumen estadístico.
# 
# </details>

# ## 13.9 · Visualización con Matplotlib y Seaborn
# 
# ### Explicado fácil
# Elegir un gráfico es elegir la herramienta para el mensaje: barras para comparar, líneas para ver cómo algo cambia en el tiempo, histograma para ver cómo se reparten los datos, dispersión para ver si dos cosas se relacionan. Un buen gráfico se entiende en 5 segundos.
# 
# ### Explicación completa
# Elige el gráfico según la pregunta: comparar categorías → barras; evolución en el tiempo → líneas; distribución → histograma o boxplot; relación entre dos variables → dispersión; composición → barras apiladas (evita el pastel con muchas categorías).
# 
# ### Sintaxis clave
# 
# ```
# plt.plot()
# plt.bar()
# plt.hist()
# plt.scatter()
# sns.boxplot()
# sns.heatmap()
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# import seaborn as sns
# sns.scatterplot(data=df, x="horas", y="nota")
# ```

# ### Pregunta de práctica
# Para mostrar cómo evolucionan las ventas mes a mes, el mejor gráfico es:
# - A) Circular
# - B) De líneas
# - C) Histograma
# - D) Mapa de calor
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Las líneas muestran tendencias temporales.
# 
# </details>

# ## 13.10 · Análisis exploratorio de datos (EDA)
# 
# ### Explicado fácil
# Explorar los datos es como revisar una casa antes de comprarla: miras cada cuarto, buscas grietas (errores), cuentas ventanas (estadísticas) y ves cómo se conectan los espacios (correlaciones). Así evitas sorpresas más adelante.
# 
# ### Explicación completa
# Explorar antes de modelar: tamaño y tipos de datos, valores faltantes, estadísticas descriptivas, distribuciones, atípicos, correlaciones entre variables y patrones por grupos.
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Checklist: df.shape, df.info(), df.isna().sum(), df.describe(), histogramas, df.corr(), boxplots por categoría.
# ```

# ### Pregunta de práctica
# Un mapa de calor de la matriz de correlación sirve para:
# - A) Ver valores faltantes
# - B) Ver relaciones lineales entre variables
# - C) Ordenar datos
# - D) Eliminar duplicados
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Muestra r entre cada par de variables.
# 
# </details>

# ## 13.11 · KPIs, métricas y objetivos
# 
# ### Explicado fácil
# Un KPI es el tablero de un auto: unos pocos indicadores que te dicen si vas bien (velocidad, gasolina, temperatura). En un negocio: ventas, clientes nuevos, conversión. Deben medirse siempre igual y estar ligados a un objetivo.
# 
# ### Explicación completa
# Un KPI es un indicador clave que mide el avance hacia un objetivo. Debe ser SMART: específico, medible, alcanzable, relevante y con tiempo. Ejemplos: ingresos, margen, tasa de conversión, ticket promedio, costo de adquisición (CAC), valor de vida del cliente (LTV), tasa de abandono (churn).
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Conversión } = \frac{\text{compras}}{\text{visitas}}$$
# 
# $$\displaystyle \text{Ticket promedio } = \frac{\text{ventas}}{n.º} \text{de pedidos}$$
# 
# $$\displaystyle \text{Churn } = \frac{\text{clientes perdidos}}{\text{clientes al inicio}}$$
# 

# ### Ejemplo
# 
# ```
# 1000 visitas y 25 compras: conversión 2,5%.
# ```

# ### Pregunta de práctica
# Si se vendieron \$50 000 en 1000 pedidos, el ticket promedio es:
# - A) \$5
# - B) \$50
# - C) \$500
# - D) \$50 000
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 50 000/1000 = \$50.
# 
# </details>

# ## 13.12 · Power BI, modelo de datos y DAX
# 
# ### Explicado fácil
# Power BI conecta tus datos, los limpia y crea tableros interactivos que se actualizan solos. DAX es su calculadora: una medida como «Ventas totales» se recalcula automáticamente cuando filtras por mes o por ciudad.
# 
# ### Explicación completa
# Power BI conecta fuentes, transforma con Power Query, crea un modelo de datos con relaciones y construye dashboards interactivos. DAX es su lenguaje de fórmulas: columnas calculadas (fila a fila) y medidas (se calculan según los filtros).
# 
# ### Fórmulas y reglas
# 
# - Ventas Totales = SUM(Ventas[Monto])
# - Ventas LY = CALCULATE([Ventas Totales], SAMEPERIODLASTYEAR(Fecha[Fecha]))
# 

# ### Ejemplo
# 
# ```
# Una medida Margen % = DIVIDE([Utilidad], [Ventas Totales]) se recalcula al filtrar por región o mes.
# ```

# ### Pregunta de práctica
# En DAX, la función que modifica el contexto de filtro de un cálculo es:
# - A) SUM
# - B) CALCULATE
# - C) RELATED
# - D) FORMAT
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. CALCULATE es la función más importante de DAX.
# 
# </details>

# ## 13.13 · Modelado dimensional: esquema estrella
# 
# ### Explicado fácil
# El esquema estrella organiza los datos como una estrella: en el centro, la tabla de hechos con lo que se mide (ventas); en las puntas, las tablas que dan contexto (cuándo, qué producto, qué cliente, qué tienda).
# 
# ### Explicación completa
# En un data warehouse, la tabla de hechos guarda eventos medibles (ventas, cantidades) y las tablas de dimensiones dan contexto (fecha, producto, cliente, tienda). El esquema estrella pone la tabla de hechos al centro rodeada de dimensiones.
# 

# ### Ejemplo
# 
# ```
# Hecho Ventas (fecha_id, producto_id, cliente_id, cantidad, monto) + dimensiones Fecha, Producto, Cliente.
# ```

# ### Pregunta de práctica
# En un esquema estrella, la tabla que contiene los montos de venta es la tabla de:
# - A) Dimensiones
# - B) Hechos
# - C) Catálogos
# - D) Logs
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los hechos guardan las medidas numéricas.
# 
# </details>

# ## 13.14 · Dashboards y storytelling con datos
# 
# ### Explicado fácil
# Un dashboard es la vitrina: lo más importante arriba y grande. El storytelling es contar la historia de los datos: qué pasó, por qué importa y qué hacer. Un título como «Las ventas cayeron 12% en la Costa» comunica más que «Ventas por región».
# 
# ### Explicación completa
# Un buen dashboard responde preguntas concretas: KPIs principales arriba, tendencias en el medio, detalle abajo. Storytelling: contexto → hallazgo → impacto → recomendación. Usa títulos que digan la conclusión («Las ventas cayeron 12% en la Costa») y resalta solo lo importante.
# 

# ### Ejemplo
# 
# ```
# En vez de «Ventas por mes», titula «Ventas récord en diciembre gracias a la campaña navideña».
# ```

# ### Pregunta de práctica
# Un título efectivo para un gráfico debe:
# - A) Ser solo el nombre de la variable
# - B) Decir la conclusión principal
# - C) Tener muchos colores
# - D) Ser lo más largo posible
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El lector entiende el mensaje al instante.
# 
# </details>

# ## 13.15 · Segmentación, cohortes, embudos y retención
# 
# ### Explicado fácil
# Segmentar es agrupar clientes parecidos, como ordenar frutas por tipo. Un embudo muestra cuántos pasan cada etapa: de 100 que entran a la tienda, 30 toman algo y 10 compran. Las cohortes siguen a grupos que empezaron juntos para ver cuántos siguen meses después.
# 
# ### Explicación completa
# Segmentación: agrupar clientes parecidos (RFM: recencia, frecuencia, monto). Cohortes: seguir a grupos que empezaron en el mismo período. Embudo: cuántos pasan de cada etapa a la siguiente (visita → carrito → compra). Retención: porcentaje que sigue activo con el tiempo.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Tasa de paso } = \text{usuarios etapa } n + 1 / \text{usuarios etapa } n$$
# 

# ### Ejemplo
# 
# ```
# Embudo: 10 000 visitas → 2000 carrito → 500 compras. Paso carrito→compra: 25%.
# ```

# ### Pregunta de práctica
# En un embudo con 800 usuarios en el carrito y 200 compras, la conversión de esa etapa es:
# - A) 4%
# - B) 25%
# - C) 40%
# - D) 75%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 200/800 = 25%.
# 
# </details>

# ## 13.16 · Automatización de informes y ética de datos
# 
# ### Explicado fácil
# Automatizar es que el reporte se haga solo cada mañana, como una cafetera programada. La ética de datos es tratar la información de las personas como te gustaría que trataran la tuya: con permiso, seguridad y sin discriminar.
# 
# ### Explicación completa
# Automatiza la actualización (Power BI programado, scripts de Python, Power Query) para no repetir trabajo manual. Ética: privacidad (proteger datos personales), consentimiento, anonimización, evitar sesgos y cumplir la ley. En Ecuador rige la Ley Orgánica de Protección de Datos Personales (2021).
# 

# ### Ejemplo
# 
# ```
# Antes de compartir un dataset, elimina nombres, cédulas y teléfonos o reemplázalos por identificadores.
# ```

# ### Pregunta de práctica
# Reemplazar nombres y cédulas por códigos para proteger la identidad se llama:
# - A) Normalización
# - B) Anonimización/seudonimización
# - C) Indexación
# - D) Escalado
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Protege la privacidad de las personas.
# 
# </details>

# # Bloque 14

# ## 14.1 · Arquitectura de sistemas de datos
# 
# ### Explicado fácil
# La ingeniería de datos es la plomería de una ciudad: los datos son el agua y el ingeniero construye las tuberías que la llevan limpia y a tiempo desde las fuentes (apps, ventas) hasta las casas (reportes, modelos de IA).
# 
# ### Explicación completa
# Flujo típico: fuentes (apps, APIs, archivos) → ingesta → almacenamiento (lake/warehouse) → transformación → consumo (BI, ML, apps). El ingeniero de datos construye y mantiene estas tuberías para que los datos lleguen limpios, a tiempo y seguros.
# 

# ### Ejemplo
# 
# ```
# Ventas de la tienda online (PostgreSQL) + pagos (API) → pipeline diario → BigQuery → Power BI.
# ```

# ### Pregunta de práctica
# ¿Cuál es la responsabilidad principal de un ingeniero de datos?
# - A) Diseñar logos
# - B) Construir pipelines confiables que muevan y transformen datos
# - C) Solo hacer gráficos
# - D) Vender productos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Infraestructura de datos.
# 
# </details>

# ## 14.2 · Diseño y normalización de bases de datos
# 
# ### Explicado fácil
# Normalizar es ordenar la información para no repetirla: en vez de escribir la dirección del cliente en cada pedido, la guardas una vez en la tabla de clientes. Si se muda, la cambias en un solo lugar.
# 
# ### Explicación completa
# Normalizar elimina redundancias. 1FN: valores atómicos (una celda, un valor). 2FN: 1FN + cada atributo depende de toda la clave. 3FN: 2FN + sin dependencias transitivas (un atributo no clave no depende de otro no clave). Para análisis a veces se desnormaliza por velocidad.
# 

# ### Ejemplo
# 
# ```
# Tabla pedidos con «ciudad_cliente» repetida en cada pedido: mueve la ciudad a la tabla clientes (3FN).
# ```

# ### Pregunta de práctica
# Una celda con «rojo, azul, verde» viola la:
# - A) 1FN
# - B) 2FN
# - C) 3FN
# - D) Ninguna
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. No es un valor atómico.
# 
# </details>

# ## 14.3 · SQL avanzado, índices y transacciones
# 
# ### Explicado fácil
# Un índice es como el índice de un libro: encuentras la página sin leer todo. Una transacción es un «todo o nada»: en una transferencia bancaria, o se descuenta de una cuenta y se suma en la otra, o no pasa nada. Nunca a medias.
# 
# ### Explicación completa
# Un índice acelera búsquedas (como el índice de un libro) pero hace más lentas las escrituras. Una transacción agrupa operaciones con propiedades ACID: Atomicidad (todo o nada), Consistencia, Aislamiento y Durabilidad. EXPLAIN muestra cómo ejecuta la consulta el motor.
# 
# ### Fórmulas y reglas
# 
# - BEGIN; ... COMMIT; / ROLLBACK;
# - CREATE INDEX idx ON tabla(col);
# 

# ### Ejemplo
# 
# ```
# Transferencia bancaria: restar de una cuenta y sumar a otra en una transacción; si falla una parte, se revierte todo.
# ```

# ### Pregunta de práctica
# La propiedad ACID que garantiza 'todo o nada' es la:
# - A) Consistencia
# - B) Atomicidad
# - C) Durabilidad
# - D) Aislamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Atomicidad.
# 
# </details>

# ## 14.4 · Bases de datos NoSQL
# 
# ### Explicado fácil
# Las bases NoSQL son para datos que no caben bien en tablas: un carrito de compras con productos variables, millones de lecturas por segundo o redes de relaciones. Hay de documentos, de clave-valor, de columnas y de grafos.
# 
# ### Explicación completa
# Alternativas a las relacionales para datos flexibles o enormes. Documentos (MongoDB, JSON), clave-valor (Redis, caché), columnares (Cassandra), grafos (Neo4j, relaciones). Teorema CAP: un sistema distribuido no puede garantizar a la vez consistencia, disponibilidad y tolerancia a particiones.
# 

# ### Ejemplo
# 
# ```
# Un carrito de compras con productos variables cabe bien en un documento MongoDB.
# ```

# ### Pregunta de práctica
# ¿Qué tipo de base de datos es ideal para modelar una red social de amigos?
# - A) Clave-valor
# - B) De grafos
# - C) Hoja de cálculo
# - D) Columnar
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Las relaciones son el centro del problema.
# 
# </details>

# ## 14.5 · ETL, ELT y pipelines
# 
# ### Explicado fácil
# ETL es como una cocina de restaurante: Extraer (traer los ingredientes del mercado), Transformar (lavar, cortar, cocinar) y Cargar (servir en la mesa). Un pipeline es la línea de producción que hace esto automáticamente todos los días.
# 
# ### Explicación completa
# ETL: Extraer → Transformar → Cargar (transforma antes de guardar). ELT: Extraer → Cargar → Transformar dentro del warehouse (común en la nube, con dbt). Un pipeline encadena estas etapas y se programa para correr automáticamente.
# 

# ### Ejemplo
# 
# ```
# Cada noche: extraer pedidos de la base de la tienda, limpiar y agregar por día, cargar al warehouse.
# ```

# ### Pregunta de práctica
# En ELT, la transformación ocurre:
# - A) Antes de extraer
# - B) Antes de cargar
# - C) Dentro del destino después de cargar
# - D) Nunca
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se aprovecha la potencia del warehouse.
# 
# </details>

# ## 14.6 · Data warehouse, data lake y lakehouse
# 
# ### Explicado fácil
# El data lake es una despensa grande donde guardas todo tal como llega, barato. El data warehouse es el refrigerador organizado con todo listo para cocinar. El lakehouse combina ambos: la capacidad de la despensa con el orden del refrigerador.
# 
# ### Explicación completa
# Warehouse: datos estructurados y limpios para BI (BigQuery, Snowflake, Redshift). Lake: datos crudos de cualquier tipo, barato (S3, ADLS). Lakehouse: combina ambos con formatos abiertos (Delta Lake, Iceberg). Arquitectura medallón: bronce (crudo) → plata (limpio) → oro (listo para negocio).
# 

# ### Ejemplo
# 
# ```
# Logs de la app (crudos) van al lake; las tablas de ventas limpias, al warehouse.
# ```

# ### Pregunta de práctica
# Almacenar grandes volúmenes de datos crudos de cualquier formato a bajo costo es propio de un:
# - A) Data warehouse
# - B) Data lake
# - C) Excel
# - D) Índice
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Data lake.
# 
# </details>

# ## 14.7 · Formatos de archivo y APIs REST
# 
# ### Explicado fácil
# Los formatos son envases: CSV es una lista simple, JSON es una caja con cajitas adentro, Parquet es un envase al vacío comprimido y rápido. Una API es el mesero de un restaurante: le pides algo (GET) y te trae los datos de la cocina.
# 
# ### Explicación completa
# CSV: texto simple. JSON: anidado, usado en APIs. Parquet: columnar y comprimido, muy rápido para análisis. Avro: por filas con esquema, bueno para streaming. Una API REST expone datos por HTTP: GET (leer), POST (crear), PUT/PATCH (actualizar), DELETE (borrar); responde con códigos (200 OK, 404 no encontrado, 500 error del servidor).
# 
# ### Fórmulas y reglas
# 
# - requests.get(url).json()
# 

# ### Ejemplo
# 
# ```
# GET https://api.tienda.com/productos?categoria=libros devuelve una lista en JSON.
# ```

# ### Pregunta de práctica
# ¿Qué formato es columnar y comprimido, ideal para consultas analíticas?
# - A) CSV
# - B) JSON
# - C) Parquet
# - D) TXT
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Parquet.
# 
# </details>

# ## 14.8 · Web scraping responsable
# 
# ### Explicado fácil
# El web scraping es copiar datos de páginas web con un programa. Hazlo con educación: revisa las reglas del sitio (robots.txt), no lo satures con miles de pedidos por segundo y no recojas datos personales. Si hay una API oficial, úsala.
# 
# ### Explicación completa
# Extraer datos de páginas web con requests + BeautifulSoup o Playwright. Responsable: revisar los términos de uso y robots.txt, no saturar el servidor (pausas), no extraer datos personales y preferir una API oficial si existe.
# 

# ### Ejemplo
# 
# ```
# Antes de hacer scraping de un sitio de noticias, revisa sitio.com/robots.txt.
# ```

# ### Pregunta de práctica
# Antes de hacer scraping, lo primero que conviene revisar es:
# - A) El color del sitio
# - B) robots.txt y los términos de uso
# - C) La velocidad de tu internet
# - D) El número de imágenes
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Respeta las reglas del sitio.
# 
# </details>

# ## 14.9 · Procesamiento por lotes, streaming y Spark
# 
# ### Explicado fácil
# Por lotes es lavar la ropa una vez por semana; en streaming, lavar cada prenda apenas se ensucia. Spark reparte un trabajo enorme entre muchas computadoras, como dividir la cosecha de un campo grande entre muchos trabajadores.
# 
# ### Explicación completa
# Lotes (batch): procesa bloques de datos cada cierto tiempo (cada noche). Streaming: procesa eventos en tiempo real (Kafka, Spark Streaming). Apache Spark distribuye el procesamiento en muchas máquinas para manejar terabytes.
# 

# ### Ejemplo
# 
# ```
# Detección de fraude con tarjeta: streaming (segundos). Reporte mensual de ventas: batch.
# ```

# ### Pregunta de práctica
# Para detectar fraudes con tarjeta en segundos se necesita procesamiento:
# - A) Por lotes mensual
# - B) En streaming
# - C) Manual
# - D) En Excel
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Tiempo real.
# 
# </details>

# ## 14.10 · Orquestación con Airflow
# 
# ### Explicado fácil
# Airflow es el director de orquesta: decide qué tarea va primero, espera a que termine, sigue con la siguiente y avisa si algo falla. Cada tarea es un músico que debe entrar en el momento justo.
# 
# ### Explicación completa
# Un orquestador programa y vigila pipelines con dependencias. En Airflow se define un DAG (grafo acíclico dirigido) de tareas: extraer → transformar → cargar → notificar. Si una falla, reintenta y alerta.
# 

# ### Ejemplo
# 
# ```
# DAG diario a las 2:00: extraer_api >> limpiar >> cargar_warehouse >> enviar_reporte
# ```

# ### Pregunta de práctica
# En Airflow, un flujo de tareas con dependencias se define como un:
# - A) Notebook
# - B) DAG
# - C) Dashboard
# - D) Commit
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Directed Acyclic Graph.
# 
# </details>

# ## 14.11 · Nube, Docker y CI/CD
# 
# ### Explicado fácil
# La nube es alquilar computadoras en vez de comprarlas. Docker empaqueta tu programa en un contenedor con todo lo que necesita, como una lonchera con la comida, los cubiertos y la servilleta: funciona igual en cualquier lugar. CI/CD prueba y publica automáticamente cada cambio.
# 
# ### Explicación completa
# La nube (AWS, Azure, Google Cloud) ofrece almacenamiento, cómputo y servicios de datos bajo demanda. Docker empaqueta una aplicación con todo lo que necesita en un contenedor que corre igual en cualquier máquina. CI/CD automatiza pruebas y despliegues en cada cambio de código.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Dockerfile } \to \text{docker build } \to \text{docker run}$$
# 

# ### Ejemplo
# 
# ```
# FROM python:3.12
# COPY . /app
# RUN pip install -r requirements.txt
# CMD ["python", "pipeline.py"]
# ```

# ### Pregunta de práctica
# ¿Qué problema resuelve Docker?
# - A) Diseñar bases de datos
# - B) «En mi máquina sí funciona»: el entorno es el mismo en todas partes
# - C) Crear gráficos
# - D) Escribir SQL
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Contenedores reproducibles.
# 
# </details>

# ## 14.12 · Calidad, observabilidad, gobierno y DataOps
# 
# ### Explicado fácil
# Calidad es revisar que los datos estén bien antes de usarlos, como un control sanitario. Observabilidad es tener alarmas si algo falla. Gobierno es decidir quién puede ver qué. El linaje es saber de dónde viene cada dato, como la trazabilidad de un alimento.
# 
# ### Explicación completa
# Calidad: validar datos automáticamente (Great Expectations, tests de dbt: no nulos, únicos, rangos). Observabilidad: monitorear frescura, volumen y esquema. Gobierno: quién puede ver qué (permisos), catálogo y linaje (de dónde viene cada dato). DataOps aplica prácticas de DevOps a los datos. Optimizar costos: particionar, comprimir y consultar solo las columnas necesarias.
# 

# ### Ejemplo
# 
# ```
# Un test que falla si la tabla de ventas de hoy tiene 0 filas evita mostrar un dashboard vacío al gerente.
# ```

# ### Pregunta de práctica
# Saber de qué tablas de origen proviene un indicador del dashboard se llama:
# - A) Linaje de datos
# - B) Normalización
# - C) Indexación
# - D) Scraping
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Data lineage.
# 
# </details>

# # Bloque 15

# ## 15.1 · Fundamentos de IA y tipos de aprendizaje
# 
# ### Explicado fácil
# La inteligencia artificial es enseñar a una máquina con ejemplos en vez de reglas. Supervisado: le muestras fotos de manzanas y peras con su nombre hasta que aprende a distinguirlas. No supervisado: le das fotos sin nombre y ella agrupa las parecidas. Por refuerzo: aprende jugando, con premios y castigos.
# 
# ### Explicación completa
# La IA hace que las máquinas realicen tareas que requieren inteligencia. Machine learning: aprende patrones de datos en vez de seguir reglas escritas a mano. Supervisado: con etiquetas (predecir precio, clasificar spam). No supervisado: sin etiquetas (agrupar clientes). Por refuerzo: aprende por prueba y error con recompensas (juegos, robots).
# 

# ### Ejemplo
# 
# ```
# Supervisado: miles de correos marcados «spam/no spam» → el modelo aprende a clasificar correos nuevos.
# ```

# ### Pregunta de práctica
# Agrupar clientes por comportamiento sin etiquetas previas es aprendizaje:
# - A) Supervisado
# - B) No supervisado
# - C) Por refuerzo
# - D) Manual
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. No hay variable objetivo.
# 
# </details>

# ## 15.2 · Preparación de datos y división train/validación/test
# 
# ### Explicado fácil
# Para saber si un estudiante aprendió de verdad, no le tomas el examen con las mismas preguntas que practicó. Igual con la IA: aprende con unos datos (entrenamiento) y la evalúas con otros que nunca vio (prueba). Si ve las respuestas antes, hace trampa sin querer.
# 
# ### Explicación completa
# Se separan los datos: entrenamiento (aprende), validación (ajusta hiperparámetros) y prueba (evaluación final, se toca una sola vez). Típico 70/15/15. Preprocesamiento: escalar variables numéricas, codificar categóricas (one-hot), tratar faltantes. Fuga de datos (data leakage): usar información del test al entrenar; infla las métricas.
# 
# ### Sintaxis clave
# 
# ```
# Estandarización: z = (x − μ)/σ
# Normalización min-max: (x − min)/(max − min)
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# from sklearn.model_selection import train_test_split
# X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
# ```

# ### Pregunta de práctica
# ¿Para qué sirve el conjunto de prueba (test)?
# - A) Para entrenar
# - B) Para estimar el rendimiento real con datos nunca vistos
# - C) Para limpiar datos
# - D) Para escalar variables
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Simula datos nuevos.
# 
# </details>

# ## 15.3 · Regresión lineal y logística
# 
# ### Explicado fácil
# La regresión lineal traza una recta para predecir números, como el precio de una casa según su tamaño. La logística predice probabilidades entre 0 y 1 para responder sí o no, como si un correo es spam.
# 
# ### Explicación completa
# Regresión lineal: predice un número (precio, ventas) con una combinación lineal de variables. Regresión logística: predice una probabilidad entre 0 y 1 para clasificar (¿comprará? sí/no) usando la función sigmoide.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Lineal:}\ ŷ = \beta _{0} + \beta _{1}x_{1} + ... + \beta _{n}x_{n}$$
# 
# $$\displaystyle \text{Sigmoide:}\ \sigma (z) = \frac{1}{1 + e^{- z}}$$
# 

# ### Ejemplo
# 
# ```
# Si σ(z) = 0,83 para un cliente, el modelo estima 83% de probabilidad de compra; con umbral 0,5 lo clasifica como «sí».
# ```

# ### Pregunta de práctica
# ¿Qué modelo usarías para predecir si un correo es spam o no?
# - A) Regresión lineal
# - B) Regresión logística
# - C) K-means
# - D) PCA
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es clasificación binaria.
# 
# </details>

# ## 15.4 · Árboles de decisión, Random Forest y Boosting
# 
# ### Explicado fácil
# Un árbol de decisión es el juego de las 20 preguntas: ¿es rojo?, ¿es redondo?… hasta adivinar. Random Forest pregunta a cientos de árboles y vota, como pedir la opinión de muchas personas. Boosting entrena árboles en fila, cada uno corrigiendo los errores del anterior.
# 
# ### Explicación completa
# Un árbol hace preguntas sucesivas (¿ingreso > 1000?) hasta llegar a una predicción; es fácil de interpretar pero se sobreajusta. Random Forest promedia muchos árboles entrenados con muestras distintas (bagging). Gradient Boosting (XGBoost, LightGBM) entrena árboles en secuencia, cada uno corrigiendo los errores del anterior; suele ganar en datos tabulares.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Gini } = 1 - \sum p_{i}^{2}$$
# 
# $$\displaystyle \text{Ganancia de información } = H(\text{padre}) - \sum (\frac{n_{i}}{n}) \cdot H(\text{hijo}_{i})$$
# 

# ### Ejemplo
# 
# ```
# Árbol para préstamo: ¿ingresos > $1000? → ¿deudas < 30%? → aprobar.
# ```

# ### Pregunta de práctica
# La técnica que combina muchos árboles entrenados en secuencia corrigiendo errores es:
# - A) Random Forest
# - B) Gradient Boosting
# - C) KNN
# - D) PCA
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Boosting entrena secuencialmente.
# 
# </details>

# ## 15.5 · KNN y máquinas de soporte vectorial
# 
# ### Explicado fácil
# KNN clasifica mirando a los vecinos: «dime con quién andas y te diré quién eres». Si tus 5 vecinos más cercanos son manzanas, probablemente eres una manzana. SVM dibuja la línea que separa dos grupos dejando el mayor espacio posible entre ellos.
# 
# ### Explicación completa
# KNN clasifica un punto según la mayoría de sus k vecinos más cercanos; requiere escalar los datos. SVM busca la frontera (hiperplano) con el mayor margen entre clases; con kernels separa datos no lineales.
# 
# ### Fórmulas y reglas
# 
# - Distancia euclidiana d = √Σ(xᵢ − yᵢ)²
# 

# ### Ejemplo
# 
# ```
# Con k = 3, si 2 de los 3 vecinos son «gato», el punto nuevo se clasifica como «gato».
# ```

# ### Pregunta de práctica
# ¿Por qué hay que escalar las variables antes de usar KNN?
# - A) Porque es más bonito
# - B) Porque las distancias se dominan por las variables con valores grandes
# - C) No hace falta
# - D) Para tener más filas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Ingresos en miles ahogarían a la edad en decenas.
# 
# </details>

# ## 15.6 · Clustering y reducción de dimensionalidad (PCA)
# 
# ### Explicado fácil
# K-means agrupa sin que nadie le diga los grupos: pones k centros al azar, cada punto se va con el centro más cercano, el centro se mueve al medio de su grupo, y se repite. PCA resume muchas columnas en pocas, como describir una fruta solo con «tamaño» y «dulzor» en vez de 20 medidas.
# 
# ### Explicación completa
# K-means agrupa datos en k clusters: asigna cada punto al centroide más cercano y recalcula centroides hasta estabilizarse. El método del codo ayuda a elegir k. PCA reduce muchas variables a pocas componentes que conservan la mayor varianza posible (usa vectores propios).
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Inercia } = \sum \text{distancia}^{2} \text{de cada punto } a \text{su centroide}$$
# 

# ### Ejemplo
# 
# ```
# Segmentar 10 000 clientes en 4 grupos según compras y frecuencia para campañas distintas.
# ```

# ### Pregunta de práctica
# En K-means, el número k representa:
# - A) El número de variables
# - B) El número de clusters
# - C) El número de iteraciones
# - D) El número de vecinos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. k = cantidad de grupos.
# 
# </details>

# ## 15.7 · Métricas de evaluación
# 
# ### Explicado fácil
# Acertar el 99% puede ser engañoso: si solo 1 de cada 100 personas está enferma, un modelo que siempre dice «sano» acierta el 99% y no sirve para nada. Por eso se usan precisión (cuando digo enfermo, ¿acierto?) y recall (¿encuentro a todos los enfermos?).
# 
# ### Explicación completa
# Regresión: MAE, RMSE, R². Clasificación con la matriz de confusión: VP, VN, FP, FN. Accuracy engaña con clases desbalanceadas. Precisión: de los que predije positivos, cuántos lo eran. Recall: de los positivos reales, cuántos detecté. F1: media armónica de ambas. ROC-AUC: capacidad de separar clases (0,5 = azar, 1 = perfecto).
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Precisión } = \frac{VP}{VP + FP}$$
# 
# $$\displaystyle \text{Recall } = \frac{VP}{VP + FN}$$
# 
# $$\displaystyle F1 = \frac{2PR}{P + R}$$
# 
# $$\displaystyle \text{Accuracy } = \frac{VP + VN}{\text{total}}$$
# 

# ### Ejemplo
# 
# ```
# VP = 40, FP = 10, FN = 20: precisión = 0,80; recall = 0,67; F1 ≈ 0,73.
# ```

# ### Pregunta de práctica
# En detección de cáncer es más grave no detectar a un enfermo. ¿Qué métrica priorizas?
# - A) Precisión
# - B) Recall
# - C) Accuracy
# - D) R²
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El recall minimiza los falsos negativos.
# 
# </details>

# ## 15.8 · Sobreajuste, validación cruzada y regularización
# 
# ### Explicado fácil
# Sobreajuste es memorizar en vez de entender, como el estudiante que se aprende las respuestas del cuaderno y falla con preguntas nuevas. Subajuste es no estudiar lo suficiente. La validación cruzada toma varios exámenes de práctica distintos para medir mejor.
# 
# ### Explicación completa
# Subajuste: el modelo es demasiado simple (falla en train y test). Sobreajuste: memoriza el train y falla en datos nuevos. Validación cruzada k-fold: divide en k partes y evalúa k veces para una estimación robusta. Regularización (L1 Lasso, L2 Ridge) penaliza modelos complejos. Ajuste de hiperparámetros: GridSearch o RandomSearch.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Ridge:}\ \text{minimizar Error } + \lambda \sum \beta ^{2}$$
# 
# $$\displaystyle \text{Lasso:}\ \text{Error } + \lambda \sum |\beta |$$
# 

# ### Ejemplo
# 
# ```
# Train 99% y test 70%: sobreajuste. Solución: más datos, regularizar, modelo más simple.
# ```

# ### Pregunta de práctica
# Un modelo con 98% en entrenamiento y 65% en prueba probablemente sufre:
# - A) Subajuste
# - B) Sobreajuste
# - C) Fuga de datos negativa
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Gran diferencia train/test = sobreajuste.
# 
# </details>

# ## 15.9 · Ingeniería de características y series temporales
# 
# ### Explicado fácil
# Ingeniería de características es darle al modelo pistas útiles: de una fecha sacas el día de la semana y si es feriado. En series de tiempo, el pasado predice el futuro: las ventas de diciembre se parecen a las del diciembre anterior. Nunca uses datos del futuro para entrenar.
# 
# ### Explicación completa
# Crear variables útiles: extraer mes y día de la semana de una fecha, ratios (deuda/ingreso), agregados por cliente. Series temporales: datos ordenados en el tiempo con tendencia, estacionalidad y ruido; se pronostican con ARIMA, Prophet o modelos de ML con variables de rezago. Nunca mezcles el futuro en el entrenamiento: divide por fecha.
# 
# ### Fórmulas y reglas
# 
# - Rezago: y(t−1), y(t−7)
# - Media móvil
# 

# ### Ejemplo
# 
# ```
# Para predecir ventas diarias, agrega: día de la semana, feriado sí/no, ventas de ayer y de hace 7 días.
# ```

# ### Pregunta de práctica
# Al validar un modelo de series temporales, los datos se deben dividir:
# - A) Al azar
# - B) Por fecha: entrenar con el pasado y probar con el futuro
# - C) Por orden alfabético
# - D) No se dividen
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Evita usar información futura.
# 
# </details>

# ## 15.10 · Sistemas de recomendación y NLP
# 
# ### Explicado fácil
# Las recomendaciones funcionan como un amigo que te conoce: «a quienes les gustó esta película también les gustó esta otra». El procesamiento de lenguaje enseña a las máquinas a leer: detectar si una reseña es positiva, traducir o resumir.
# 
# ### Explicación completa
# Recomendación: filtrado colaborativo (usuarios parecidos compran cosas parecidas) y basado en contenido (productos parecidos a los que te gustan). NLP: procesar texto. Pasos clásicos: tokenizar, limpiar, vectorizar (bolsa de palabras, TF-IDF) y clasificar; hoy se usan embeddings y transformers.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle TF - \mathrm{IDF} = \text{frecuencia del término } \times \log\left(\frac{N}{\text{documentos que lo contienen}}\right)$$
# 

# ### Ejemplo
# 
# ```
# Análisis de sentimiento de reseñas: «excelente servicio» → positivo; «nunca llegó» → negativo.
# ```

# ### Pregunta de práctica
# Netflix recomienda una serie porque usuarios con gustos parecidos a los tuyos la vieron. Es filtrado:
# - A) Basado en contenido
# - B) Colaborativo
# - C) Aleatorio
# - D) Por reglas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se basa en usuarios similares.
# 
# </details>

# ## 15.11 · Redes neuronales y aprendizaje profundo
# 
# ### Explicado fácil
# Una red neuronal imita de forma muy simple al cerebro: muchas neuronas pequeñas que reciben números, los combinan y pasan el resultado a la siguiente capa. Al entrenar, ajusta millones de perillas (pesos) hasta que la salida sea correcta.
# 
# ### Explicación completa
# Una neurona calcula una suma ponderada más un sesgo y aplica una función de activación (ReLU, sigmoide). Las capas apiladas forman una red profunda. Se entrena con retropropagación (backpropagation) y descenso de gradiente minimizando una función de pérdida. Las CNN se usan en imágenes; los transformers, en texto.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{salida } = \text{activación}(\sum w_{i}x_{i} + b)$$
# 
# $$\displaystyle \text{ReLU}(z) = \max\left(0, z\right)$$
# 

# ### Ejemplo
# 
# ```
# Una red para dígitos: 784 entradas (píxeles) → 128 neuronas ocultas → 10 salidas (0 a 9).
# ```

# ### Pregunta de práctica
# El algoritmo que calcula cómo ajustar los pesos de una red neuronal propagando el error hacia atrás es:
# - A) K-means
# - B) Backpropagation
# - C) PCA
# - D) SQL
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Retropropagación.
# 
# </details>

# ## 15.12 · Visión por computadora
# 
# ### Explicado fácil
# La visión por computadora enseña a las máquinas a ver: reconocer qué hay en una foto, dónde está cada objeto o qué píxel pertenece a qué. Se usa en celulares que desbloquean con tu cara, autos que detectan peatones y fábricas que encuentran productos defectuosos.
# 
# ### Explicación completa
# Enseñar a las máquinas a entender imágenes: clasificación (¿qué hay?), detección (¿dónde está?, con cajas), segmentación (píxel a píxel). Las redes convolucionales (CNN) detectan bordes, formas y objetos en capas sucesivas. Transfer learning: reutilizar un modelo preentrenado.
# 

# ### Ejemplo
# 
# ```
# Control de calidad en una fábrica: una cámara detecta productos con defectos en la línea.
# ```

# ### Pregunta de práctica
# Dibujar cajas alrededor de cada auto en una foto es una tarea de:
# - A) Clasificación
# - B) Detección de objetos
# - C) Regresión
# - D) Clustering
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Localiza y clasifica.
# 
# </details>

# ## 15.13 · LLM, embeddings, búsqueda semántica y RAG
# 
# ### Explicado fácil
# Un modelo de lenguaje grande como Claude aprendió de muchísimo texto a predecir la siguiente palabra. Los embeddings convierten frases en coordenadas: las de significado parecido quedan cerca. RAG es como un estudiante con libro abierto: antes de responder, busca la página correcta.
# 
# ### Explicación completa
# Los modelos de lenguaje grandes (LLM) como Claude se entrenan con enormes cantidades de texto para predecir el siguiente token. Un embedding convierte un texto en un vector: textos de significado parecido quedan cerca. RAG (Retrieval-Augmented Generation): busca documentos relevantes con embeddings y se los da al LLM para que responda con información actualizada y propia.
# 
# ### Fórmulas y reglas
# 
# $$\displaystyle \text{Similitud coseno}(a, b) = a \cdot \frac{b}{|a||b|}$$
# 

# ### Ejemplo
# 
# ```
# Chatbot de la universidad con RAG: busca en el reglamento los artículos sobre matrícula y el LLM responde citándolos.
# ```

# ### Pregunta de práctica
# ¿Qué técnica permite que un LLM responda usando documentos de tu empresa sin reentrenarlo?
# - A) Overfitting
# - B) RAG
# - C) PCA
# - D) Normalización
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Recupera contexto y lo agrega al prompt.
# 
# </details>

# ## 15.14 · IA responsable, despliegue y MLOps
# 
# ### Explicado fácil
# Una IA responsable es justa (no discrimina), explicable (se entiende por qué decide) y supervisada por personas. Desplegar es ponerla a trabajar en el mundo real; MLOps es cuidarla después: vigilar que siga funcionando bien y reentrenarla cuando el mundo cambia.
# 
# ### Explicación completa
# IA responsable: detectar sesgos (que el modelo no discrimine), explicabilidad (SHAP, LIME), privacidad y supervisión humana. Despliegue: exponer el modelo con una API (FastAPI) en un contenedor. MLOps: versionar datos y modelos, registrar experimentos (MLflow), monitorear en producción y reentrenar cuando hay deriva (los datos del mundo real cambian).
# 

# ### Ejemplo
# 
# ```
# Un modelo de crédito entrenado antes de una crisis económica puede degradarse: se detecta la deriva y se reentrena.
# ```

# ### Pregunta de práctica
# Cuando la distribución de los datos en producción cambia respecto al entrenamiento, ocurre:
# - A) Sobreajuste
# - B) Deriva de datos (data drift)
# - C) Normalización
# - D) Indexación
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Data drift.
# 
# </details>

# # Bloque 16

# ## 16.1 · Requisitos y análisis de sistemas
# 
# ### Explicado fácil
# Los requisitos son la lista de lo que el cliente necesita, como los planos que pides antes de construir una casa: cuántos cuartos (funcionales) y qué tan segura y cómoda debe ser (no funcionales). Si los requisitos están mal, el resto también saldrá mal.
# 
# ### Explicación completa
# Requisitos funcionales: qué hace el sistema («el usuario puede registrarse»). No funcionales: cómo lo hace (rendimiento, seguridad, disponibilidad, usabilidad). Se recogen con entrevistas, historias de usuario y casos de uso.
# 
# ### Fórmulas y reglas
# 
# - Historia de usuario: Como [rol], quiero [acción] para [beneficio]
# 

# ### Ejemplo
# 
# ```
# «Como estudiante, quiero ver mis notas en línea para saber si aprobé.»
# ```

# ### Pregunta de práctica
# «El sistema debe responder en menos de 2 segundos» es un requisito:
# - A) Funcional
# - B) No funcional
# - C) De negocio
# - D) Opcional
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Describe una cualidad (rendimiento).
# 
# </details>

# ## 16.2 · UML y modelado
# 
# ### Explicado fácil
# UML son los planos del software, dibujos estándar que cualquier programador entiende. El diagrama de clases muestra las piezas; el de secuencia, quién habla con quién y en qué orden, como el guion de una obra de teatro.
# 
# ### Explicación completa
# UML es un lenguaje visual estándar. Diagrama de casos de uso (actores y funciones), de clases (clases, atributos, relaciones), de secuencia (mensajes en el tiempo), de actividades (flujo) y entidad-relación para bases de datos.
# 

# ### Ejemplo
# 
# ```
# Diagrama de clases: Estudiante (nombre, cédula) — se matricula en → Curso (código, créditos).
# ```

# ### Pregunta de práctica
# ¿Qué diagrama UML muestra el orden de los mensajes entre objetos en el tiempo?
# - A) Clases
# - B) Secuencia
# - C) Casos de uso
# - D) Despliegue
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Diagrama de secuencia.
# 
# </details>

# ## 16.3 · Arquitectura, patrones de diseño y SOLID
# 
# ### Explicado fácil
# La arquitectura es cómo se organiza un sistema, como la distribución de una casa. Los patrones de diseño son soluciones probadas a problemas comunes, como recetas clásicas de cocina. SOLID son cinco consejos para que el código sea fácil de cambiar sin romperlo.
# 
# ### Explicación completa
# Arquitecturas: monolito, cliente-servidor, capas (presentación–negocio–datos), MVC, microservicios. Patrones de diseño: soluciones probadas (Singleton, Factory, Observer, Strategy). SOLID: responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces, inversión de dependencias.
# 

# ### Ejemplo
# 
# ```
# MVC: el Modelo maneja datos, la Vista muestra la interfaz y el Controlador conecta ambos.
# ```

# ### Pregunta de práctica
# El principio que dice que una clase debe tener una sola razón para cambiar es:
# - A) Abierto/cerrado
# - B) Responsabilidad única
# - C) Liskov
# - D) Inversión de dependencias
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La S de SOLID.
# 
# </details>

# ## 16.4 · Desarrollo web: frontend, backend y APIs
# 
# ### Explicado fácil
# Un sitio web es como un restaurante: el frontend es el salón que ve el cliente (mesas, menú, decoración); el backend es la cocina donde se prepara todo; la API es el mesero que lleva los pedidos y trae la comida; la base de datos es la despensa.
# 
# ### Explicación completa
# Frontend: lo que ve el usuario (HTML estructura, CSS estilo, JavaScript interacción; frameworks como React). Backend: lógica y datos en el servidor (Python con FastAPI/Django, Node.js). Se comunican con APIs REST en JSON. La base de datos guarda la información.
# 

# ### Ejemplo
# 
# ```
# Al iniciar sesión: el frontend envía usuario y clave → la API valida contra la base de datos → responde con un token.
# ```

# ### Pregunta de práctica
# ¿Qué tecnología se encarga de la estructura de una página web?
# - A) CSS
# - B) HTML
# - C) SQL
# - D) Python
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. HTML define la estructura.
# 
# </details>

# ## 16.5 · Autenticación, autorización y ciberseguridad
# 
# ### Explicado fácil
# Autenticación es mostrar tu cédula en la entrada: demostrar quién eres. Autorización es la pulsera que dice a qué zonas puedes pasar. La ciberseguridad pone cerraduras, alarmas y cámaras para que nadie entre sin permiso.
# 
# ### Explicación completa
# Autenticación: verificar quién eres (contraseña, 2FA). Autorización: qué puedes hacer (roles). Buenas prácticas: guardar contraseñas con hash (bcrypt), usar HTTPS, validar entradas. Amenazas comunes (OWASP): inyección SQL, XSS, contraseñas débiles, phishing.
# 

# ### Ejemplo
# 
# ```
# Nunca construyas SQL concatenando texto del usuario; usa consultas parametrizadas para evitar inyección SQL.
# ```

# ### Pregunta de práctica
# Verificar la identidad de un usuario se llama:
# - A) Autorización
# - B) Autenticación
# - C) Encriptación
# - D) Indexación
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Authentication = ¿quién eres?
# 
# </details>

# ## 16.6 · Pruebas de software y depuración
# 
# ### Explicado fácil
# Probar software es como revisar un auto: primero cada pieza por separado (pruebas unitarias), luego las piezas juntas (integración) y al final un recorrido completo (de extremo a extremo). Encontrar un error antes de entregar es mucho más barato que después.
# 
# ### Explicación completa
# Pirámide de pruebas: muchas unitarias (funciones), algunas de integración (componentes juntos) y pocas de sistema/extremo a extremo (todo el flujo). TDD: escribir la prueba antes del código. Depurar: reproducir el error, aislarlo, leer el traceback, corregir y agregar una prueba.
# 

# ### Ejemplo
# 
# ```
# Antes de corregir un bug, escribe una prueba que falle por ese bug; así no vuelve a aparecer.
# ```

# ### Pregunta de práctica
# En la pirámide de pruebas, ¿cuál debe haber en mayor cantidad?
# - A) Extremo a extremo
# - B) Unitarias
# - C) Manuales
# - D) De carga
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Son rápidas y baratas.
# 
# </details>

# ## 16.7 · Metodologías ágiles: Scrum y Kanban
# 
# ### Explicado fácil
# Scrum divide un proyecto grande en entregas pequeñas de pocas semanas, como construir una casa cuarto por cuarto mostrando cada avance al dueño. Kanban es un tablero con columnas «por hacer», «haciendo» y «hecho» para ver el trabajo de un vistazo.
# 
# ### Explicación completa
# Scrum: trabajo en sprints de 1–4 semanas. Roles: Product Owner (prioriza), Scrum Master (facilita) y equipo. Eventos: planificación, daily (reunión diaria de 15 min), revisión y retrospectiva. Kanban: tablero con columnas (por hacer, en curso, hecho) y límite de trabajo en curso.
# 

# ### Ejemplo
# 
# ```
# Daily: ¿qué hice ayer?, ¿qué haré hoy?, ¿tengo algún bloqueo?
# ```

# ### Pregunta de práctica
# En Scrum, ¿quién decide la prioridad del backlog del producto?
# - A) Scrum Master
# - B) Product Owner
# - C) El cliente final directamente
# - D) El tester
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El Product Owner maximiza el valor.
# 
# </details>

# ## 16.8 · Git colaborativo, CI/CD y DevOps
# 
# ### Explicado fácil
# Trabajar en equipo con Git es como escribir un libro entre varios: cada uno escribe su capítulo en una copia (rama) y luego alguien revisa antes de unirlo al libro principal (pull request). CI/CD es la imprenta automática que revisa y publica cada cambio.
# 
# ### Explicación completa
# Flujo colaborativo: rama por funcionalidad → pull request → revisión de código → merge. CI (integración continua): cada push ejecuta pruebas automáticas. CD (despliegue continuo): si pasan, se despliega solo. Herramientas: GitHub Actions, GitLab CI.
# 

# ### Ejemplo
# 
# ```
# Un PR con tests en rojo no se fusiona hasta corregirlos.
# ```

# ### Pregunta de práctica
# Ejecutar las pruebas automáticamente en cada cambio de código es:
# - A) Integración continua
# - B) Scrum
# - C) Refactorización
# - D) Normalización
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Integración continua (CI): cada cambio dispara automáticamente la compilación y las pruebas, para detectar errores pronto.
# 
# </details>

# ## 16.9 · Observabilidad, sistemas operativos y redes
# 
# ### Explicado fácil
# La observabilidad es el tablero de signos vitales de un sistema: registros (qué pasó), métricas (números como el uso de memoria) y trazas (el camino de cada pedido). El DNS es la guía telefónica de internet: traduce google.com a una dirección numérica.
# 
# ### Explicación completa
# Observabilidad: logs (eventos), métricas (números en el tiempo) y trazas (recorrido de una petición). Sistemas operativos: gestionan procesos, memoria y archivos. Redes: modelo TCP/IP, IP (dirección), DNS (nombre → IP), HTTP/HTTPS (web), puertos (80 HTTP, 443 HTTPS, 22 SSH).
# 

# ### Ejemplo
# 
# ```
# Escribes google.com → DNS da la IP → el navegador abre conexión HTTPS en el puerto 443.
# ```

# ### Pregunta de práctica
# El servicio que traduce nombres de dominio a direcciones IP es:
# - A) HTTP
# - B) DNS
# - C) SSH
# - D) FTP
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Domain Name System.
# 
# </details>

# ## 16.10 · Escalabilidad, sistemas distribuidos y documentación
# 
# ### Explicado fácil
# Escalar es atender a más clientes. Vertical: un cocinero más rápido. Horizontal: más cocineros en paralelo. Un balanceador de carga es el anfitrión que reparte a los clientes entre las mesas. La documentación es el manual para que otros puedan mantener el sistema.
# 
# ### Explicación completa
# Escalar vertical: máquina más potente. Horizontal: más máquinas detrás de un balanceador de carga. Caché (Redis) para respuestas rápidas. Colas de mensajes para tareas asíncronas. La documentación técnica (README, docs de API, diagramas) permite mantener el sistema.
# 

# ### Ejemplo
# 
# ```
# Una tienda en Black Friday agrega servidores automáticamente (autoescalado horizontal).
# ```

# ### Pregunta de práctica
# Agregar más servidores para repartir la carga es escalar:
# - A) Verticalmente
# - B) Horizontalmente
# - C) Diagonalmente
# - D) Hacia abajo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Escalado horizontal.
# 
# </details>

# ## 16.11 · Calidad de software y gestión de proyectos
# 
# ### Explicado fácil
# La calidad es hacer bien las cosas desde el inicio. La deuda técnica es como pedir un préstamo: un atajo hoy te ahorra tiempo, pero luego pagas intereses arreglando problemas. Gestionar un proyecto es equilibrar lo que se hace, cuánto tarda y cuánto cuesta.
# 
# ### Explicación completa
# Calidad: código legible, pruebas, revisión, métricas (cobertura, bugs). Deuda técnica: atajos que habrá que pagar después. Gestión: alcance, tiempo, costo y riesgos; estimación, priorización (MoSCoW: must, should, could, won't) y comunicación con los interesados.
# 

# ### Ejemplo
# 
# ```
# Priorizar con MoSCoW: login es Must; modo oscuro es Could.
# ```

# ### Pregunta de práctica
# Las soluciones rápidas que luego obligan a rehacer código se llaman:
# - A) Refactorización
# - B) Deuda técnica
# - C) Escalabilidad
# - D) Kanban
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Technical debt.
# 
# </details>

# # Bloque 17

# ## 17.1 · Proyecto 1: análisis exploratorio con Python
# 
# ### Explicado fácil
# Tu primer proyecto es como tu primera receta propia: elige datos que te interesen (fútbol, clima, precios), haz preguntas, limpia, grafica y escribe conclusiones. Publicarlo en GitHub es como mostrar tu plato a otros chefs: tu portafolio habla por ti.
# 
# ### Explicación completa
# Toma un dataset público (por ejemplo, datos abiertos del INEC o Kaggle), formula 3 preguntas, limpia los datos con pandas, explora con gráficos y escribe conclusiones en un notebook. Publícalo en GitHub con un README.
# 

# ### Ejemplo
# 
# ```
# Pregunta: ¿qué provincias de Ecuador tienen mayor tasa de empleo adecuado? → limpieza → gráficos por provincia → conclusiones.
# ```

# ### Pregunta de práctica
# ¿Qué debe incluir siempre un proyecto de portafolio en GitHub?
# - A) Solo el código
# - B) Un README que explique el problema, los datos, el método y los resultados
# - C) Contraseñas de acceso
# - D) Nada más que imágenes
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El README es la carta de presentación del proyecto.
# 
# </details>

# ## 17.2 · Proyecto 2: base de datos, pipeline y dashboard
# 
# ### Explicado fácil
# Este proyecto es construir una pequeña fábrica de datos: una base donde se guardan, un proceso que los trae y limpia cada día, y un tablero donde el gerente ve los resultados. Es exactamente lo que hacen las empresas.
# 
# ### Explicación completa
# Diseña una base PostgreSQL normalizada, carga datos con un script de Python (ETL), automatiza la carga diaria y conecta Power BI para crear un dashboard con KPIs, tendencias y filtros.
# 

# ### Ejemplo
# 
# ```
# Tienda ficticia: tablas clientes, productos, pedidos → ETL diario → dashboard de ventas por mes, región y categoría.
# ```

# ### Pregunta de práctica
# En un dashboard ejecutivo, ¿dónde se ubican normalmente los KPIs principales?
# - A) Al final
# - B) Arriba, visibles de inmediato
# - C) En una página oculta
# - D) No se incluyen
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La vista rápida va arriba.
# 
# </details>

# ## 17.3 · Proyecto 3: modelo predictivo y API
# 
# ### Explicado fácil
# Aquí entrenas un modelo que predice algo útil (por ejemplo, qué clientes se irán) y lo pones a disposición de otros con una API, como abrir una ventanilla donde cualquiera pregunta y el modelo responde.
# 
# ### Explicación completa
# Entrena un modelo (por ejemplo, predecir abandono de clientes), compáralo con un baseline, evalúalo con las métricas correctas, explica las variables importantes y expónlo con una API en FastAPI dentro de Docker.
# 
# ### Sintaxis clave
# 
# ```
# Flujo: datos → features → train/test → modelo → métricas → API /predict → Docker
# ```
# 

# *Fragmento ilustrativo: necesita variables, archivos o librerías propios de tu proyecto. Cópialo y adapta los nombres.*
# 
# ```python
# @app.post("/predict")
# def predict(cliente: Cliente):
#     return {"probabilidad_abandono": modelo.predict_proba(...)}
# ```

# ### Pregunta de práctica
# Antes de usar un modelo complejo, conviene compararlo con:
# - A) Nada
# - B) Un modelo base simple (baseline)
# - C) Un dashboard
# - D) Una hoja de cálculo vacía
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Si no supera al baseline, no aporta valor.
# 
# </details>

# ## 17.4 · Proyecto 4: aplicación completa y despliegue
# 
# ### Explicado fácil
# Es armar una aplicación de verdad, de principio a fin: lo que ve el usuario, la lógica, la base de datos, las pruebas y la publicación en internet. Es la diferencia entre saber cocinar platos sueltos y abrir tu propio restaurante.
# 
# ### Explicación completa
# Construye una app full-stack (frontend + backend + base de datos) con autenticación, pruebas y CI/CD; despliégala en la nube y documenta su arquitectura con un diagrama.
# 

# ### Ejemplo
# 
# ```
# App de reservas de laboratorio para la universidad: login, calendario, reservas y panel de administración.
# ```

# ### Pregunta de práctica
# Un diagrama de arquitectura en la documentación sirve para:
# - A) Decorar
# - B) Que otros entiendan rápidamente cómo se conectan los componentes
# - C) Reemplazar el código
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Facilita el mantenimiento y la colaboración.
# 
# </details>

# ## 17.5 · Pruebas técnicas y entrevistas
# 
# ### Explicado fácil
# Las entrevistas técnicas evalúan cómo piensas, no solo si sabes. Habla en voz alta, empieza con una solución simple y mejórala. Para contar experiencias usa STAR: la situación, tu tarea, lo que hiciste y el resultado, con números si puedes.
# 
# ### Explicación completa
# Practica ejercicios de lógica y programación (LeetCode, HackerRank), SQL y estadística. En la entrevista, piensa en voz alta, aclara el problema, propone una solución simple y luego mejórala. Usa el método STAR para contar experiencias. Prepara un portafolio con 3–4 proyectos sólidos.
# 
# ### Fórmulas y reglas
# 
# - STAR: Situación, Tarea, Acción, Resultado
# 

# ### Ejemplo
# 
# ```
# «¿Cómo manejaste un dataset con muchos faltantes?» → S: proyecto de ventas; T: 30% vacíos; A: analicé el patrón e imputé por mediana por categoría; R: el modelo mejoró 8%.
# ```

# ### Pregunta de práctica
# En una prueba técnica de programación, lo más recomendable es:
# - A) Quedarse en silencio
# - B) Explicar el razonamiento en voz alta y empezar por una solución simple
# - C) Copiar de internet
# - D) Rendirse si no sabes todo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los entrevistadores evalúan cómo piensas.
# 
# </details>
