#!/usr/bin/env python
# coding: utf-8

# # Java
# 
# Programación orientada a objetos: sintaxis, colecciones, excepciones, herencia, interfaces y streams. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **JV1**: 1. Qué es Java y tu primer programa; 2. Variables y tipos de datos; 3. Operadores y formato de salida; 4. Condicionales: if y switch; 5. Bucles: for, while y do-while
# - **JV2**: 1. Métodos; 2. Arreglos; 3. Strings y StringBuilder; 4. Colecciones: ArrayList y HashMap; 5. Excepciones
# - **JV3**: 1. Clases y objetos; 2. Encapsulamiento; 3. Herencia y polimorfismo; 4. Interfaces y clases abstractas; 5. Lambdas y Streams; 6. Proyecto: sistema de inventario
# - **JV4**: 1. Genéricos y colecciones avanzadas; 2. Concurrencia: hilos, ExecutorService y CompletableFuture; 3. Java moderno: records, sealed y pattern matching; 4. Optional y streams avanzados; 5. Entrada/salida de archivos y fechas; 6. Bases de datos con JDBC
# - **JV5**: 1. SOLID y código limpio; 2. Patrones de diseño en Java; 3. Spring Boot y arquitectura de una API; 4. Pruebas: JUnit 5 y Mockito; 5. La JVM, memoria y rendimiento; 6. Arquitectura: microservicios, hexagonal y seguridad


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


# # Bloque JV1

# ## JV1.1 · Qué es Java y tu primer programa
# 
# ### Explicado fácil
# Java es un lenguaje con el que se hacen apps de Android, sistemas de bancos y servidores web. Su lema es 'escribe una vez, ejecuta donde sea': tu programa se traduce a un código intermedio que corre en una máquina virtual (JVM) disponible en casi cualquier computadora. Es como escribir una carta en un idioma universal que cada país tiene su traductor.
# 
# ### Desarrollo
# **Qué es Java.** Lenguaje **compilado a bytecode** que ejecuta la **JVM**, fuertemente tipado y orientado a objetos. Todo el código vive dentro de clases; el punto de entrada es `public static void main(String[] args)`.
# 
# ```java
# public class Hola {
#     public static void main(String[] args) {
#         System.out.println("¡Hola, mundo!");
#     }
# }
# ```
# 
# Se compila con `javac Hola.java` y se ejecuta con `java Hola`. Cada instrucción termina con `;` y los bloques con llaves. El nombre del archivo debe coincidir con el de la clase pública.
# 
# ### Sintaxis clave
# 
# ```java
# public class Nombre { public static void main(String[] args) { … } }
# javac Archivo.java
# java Archivo
# System.out.println("…");
# ```
# 


ejecutar("java", r'''public class Main {
    public static void main(String[] args) {
        System.out.println("Hola, mundo");
        System.out.println("Aprendo Java");
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Aprendo Java
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comando compila un archivo .java?
# 2. ¿Qué es la JVM?
# 3. ¿Cómo imprimes sin salto de línea?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. javac
# 2. La máquina virtual que ejecuta el bytecode
# 3. System.out.print(...)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se llama el método donde empieza un programa Java?
# - A) init
# - B) start
# - C) main
# - D) run
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El método main es el punto de entrada.
# 
# </details>

# ## JV1.2 · Variables y tipos de datos
# 
# ### Explicado fácil
# En Java debes decir qué tipo de cosa guarda cada caja: un número entero, un decimal, una letra, un texto o verdadero/falso. Es como etiquetar los frascos de la cocina: el frasco de sal solo recibe sal.
# 
# ### Desarrollo
# **Tipos primitivos.** Enteros `byte`, `short`, `int`, `long`; decimales `float`, `double`; `char` (un carácter entre comillas simples) y `boolean`. `String` (comillas dobles) **no** es primitivo: es una clase.
# 
# ```java
# int edad = 20;
# double altura = 1.68;
# char letra = 'A';
# boolean activo = true;
# String nombre = "Ana";
# final int MAX = 10;               // constante
# int entero = (int) 3.9;           // cast: 3
# ```
# 
# Se declara `tipo nombre = valor;`. Java no convierte de decimal a entero automáticamente (hay que hacer un *cast*, que trunca).
# 
# ### Sintaxis clave
# 
# ```java
# int x = 5;
# double d = 3.14;
# char c = 'A';
# boolean b = true;
# String s = "hola";
# final int MAX = 10;
# (int) 3.9 = 3
# ```
# 


ejecutar("java", r'''// dentro de main
int edad = 28;
double altura = 1.65;
char inicial = 'A';
boolean estudiante = true;
String nombre = "Ana";
final int MAXIMO = 100;
System.out.println(nombre + " " + edad + " " + altura + " " + inicial + " " + estudiante);
System.out.println((int) 3.9);
System.out.println(7 / 2);
System.out.println(7 / 2.0);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28 1.65 A true
# 3
# 3
# 3.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué resultado da 7 / 2 con enteros?
# 2. ¿Qué palabra crea una constante?
# 3. ¿Qué comillas usa un char?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3
# 2. final
# 3. Comillas simples: 'A'
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo se usa para números con decimales de doble precisión?
# - A) long
# - B) int
# - C) double
# - D) char
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. double almacena decimales con alta precisión.
# 
# </details>

# ## JV1.3 · Operadores y formato de salida
# 
# ### Explicado fácil
# Los operadores son los símbolos para calcular y comparar. printf es como llenar un formulario con huecos: escribes la frase y le dices dónde van los valores.
# 
# ### Desarrollo
# **Operadores.** Aritméticos `+ - * / %`, `++`, `--`; comparación `== != < > <= >=`; lógicos `&&`, `||`, `!`; asignación compuesta `+= -= *=`.
# 
# **Trampa con `String`.** `==` compara **referencias**, no contenido; para el contenido se usa `equals()`.
# 
# ```java
# String a = new String("hola"), b = new String("hola");
# System.out.println(a == b);        // false
# System.out.println(a.equals(b));   // true
# System.out.printf("%d %s %.2f%n", 7, "x", 3.14159);   // 7 x 3.14
# ```
# 
# Marcadores: `%d` entero, `%f` decimal, `%s` texto, `%.2f` dos decimales.
# 
# ### Sintaxis clave
# 
# ```java
# a % b resto
# && || !
# x++
# s1.equals(s2)
# printf("%d %s %.2f", …)
# ```
# 


ejecutar("java", r'''// dentro de main
int a = 17, b = 5;
System.out.println(a + b);
System.out.println(a % b);
System.out.println(a > b && b > 10);
String s1 = "hola", s2 = "ho" + "la";
System.out.println(s1.equals(s2));
System.out.printf("Total: %d unidades a $%.2f%n", 3, 4.5);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 22
# 2
# false
# true
# Total: 3 unidades a $4.50
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué marcador usa printf para un decimal con dos cifras?
# 2. ¿Qué hace x++?
# 3. ¿Cuánto es 17 % 5?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. %.2f
# 2. Aumenta x en 1
# 3. 2
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se comparan dos Strings por su contenido?
# - A) =
# - B) equals()
# - C) compare
# - D) ==
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. equals compara el contenido; == compara referencias.
# 
# </details>

# ## JV1.4 · Condicionales: if y switch
# 
# ### Explicado fácil
# Un condicional es una bifurcación. switch es una tabla de opciones, como el menú de un ascensor: según el número del botón, va a un piso distinto.
# 
# ### Desarrollo
# **Condicionales.** `if (…) { } else if (…) { } else { }`; la condición debe ser `boolean`. `switch` compara una variable con varios casos (forma moderna con flecha `->`, sin `break`). El ternario `c ? a : b` elige entre dos valores.
# 
# ```java
# String nivel = nota >= 14 ? "Aprobado" : "No aprobado";
# switch (dia) {
#     case 6, 7 -> System.out.println("Fin de semana");
#     default   -> System.out.println("Laborable");
# }
# ```
# 
# Evita anidar demasiados `if`; usa condiciones claras.
# 
# ### Sintaxis clave
# 
# ```java
# if (c) { } else { }
# switch (x) { case 1 -> … ; default -> … }
# c ? a : b
# ```
# 


ejecutar("java", r'''// dentro de main
int nota = 15;
if (nota >= 18) {
    System.out.println("Excelente");
} else if (nota >= 14) {
    System.out.println("Aprobado");
} else {
    System.out.println("Reprobado");
}
int dia = 3;
String nombre = switch (dia) {
    case 1 -> "Lunes";
    case 2 -> "Martes";
    case 3 -> "Miércoles";
    default -> "Otro";
};
System.out.println(nombre);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Aprobado
# Miércoles
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve default en switch?
# 2. ¿Qué es el operador ternario?
# 3. ¿Qué imprime el ejemplo con nota = 10?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para el caso que no coincide con ninguno
# 2. Una forma corta de if/else: c ? a : b
# 3. Reprobado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo debe tener la condición de un if en Java?
# - A) char
# - B) int
# - C) boolean
# - D) String
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Java exige una expresión boolean.
# 
# </details>

# ## JV1.5 · Bucles: for, while y do-while
# 
# ### Explicado fácil
# Un bucle repite una tarea: for cuando sabes cuántas veces, while mientras algo sea cierto y do-while cuando quieres hacerlo al menos una vez, como probar la sopa antes de decidir si necesita sal.
# 
# ### Desarrollo
# **Bucles.**
# 
# ```java
# for (int i = 0; i < 5; i++) { System.out.println(i * i); }
# int n = 1;
# while (n < 100) { n *= 2; }                // 128
# do { n--; } while (n > 120);               // ejecuta primero, evalúa después
# for (String s : lista) { System.out.println(s); }   // for-each
# ```
# 
# `break` sale del bucle y `continue` salta a la siguiente vuelta. Cuidado con bucles infinitos y con errores *off-by-one* (`i <= n` vs `i < n`).
# 
# #### 💬 Conversación de estudio: «Primer programa en Java»
# 
# **Instructora Rosa:** En Java todo vive dentro de una clase, y el programa arranca en public static void main.
# 
# **Alumno César:** Con System.out.println("Hola"); imprimo. ¿Qué tipos hay?
# 
# **Rosa:** int, double, boolean, char y String. Y para decidir, if/else y switch.
# 
# **César:** ¿Y para repetir?
# 
# **Rosa:** for cuando sabes cuántas veces, while cuando depende de una condición y do-while si debe ejecutarse al menos una vez.
# 
# ### Sintaxis clave
# 
# ```java
# for (int i = 0; i < n; i++)
# while (c)
# do { } while (c);
# for (T x : lista)
# break / continue
# ```
# 


ejecutar("java", r'''// dentro de main
for (int i = 1; i <= 5; i++) {
    System.out.print(i + " ");
}
System.out.println();
int suma = 0, n = 1;
while (n <= 5) {
    suma += n;
    n++;
}
System.out.println("Suma = " + suma);
int[] datos = {4, 8, 15};
for (int d : datos) {
    System.out.println(d * 2);
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 2 3 4 5 
# Suma = 15
# 8
# 16
# 30
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué recorre un for-each?
# 2. ¿Qué hace break?
# 3. ¿Cuántas veces corre for (int i=0;i<4;i++)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Todos los elementos de un arreglo o colección
# 2. Sale del bucle
# 3. 4
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué bucle ejecuta el cuerpo al menos una vez?
# - A) for
# - B) while
# - C) for-each
# - D) do-while
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. do-while evalúa la condición al final.
# 
# </details>

# # Bloque JV2

# ## JV2.1 · Métodos
# 
# ### Explicado fácil
# Un método es una receta con nombre dentro de la clase: la escribes una vez y la llamas cuando la necesites. Le das ingredientes (parámetros) y puede devolverte un resultado.
# 
# ### Desarrollo
# **Métodos.** Se declaran con tipo de retorno, nombre y parámetros. `void` no devuelve nada; `return` entrega el valor. La **sobrecarga** permite varios métodos con el mismo nombre y distintos parámetros.
# 
# ```java
# static int sumar(int a, int b) { return a + b; }
# static double sumar(double a, double b) { return a + b; }   // sobrecarga
# ```
# 
# Las variables declaradas dentro son locales. Los parámetros primitivos se pasan **por valor**: el método recibe una copia, y modificarla no cambia la original.
# 
# ### Sintaxis clave
# 
# ```java
# tipo nombre(tipo p, …) { return …; }
# void
# sobrecarga
# static
# ```
# 


ejecutar("java", r'''public class Main {
    static int sumar(int a, int b) {
        return a + b;
    }
    static double sumar(double a, double b) {
        return a + b;
    }
    static void saludar(String nombre) {
        System.out.println("Hola, " + nombre);
    }
    public static void main(String[] args) {
        System.out.println(sumar(2, 3));
        System.out.println(sumar(1.5, 2.5));
        saludar("Ana");
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5
# 4.0
# Hola, Ana
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es la sobrecarga?
# 2. ¿Qué entrega return?
# 3. ¿Un parámetro int se pasa por valor o por referencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Varios métodos con el mismo nombre y distintos parámetros
# 2. El resultado al código que llamó
# 3. Por valor (se copia)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra indica que un método no devuelve valor?
# - A) null
# - B) empty
# - C) none
# - D) void
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. void significa sin retorno.
# 
# </details>

# ## JV2.2 · Arreglos
# 
# ### Explicado fácil
# Un arreglo es una fila de casilleros del mismo tipo con un tamaño fijo, numerados desde 0. Si compraste 5 casilleros no puedes agregar un sexto: tendrías que pedir una fila más grande.
# 
# ### Desarrollo
# **Arreglos.** Número **fijo** de elementos del mismo tipo.
# 
# ```java
# int[] a = new int[5];             // [0, 0, 0, 0, 0]
# int[] b = {4, 1, 3};
# Arrays.sort(b);                   // [1, 3, 4]
# System.out.println(Arrays.toString(b) + " " + b.length);
# int[][] m = {{1, 2}, {3, 4}};     // tabla 2x2
# ```
# 
# Índices desde $0$; `length` da el tamaño. Salirse de rango lanza `ArrayIndexOutOfBoundsException`.
# 
# ### Sintaxis clave
# 
# ```java
# int[] a = new int[5];
# a.length
# a[0]
# Arrays.sort(a)
# Arrays.toString(a)
# int[][] m
# ```
# 


ejecutar("java", r'''import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] notas = {15, 9, 18, 12};
        System.out.println(notas.length);
        Arrays.sort(notas);
        System.out.println(Arrays.toString(notas));
        int suma = 0;
        for (int n : notas) suma += n;
        System.out.println("Promedio: " + (double) suma / notas.length);
        int[][] tabla = {{1, 2}, {3, 4}};
        System.out.println(tabla[1][0]);
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 4
# [9, 12, 15, 18]
# Promedio: 13.5
# 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo obtienes el tamaño de un arreglo a?
# 2. ¿Qué excepción lanza un índice fuera de rango?
# 3. ¿Un arreglo puede crecer?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. a.length
# 2. ArrayIndexOutOfBoundsException
# 3. No, su tamaño es fijo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué índice tiene el primer elemento de un arreglo?
# - A) depende
# - B) 1
# - C) 0
# - D) -1
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Los arreglos empiezan en 0.
# 
# </details>

# ## JV2.3 · Strings y StringBuilder
# 
# ### Explicado fácil
# Un String en Java es como un texto grabado en piedra: no se modifica; cada 'cambio' crea un texto nuevo. StringBuilder es la pizarra donde sí puedes borrar y escribir sin crear todo de nuevo.
# 
# ### Desarrollo
# **String es inmutable.** Métodos: `length`, `charAt`, `substring`, `indexOf`, `toUpperCase`, `trim`, `replace`, `split`, `contains`, `equals`, `equalsIgnoreCase`.
# 
# ```java
# String s = "Hola, mundo";
# System.out.println(s.substring(0, 4) + " " + s.indexOf("mundo") + " " + s.toUpperCase());
# // Hola 6 HOLA, MUNDO
# StringBuilder sb = new StringBuilder();
# for (int i = 0; i < 3; i++) sb.append(i).append(',');
# System.out.println(sb);           // 0,1,2,
# ```
# 
# Concatenar muchas veces con `+` dentro de un bucle es lento (crea objetos nuevos); usa `StringBuilder`.
# 
# ### Sintaxis clave
# 
# ```java
# s.length()
# s.charAt(i)
# s.substring(a, b)
# s.split(",")
# s.contains(x)
# new StringBuilder()
# sb.append(x)
# ```
# 


ejecutar("java", r'''// dentro de main
String frase = "  Java es genial  ";
System.out.println(frase.trim().toUpperCase());
System.out.println(frase.trim().length());
System.out.println(frase.trim().substring(0, 4));
String[] partes = "pera,manzana,uva".split(",");
System.out.println(partes[1] + " " + partes.length);
StringBuilder sb = new StringBuilder();
for (int i = 1; i <= 3; i++) sb.append(i).append("-");
System.out.println(sb.reverse());
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# JAVA ES GENIAL
# 14
# Java
# manzana 3
# -3-2-1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace trim()?
# 2. ¿Qué clase conviene para concatenar en bucles?
# 3. ¿Qué devuelve "hola".charAt(1)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Quita los espacios al inicio y al final
# 2. StringBuilder
# 3. 'o'
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa que String sea inmutable?
# - A) No admite espacios
# - B) Es muy rápido
# - C) No se puede modificar una vez creado
# - D) Solo guarda números
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Cada modificación genera un String nuevo.
# 
# </details>

# ## JV2.4 · Colecciones: ArrayList y HashMap
# 
# ### Explicado fácil
# ArrayList es una lista que crece sola, como una libreta de notas con hojas ilimitadas. HashMap es una agenda de contactos: buscas por nombre y encuentras el teléfono.
# 
# ### Desarrollo
# **Colecciones** (`java.util`), con **genéricos**: `ArrayList<String>`. `ArrayList`: `add`, `get`, `set`, `remove`, `size`, `contains`. `HashMap<K,V>`: `put`, `get`, `containsKey`, `remove`, `keySet`, `values` (sin orden garantizado). `HashSet`: sin duplicados. Para primitivos se usan envoltorios (`Integer`, `Double`, `Boolean`).
# 
# ```java
# List<String> nombres = new ArrayList<>();
# nombres.add("Ana"); nombres.add("Luis");
# Map<String, Integer> edades = new HashMap<>();
# edades.put("Ana", 20);
# System.out.println(edades.get("Ana") + " " + nombres.size());   // 20 2
# ```
# 
# ### Sintaxis clave
# 
# ```java
# ArrayList<T>
# list.add(x)
# list.get(i)
# list.size()
# HashMap<K,V>
# map.put(k, v)
# map.get(k)
# HashSet<T>
# ```
# 


ejecutar("java", r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        ArrayList<String> frutas = new ArrayList<>();
        frutas.add("pera");
        frutas.add("manzana");
        frutas.add("uva");
        frutas.remove("manzana");
        System.out.println(frutas + " tamaño " + frutas.size());

        HashMap<String, Integer> stock = new HashMap<>();
        stock.put("laptop", 5);
        stock.put("mouse", 20);
        stock.put("mouse", stock.get("mouse") - 2);
        System.out.println(stock.get("mouse"));
        System.out.println(stock.containsKey("silla"));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [pera, uva] tamaño 2
# 18
# false
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre arreglo y ArrayList?
# 2. ¿Qué significa <String> en ArrayList<String>?
# 3. ¿Un HashSet admite duplicados?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El ArrayList cambia de tamaño; el arreglo es fijo
# 2. Que la lista solo guarda Strings (genéricos)
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué colección guarda pares clave-valor?
# - A) Array
# - B) ArrayList
# - C) HashMap
# - D) HashSet
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. HashMap asocia claves con valores.
# 
# </details>

# ## JV2.5 · Excepciones
# 
# ### Explicado fácil
# Una excepción es un imprevisto, como que se acabe el gas mientras cocinas. try/catch es el plan de emergencia: intentas cocinar, y si falla el gas, ejecutas el plan B sin que se queme la casa.
# 
# ### Desarrollo
# **Excepciones.** `try { } catch (Tipo e) { } finally { }`. Comunes: `ArithmeticException`, `NullPointerException`, `NumberFormatException`, `ArrayIndexOutOfBoundsException`. Las *checked* (como `IOException`) obligan a manejarlas o declararlas con `throws`; las *unchecked* (`RuntimeException`) no. `throw new …` lanza una propia; `finally` siempre se ejecuta.
# 
# ```java
# try {
#     int n = Integer.parseInt("abc");
# } catch (NumberFormatException e) {
#     System.out.println("No es un número");
# } finally {
#     System.out.println("Fin");
# }
# ```
# 
# #### 💬 Conversación de estudio: «Métodos y colecciones»
# 
# **Mentor Alberto:** Un método agrupa instrucciones con nombre, parámetros y retorno. ¿Qué diferencia hay entre un arreglo y un ArrayList?
# 
# **Alumna Lucía:** El arreglo tiene tamaño fijo; el ArrayList crece. Y un HashMap guarda pares clave–valor.
# 
# **Alberto:** ¿Y si divido entre cero o abro un archivo que no existe?
# 
# **Lucía:** Lanzo y capturo excepciones con try/catch.
# 
# **Alberto:** Y para construir un texto largo sin crear muchos objetos, StringBuilder.
# 
# ### Sintaxis clave
# 
# ```java
# try { } catch (Exception e) { } finally { }
# throw new IllegalArgumentException("…")
# throws
# ```
# 


ejecutar("java", r'''public class Main {
    static int dividir(int a, int b) {
        if (b == 0) throw new IllegalArgumentException("El divisor no puede ser 0");
        return a / b;
    }
    public static void main(String[] args) {
        try {
            System.out.println(dividir(10, 2));
            System.out.println(dividir(1, 0));
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        } finally {
            System.out.println("Fin");
        }
        try {
            Integer.parseInt("abc");
        } catch (NumberFormatException e) {
            System.out.println("No es un número");
        }
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5
# Error: El divisor no puede ser 0
# Fin
# No es un número
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo lanzas una excepción propia?
# 2. ¿Qué excepción da Integer.parseInt("x")?
# 3. ¿Para qué sirve throws?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. throw new Excepcion("mensaje")
# 2. NumberFormatException
# 3. Para declarar que un método puede lanzar una excepción
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué bloque se ejecuta siempre?
# - A) throw
# - B) try
# - C) finally
# - D) catch
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. finally se ejecuta haya o no error.
# 
# </details>

# # Bloque JV3

# ## JV3.1 · Clases y objetos
# 
# ### Explicado fácil
# Una clase es el plano de una casa; los objetos son las casas construidas con ese plano. El plano define cuántos cuartos hay (atributos) y qué se puede hacer (métodos); cada casa tiene sus propios muebles.
# 
# ### Desarrollo
# **Clases y objetos.** Una clase declara **atributos** (estado) y **métodos** (comportamiento). El **constructor** lleva el nombre de la clase e inicializa; `new` crea la instancia; `this` es el objeto actual; `static` pertenece a la clase.
# 
# ```java
# public class Producto {
#     String nombre; double precio;
#     Producto(String nombre, double precio) { this.nombre = nombre; this.precio = precio; }
#     @Override public String toString() { return nombre + " $" + precio; }
# }
# Producto p = new Producto("Laptop", 800.0);
# System.out.println(p);            // Laptop $800.0
# ```
# 
# ### Sintaxis clave
# 
# ```java
# class Nombre { atributos; Nombre(params) { this.x = x; } métodos }
# new Nombre(…)
# this
# toString()
# ```
# 


ejecutar("java", r'''class Libro {
    String titulo;
    int paginas;
    Libro(String titulo, int paginas) {
        this.titulo = titulo;
        this.paginas = paginas;
    }
    public String toString() {
        return titulo + " (" + paginas + " págs.)";
    }
}

public class Main {
    public static void main(String[] args) {
        Libro l1 = new Libro("Don Quijote", 863);
        Libro l2 = new Libro("Cumandá", 180);
        System.out.println(l1);
        System.out.println(l2.titulo);
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Don Quijote (863 págs.)
# Cumandá
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un constructor?
# 2. ¿Qué es this?
# 3. ¿Qué diferencia hay entre clase y objeto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un método especial que inicializa el objeto
# 2. Una referencia al objeto actual
# 3. La clase es el plano; el objeto es una instancia
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra crea un objeto?
# - A) build
# - B) make
# - C) new
# - D) create
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. new reserva memoria y llama al constructor.
# 
# </details>

# ## JV3.2 · Encapsulamiento
# 
# ### Explicado fácil
# Encapsular es poner el dinero en una caja fuerte y dejar solo una ventanilla controlada: nadie mete la mano directo; todos usan depositar() y retirar(), que validan las reglas.
# 
# ### Desarrollo
# **Encapsulamiento.** Atributos `private` y acceso mediante métodos públicos (*getters* y *setters*), de modo que la clase controle sus reglas.
# 
# ```java
# public class Cuenta {
#     private double saldo;
#     public double getSaldo() { return saldo; }
#     public void depositar(double m) {
#         if (m <= 0) throw new IllegalArgumentException("Monto inválido");
#         saldo += m;
#     }
# }
# ```
# 
# Modificadores: `private` (solo la clase), sin modificador (paquete), `protected` (paquete y subclases), `public` (todos). Reduce errores y permite cambiar la implementación sin afectar a otros.
# 
# ### Sintaxis clave
# 
# ```java
# private int x;
# public int getX()
# public void setX(int x)
# validar en los setters
# ```
# 


ejecutar("java", r'''class Cuenta {
    private double saldo;
    public double getSaldo() { return saldo; }
    public void depositar(double monto) {
        if (monto <= 0) throw new IllegalArgumentException("Monto inválido");
        saldo += monto;
    }
    public boolean retirar(double monto) {
        if (monto > saldo) return false;
        saldo -= monto;
        return true;
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta c = new Cuenta();
        c.depositar(100);
        System.out.println(c.retirar(30));
        System.out.println(c.retirar(500));
        System.out.println(c.getSaldo());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# true
# false
# 70.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un getter?
# 2. ¿Por qué validar en el setter?
# 3. ¿Qué es protected?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un método que devuelve el valor de un atributo privado
# 2. Para proteger las reglas del objeto
# 3. Acceso a la clase, su paquete y sus subclases
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué modificador oculta un atributo fuera de su clase?
# - A) static
# - B) private
# - C) final
# - D) public
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. private restringe el acceso a la propia clase.
# 
# </details>

# ## JV3.3 · Herencia y polimorfismo
# 
# ### Explicado fácil
# La herencia es como en una familia: el hijo hereda rasgos y puede agregar los suyos. El polimorfismo es que todos los animales saben 'hacer sonido', pero cada uno lo hace a su manera.
# 
# ### Desarrollo
# **Herencia.** `class Hija extends Padre` hereda atributos y métodos; `@Override` sobrescribe; `super(...)` llama al constructor o método del padre. **Polimorfismo:** una variable del tipo padre puede referenciar hijos y se ejecuta el método del objeto real. Java permite **un solo padre** de clase.
# 
# ```java
# class Animal { String hablar() { return "..."; } }
# class Perro extends Animal { @Override String hablar() { return "Guau"; } }
# Animal a = new Perro();
# System.out.println(a.hablar());   // Guau
# ```
# 
# ### Sintaxis clave
# 
# ```java
# class Hija extends Padre
# @Override
# super(…)
# Padre p = new Hija();
# ```
# 


ejecutar("java", r'''class Animal {
    String nombre;
    Animal(String nombre) { this.nombre = nombre; }
    String sonido() { return "..."; }
}
class Perro extends Animal {
    Perro(String n) { super(n); }
    @Override String sonido() { return "Guau"; }
}
class Gato extends Animal {
    Gato(String n) { super(n); }
    @Override String sonido() { return "Miau"; }
}

public class Main {
    public static void main(String[] args) {
        Animal[] zoo = { new Perro("Rex"), new Gato("Misu"), new Animal("Bicho") };
        for (Animal a : zoo) System.out.println(a.nombre + ": " + a.sonido());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Rex: Guau
# Misu: Miau
# Bicho: ...
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve @Override?
# 2. ¿Qué es el polimorfismo?
# 3. ¿Puede una clase tener dos padres?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para indicar que se sobrescribe un método del padre
# 2. Un mismo mensaje con respuestas distintas según el objeto
# 3. No, solo herencia simple
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra se usa para heredar de una clase?
# - A) inherits
# - B) extends
# - C) super
# - D) implements
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. extends crea la relación de herencia.
# 
# </details>

# ## JV3.4 · Interfaces y clases abstractas
# 
# ### Explicado fácil
# Una interfaz es un contrato: 'todo el que firme esto promete saber nadar'. No dice cómo, solo qué. Una clase abstracta es un plano incompleto: ya trae partes hechas y deja otras para que las terminen los hijos.
# 
# ### Desarrollo
# **Interfaz.** Define métodos sin implementación que las clases cumplen con `implements`; una clase puede implementar **varias**. Una **clase abstracta** no se instancia y puede combinar métodos con y sin implementación. Regla práctica: interfaces para definir *comportamientos*; abstractas para compartir código entre clases muy relacionadas. Desde Java 8 las interfaces pueden tener métodos `default`.
# 
# ```java
# interface Pagable { double monto(); default String resumen() { return "Monto: " + monto(); } }
# abstract class Figura { abstract double area(); }
# class Circulo extends Figura { double r; Circulo(double r){this.r=r;} double area(){ return Math.PI*r*r; } }
# ```
# 
# ### Sintaxis clave
# 
# ```java
# interface X { void m(); }
# class A implements X
# abstract class B
# métodos default
# ```
# 


ejecutar("java", r'''interface Figura {
    double area();
}
class Circulo implements Figura {
    double r;
    Circulo(double r) { this.r = r; }
    public double area() { return Math.PI * r * r; }
}
class Rectangulo implements Figura {
    double b, h;
    Rectangulo(double b, double h) { this.b = b; this.h = h; }
    public double area() { return b * h; }
}

public class Main {
    public static void main(String[] args) {
        Figura[] fs = { new Circulo(1), new Rectangulo(3, 4) };
        for (Figura f : fs) System.out.printf("%.2f%n", f.area());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 3.14
# 12.00
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Se puede crear un objeto de una clase abstracta?
# 2. ¿Puede una clase implementar varias interfaces?
# 3. ¿Qué define una interfaz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. Sí
# 3. Qué métodos debe tener una clase, no cómo se implementan
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra usa una clase para cumplir una interfaz?
# - A) implements
# - B) extends
# - C) uses
# - D) inherits
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se escribe implements.
# 
# </details>

# ## JV3.5 · Lambdas y Streams
# 
# ### Explicado fácil
# Un stream es una cinta transportadora de datos con estaciones: en una filtras, en otra transformas y al final resumes. Una lambda es la instrucción corta que le das a cada estación.
# 
# ### Desarrollo
# **Lambdas.** Función anónima `(parámetros) -> expresión`, usada con interfaces funcionales. **Streams** procesan colecciones de forma declarativa: `filter`, `map`, `sorted`, `limit`, `collect`, `reduce`, `sum`, `count`. No modifican la colección original y se evalúan cuando llega la operación *terminal*.
# 
# ```java
# List<Integer> n = List.of(1, 2, 3, 4, 5, 6);
# int sumaCuadradosPares = n.stream()
#     .filter(x -> x % 2 == 0)
#     .mapToInt(x -> x * x)
#     .sum();                          // 4 + 16 + 36 = 56
# ```
# 
# Hacen el código más corto, pero hay que mantenerlo legible.
# 
# ### Sintaxis clave
# 
# ```java
# x -> x * 2
# list.stream()
# .filter(…)
# .map(…)
# .collect(Collectors.toList())
# .sum()
# ```
# 


ejecutar("java", r'''import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5, 6);
        List<Integer> cuadradosPares = nums.stream()
            .filter(n -> n % 2 == 0)
            .map(n -> n * n)
            .collect(Collectors.toList());
        System.out.println(cuadradosPares);
        System.out.println(nums.stream().mapToInt(n -> n).sum());
        List<String> nombres = List.of("Ana", "Luis", "Sofía");
        System.out.println(nombres.stream().map(String::toUpperCase).collect(Collectors.joining(", ")));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [4, 16, 36]
# 21
# ANA, LUIS, SOFÍA
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una lambda?
# 2. ¿Qué hace filter?
# 3. ¿Un stream modifica la lista original?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una función anónima corta
# 2. Deja pasar solo los elementos que cumplen la condición
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operación de un Stream transforma cada elemento?
# - A) map
# - B) filter
# - C) count
# - D) limit
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. map aplica una función a cada elemento.
# 
# </details>

# ## JV3.6 · Proyecto: sistema de inventario
# 
# ### Explicado fácil
# Ahora juntas todo: una clase Producto, una lista para guardarlos y métodos que calculan el valor del inventario. Es como armar el sistema de una tienda pequeña.
# 
# ### Desarrollo
# **Separar responsabilidades.** *Modelo* (`Producto`), *lógica* (`Inventario`) y un `Main` que las usa. Colecciones para guardar datos, excepciones para validar y streams para resumir. Se organiza en paquetes y se construye con **Maven** o **Gradle**; **JUnit** verifica el comportamiento.
# 
# ```java
# class Inventario {
#     private final List<Producto> items = new ArrayList<>();
#     void agregar(Producto p) { if (p.precio < 0) throw new IllegalArgumentException(); items.add(p); }
#     double valorTotal() { return items.stream().mapToDouble(p -> p.precio).sum(); }
# }
# ```
# 
# #### 💬 Conversación de estudio: «Objetos en Java»
# 
# **Profesora Valeria:** Encapsulamiento significa atributos privados y acceso por métodos públicos. ¿Por qué?
# 
# **Alumno Mateo:** Para proteger el estado y validar los cambios.
# 
# **Valeria:** ¿Y qué es la herencia?
# 
# **Mateo:** Una clase hija reutiliza a la clase padre con extends, y el polimorfismo permite que cada una responda distinto al mismo método. Las interfaces definen contratos.
# 
# **Valeria:** ¿Y con colecciones?
# 
# **Mateo:** Con lambdas y Streams: lista.stream().filter(...).map(...).toList().
# 
# ### Sintaxis clave
# 
# ```java
# modelo (Producto)
# lógica (Inventario)
# Main
# colecciones
# pruebas con JUnit
# ```
# 


ejecutar("java", r'''import java.util.*;

class Producto {
    String nombre; double precio; int stock;
    Producto(String n, double p, int s) { nombre = n; precio = p; stock = s; }
    double valor() { return precio * stock; }
}
class Inventario {
    private final List<Producto> items = new ArrayList<>();
    void agregar(Producto p) { items.add(p); }
    double valorTotal() {
        double t = 0;
        for (Producto p : items) t += p.valor();
        return t;
    }
    Producto masCaro() {
        Producto m = items.get(0);
        for (Producto p : items) if (p.precio > m.precio) m = p;
        return m;
    }
}
public class Main {
    public static void main(String[] args) {
        Inventario inv = new Inventario();
        inv.agregar(new Producto("Laptop", 800, 3));
        inv.agregar(new Producto("Mouse", 15, 20));
        System.out.println(inv.valorTotal());
        System.out.println(inv.masCaro().nombre);
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 2700.0
# Laptop
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve JUnit?
# 2. ¿Por qué separar clases por responsabilidad?
# 3. ¿Cuánto vale el inventario del ejemplo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para escribir pruebas automáticas
# 2. Para que el código sea más claro y fácil de mantener
# 3. 800*3 + 15*20 = 2700
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta construye proyectos Java con dependencias?
# - A) Docker
# - B) Excel
# - C) Maven
# - D) Git
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Maven y Gradle gestionan dependencias y compilación.
# 
# </details>

# # Bloque JV4

# ## JV4.1 · Genéricos y colecciones avanzadas
# 
# ### Explicado fácil
# Los genéricos son cajas con etiqueta: una Caja<Manzana> solo acepta manzanas, y el compilador te avisa si intentas meter una pera. Así los errores aparecen al escribir y no cuando el programa ya está funcionando.
# 
# ### Desarrollo
# **Genéricos.** Escriben clases y métodos seguros para distintos tipos: `class Caja<T>`. Se limitan con `<T extends Comparable<T>>`. **Comodines:** `?`, `? extends T` (leer: *producer*), `? super T` (escribir: *consumer*): regla **PECS**. Por el *borrado de tipos*, la información genérica no existe en ejecución.
# 
# ```java
# static <T extends Comparable<T>> T mayor(T a, T b) { return a.compareTo(b) >= 0 ? a : b; }
# ```
# 
# Colecciones útiles: `LinkedList`, `TreeMap` (ordenado), `PriorityQueue`, `ArrayDeque`, y las inmutables `List.of`, `Map.of`.
# 
# ### Sintaxis clave
# 
# ```java
# class Caja<T>
# <T extends Comparable<T>>
# ? extends T
# PECS
# TreeMap
# PriorityQueue
# List.of
# ```
# 


ejecutar("java", r'''import java.util.*;

public class Main {
    static <T extends Comparable<T>> T maximo(List<T> lista) {
        T m = lista.get(0);
        for (T x : lista) if (x.compareTo(m) > 0) m = x;
        return m;
    }
    public static void main(String[] args) {
        System.out.println(maximo(List.of(3, 9, 4)));
        System.out.println(maximo(List.of("pera", "uva", "manzana")));
        TreeMap<String, Integer> notas = new TreeMap<>();
        notas.put("Luis", 14); notas.put("Ana", 18); notas.put("Sofía", 16);
        System.out.println(notas);
        PriorityQueue<Integer> cola = new PriorityQueue<>(List.of(5, 1, 8, 3));
        System.out.println(cola.poll() + " " + cola.poll());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 9
# uva
# {Ana=18, Luis=14, Sofía=16}
# 1 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué colección mantiene sus claves ordenadas?
# 2. ¿Qué significa PECS?
# 3. ¿Qué es el borrado de tipos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. TreeMap
# 2. Producer Extends, Consumer Super
# 3. Los tipos genéricos no existen en tiempo de ejecución
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué ventaja dan los genéricos?
# - A) Menos memoria
# - B) Seguridad de tipos en compilación
# - C) Hilos
# - D) Más velocidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Detectan errores de tipo al compilar.
# 
# </details>

# ## JV4.2 · Concurrencia: hilos, ExecutorService y CompletableFuture
# 
# ### Explicado fácil
# Concurrencia es tener varios trabajadores haciendo tareas a la vez. Un ExecutorService es una agencia de empleo: le entregas tareas y ella decide qué trabajador las hace. CompletableFuture es una promesa de resultado futuro que puedes encadenar.
# 
# ### Desarrollo
# **Concurrencia.** `Thread` es el hilo básico, pero se prefiere `ExecutorService` (pool): `submit`, `invokeAll`, `shutdown`. `Future` es un resultado pendiente; `CompletableFuture` encadena pasos asíncronos (`supplyAsync`, `thenApply`, `thenCombine`).
# 
# ```java
# ExecutorService ex = Executors.newFixedThreadPool(4);
# Future<Integer> f = ex.submit(() -> 6 * 7);
# System.out.println(f.get());         // 42
# ex.shutdown();
# ```
# 
# **Problemas:** condiciones de carrera, *deadlocks*, visibilidad. **Herramientas:** `synchronized`, `ReentrantLock`, `volatile`, `AtomicInteger`, `ConcurrentHashMap`; y los **hilos virtuales** (Java 21).
# 
# ### Sintaxis clave
# 
# ```java
# ExecutorService
# Future
# CompletableFuture
# synchronized
# AtomicInteger
# ConcurrentHashMap
# hilos virtuales
# ```
# 


ejecutar("java", r'''import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(3);
        List<Future<Integer>> futuros = new ArrayList<>();
        for (int i = 1; i <= 4; i++) {
            final int n = i;
            futuros.add(pool.submit(() -> n * n));
        }
        int suma = 0;
        for (Future<Integer> f : futuros) suma += f.get();
        System.out.println("Suma de cuadrados: " + suma);
        AtomicInteger contador = new AtomicInteger();
        CountDownLatch espera = new CountDownLatch(100);
        for (int i = 0; i < 100; i++) pool.execute(() -> { contador.incrementAndGet(); espera.countDown(); });
        espera.await();
        System.out.println("Contador: " + contador.get());
        pool.shutdown();
        CompletableFuture<Integer> cf = CompletableFuture.supplyAsync(() -> 20).thenCombine(CompletableFuture.supplyAsync(() -> 22), Integer::sum);
        System.out.println(cf.get());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Suma de cuadrados: 30
# Contador: 100
# 42
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve AtomicInteger?
# 2. ¿Qué hace shutdown() en un ExecutorService?
# 3. ¿Qué son los hilos virtuales?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para incrementar enteros de forma segura entre hilos
# 2. Termina el pool cuando acaben las tareas
# 3. Hilos ligeros de Java 21 para muchas tareas bloqueantes
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué problema ocurre cuando varios hilos modifican un dato compartido sin control?
# - A) Fuga de memoria
# - B) Overflow
# - C) Recursión infinita
# - D) Condición de carrera
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El resultado depende del orden de ejecución.
# 
# </details>

# ## JV4.3 · Java moderno: records, sealed y pattern matching
# 
# ### Explicado fácil
# Java ha adelgazado: lo que antes exigía 40 líneas de código ahora se escribe en una. Un record es una ficha de datos inmutable que Java rellena sola.
# 
# ### Desarrollo
# **Java moderno.** `record Punto(int x, int y)` crea una clase inmutable con constructor, accesores, `equals`, `hashCode` y `toString`. Las clases **selladas** (`sealed … permits`) limitan sus herederos, y el compilador verifica que un `switch` cubra todos los casos. **Pattern matching:** `if (o instanceof String s)` y `case Circulo c -> …`. También `var` (inferencia local) y bloques de texto `"""`.
# 
# ```java
# sealed interface Figura permits Circulo, Cuadrado {}
# record Circulo(double r) implements Figura {}
# record Cuadrado(double l) implements Figura {}
# static double area(Figura f) {
#     return switch (f) {
#         case Circulo c  -> Math.PI * c.r() * c.r();
#         case Cuadrado q -> q.l() * q.l();
#     };
# }
# ```
# 
# ### Sintaxis clave
# 
# ```java
# record
# sealed … permits
# instanceof con patrón
# switch con patrones
# var
# """ bloques de texto
# ```
# 


ejecutar("java", r'''public class Main {
    sealed interface Figura permits Circulo, Rectangulo {}
    record Circulo(double r) implements Figura {}
    record Rectangulo(double b, double h) implements Figura {}

    static double area(Figura f) {
        return switch (f) {
            case Circulo c -> Math.PI * c.r() * c.r();
            case Rectangulo r -> r.b() * r.h();
        };
    }
    public static void main(String[] args) {
        var figuras = java.util.List.of(new Circulo(1), new Rectangulo(3, 4));
        for (var f : figuras) System.out.printf("%s -> %.2f%n", f, area(f));
        Object o = "hola";
        if (o instanceof String s && s.length() == 4) System.out.println(s.toUpperCase());
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Circulo[r=1.0] -> 3.14
# Rectangulo[b=3.0, h=4.0] -> 12.00
# HOLA
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve sealed?
# 2. ¿Qué ventaja da el switch con patrones?
# 3. ¿Qué hace var?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para limitar qué clases pueden heredar o implementar
# 2. Verifica que se cubran todos los casos y extrae datos
# 3. Infere el tipo de una variable local
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un record?
# - A) Un hilo
# - B) Una clase mutable
# - C) Una clase inmutable de datos con código generado
# - D) Una interfaz
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Genera constructor, getters, equals, hashCode y toString.
# 
# </details>

# ## JV4.4 · Optional y streams avanzados
# 
# ### Explicado fácil
# Optional es una caja que puede traer algo o venir vacía, y te obliga a pensar qué hacer en ambos casos. Así se evita el temido NullPointerException, 'el error del billón de dólares'.
# 
# ### Desarrollo
# **Optional.** Representa un valor que puede faltar: `of`, `ofNullable`, `empty`, `isPresent`, `orElse`, `orElseGet`, `orElseThrow`, `map`, `ifPresent`. Se usa como **retorno**, no como campo ni parámetro.
# 
# ```java
# Optional<String> n = Optional.ofNullable(buscar(id));
# System.out.println(n.map(String::toUpperCase).orElse("desconocido"));
# ```
# 
# **Streams avanzados:** `Collectors.groupingBy`, `counting`, `summingInt`, `partitioningBy`, `sorted(Comparator.comparing(...))`, `flatMap`.
# 
# ```java
# Map<String, Long> porCiudad = clientes.stream()
#     .collect(Collectors.groupingBy(Cliente::ciudad, Collectors.counting()));
# ```
# 
# ### Sintaxis clave
# 
# ```java
# Optional.ofNullable
# orElse
# map
# Collectors.groupingBy
# counting
# flatMap
# parallelStream
# ```
# 


ejecutar("java", r'''import java.util.*;
import java.util.stream.*;

public class Main {
    record Venta(String ciudad, String producto, double total) {}
    static Optional<Venta> buscar(List<Venta> v, String p) {
        return v.stream().filter(x -> x.producto().equals(p)).findFirst();
    }
    public static void main(String[] args) {
        List<Venta> ventas = List.of(new Venta("Quito", "Mouse", 15), new Venta("Guayaquil", "Laptop", 800),
            new Venta("Quito", "Laptop", 800), new Venta("Cuenca", "Silla", 60));
        Map<String, Double> porCiudad = ventas.stream()
            .collect(Collectors.groupingBy(Venta::ciudad, TreeMap::new, Collectors.summingDouble(Venta::total)));
        System.out.println(porCiudad);
        System.out.println(buscar(ventas, "Silla").map(Venta::ciudad).orElse("no existe"));
        System.out.println(buscar(ventas, "Mesa").map(Venta::ciudad).orElse("no existe"));
        System.out.println(ventas.stream().collect(Collectors.partitioningBy(v -> v.total() > 100, Collectors.counting())));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {Cuenca=60.0, Guayaquil=800.0, Quito=815.0}
# Cuenca
# no existe
# {false=2, true=2}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace groupingBy?
# 2. ¿Qué hace flatMap?
# 3. ¿Siempre acelera parallelStream?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Agrupa elementos de un stream por un criterio
# 2. Aplana varias colecciones en un solo stream
# 3. No, hay que medir
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué se usa Optional?
# - A) Para guardar listas
# - B) Para crear hilos
# - C) Para leer archivos
# - D) Para representar valores que pueden estar ausentes
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Evita nulls inesperados.
# 
# </details>

# ## JV4.5 · Entrada/salida de archivos y fechas
# 
# ### Explicado fácil
# Leer y escribir archivos es como abrir y cerrar cuadernos. try-with-resources garantiza que se cierren solos, aunque ocurra un error.
# 
# ### Desarrollo
# **Archivos.** La API `java.nio.file` ofrece `Path`, `Files` (`readAllLines`, `writeString`, `lines`, `walk`). Se usa **try-with-resources** con cualquier recurso `AutoCloseable`; para texto grande, `Files.lines` (flujo perezoso).
# 
# ```java
# Path p = Path.of("notas.txt");
# Files.writeString(p, "Ana,17\nLuis,12\n");
# try (var lineas = Files.lines(p)) { lineas.forEach(System.out::println); }
# ```
# 
# **Fechas.** `java.time` (`LocalDate`, `LocalDateTime`, `Duration`, `Period`, `ZonedDateTime`, `DateTimeFormatter`) reemplaza a `Date` y `Calendar` y es inmutable. Para JSON se usan bibliotecas como Jackson.
# 
# ### Sintaxis clave
# 
# ```java
# Files.readAllLines
# Files.writeString
# try (var r = …)
# LocalDate
# Duration
# DateTimeFormatter
# ```
# 


ejecutar("java", r'''import java.nio.file.*;
import java.time.*;
import java.time.format.DateTimeFormatter;
import java.util.List;

public class Main {
    public static void main(String[] args) throws Exception {
        Path p = Files.createTempFile("notas", ".txt");
        Files.writeString(p, "pera\nmanzana\nuva\n");
        List<String> lineas = Files.readAllLines(p);
        System.out.println(lineas.size() + " líneas, la segunda es " + lineas.get(1));
        try (var s = Files.lines(p)) {
            System.out.println(s.filter(l -> l.length() > 3).count());
        }
        Files.delete(p);
        LocalDate f = LocalDate.of(2026, 3, 1);
        System.out.println(f.plusDays(45).format(DateTimeFormatter.ofPattern("dd/MM/yyyy")));
        System.out.println(Period.between(f, LocalDate.of(2026, 10, 19)));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 3 líneas, la segunda es manzana
# 2
# 15/04/2026
# P7M18D
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué API moderna de fechas usa Java?
# 2. ¿Qué clase representa una ruta de archivo?
# 3. ¿Qué ventaja tiene Files.lines?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. java.time
# 2. Path
# 3. Procesa el archivo de forma perezosa sin cargarlo todo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué garantiza try-with-resources?
# - A) Hilos
# - B) Que los recursos se cierren automáticamente
# - C) Cifrado
# - D) Velocidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cierra los recursos AutoCloseable al salir.
# 
# </details>

# ## JV4.6 · Bases de datos con JDBC
# 
# ### Explicado fácil
# JDBC es el teléfono con el que Java habla con las bases de datos. Se marca (conexión), se pregunta (sentencia) y se cuelga (cierre). Lo importante: usar PreparedStatement para no caer en inyecciones.
# 
# ### Desarrollo
# **JDBC.** `Connection`, `PreparedStatement`, `ResultSet`. Flujo: obtener la conexión (`DriverManager` o un pool como **HikariCP**), preparar la sentencia con parámetros `?`, ejecutar (`executeQuery`/`executeUpdate`), leer y cerrar todo con *try-with-resources*.
# 
# ```java
# String sql = "SELECT nombre FROM clientes WHERE ciudad = ?";
# try (var con = ds.getConnection(); var ps = con.prepareStatement(sql)) {
#     ps.setString(1, "Quito");
#     try (var rs = ps.executeQuery()) { while (rs.next()) System.out.println(rs.getString(1)); }
# }
# ```
# 
# Transacciones: `setAutoCommit(false)`, `commit`, `rollback`. En proyectos reales se usan ORM como JPA/Hibernate.
# 
# #### 💬 Conversación de estudio: «Java avanzado»
# 
# **Ingeniero Fabián:** Los genéricos como List<String> evitan errores de tipo en tiempo de ejecución.
# 
# **Desarrolladora Ana:** ¿Y para tareas en paralelo?
# 
# **Fabián:** ExecutorService administra hilos, y CompletableFuture encadena resultados asíncronos.
# 
# **Ana:** ¿Qué trae Java moderno?
# 
# **Fabián:** Records para datos inmutables, sealed classes y pattern matching. Y con JDBC accedes a bases de datos, siempre con consultas parametrizadas.
# 
# ### Sintaxis clave
# 
# ```java
# Connection
# PreparedStatement
# ResultSet
# setAutoCommit(false)
# HikariCP
# JPA / Hibernate
# ```
# 


ejecutar("java", r'''import java.sql.*;

public class Main {
    public static void main(String[] args) throws Exception {
        try (Connection con = DriverManager.getConnection("jdbc:postgresql://localhost:5432/tienda", "app", System.getenv("DB_CLAVE"))) {
            String sql = "SELECT nombre, precio FROM productos WHERE precio > ? ORDER BY precio";
            try (PreparedStatement ps = con.prepareStatement(sql)) {
                ps.setDouble(1, 50);
                try (ResultSet rs = ps.executeQuery()) {
                    while (rs.next()) System.out.println(rs.getString("nombre") + ": " + rs.getDouble("precio"));
                }
            }
        }
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Laptop: 800.0
# Escritorio: 120.0
# Silla: 60.0  (según los datos de la base)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es HikariCP?
# 2. ¿Qué es JPA?
# 3. ¿Cómo se inicia una transacción manual?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un pool de conexiones
# 2. La especificación de Java para mapeo objeto-relacional
# 3. con.setAutoCommit(false)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué clase evita la inyección SQL en JDBC?
# - A) ResultSet
# - B) PreparedStatement
# - C) Driver
# - D) Statement
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. PreparedStatement usa parámetros.
# 
# </details>

# # Bloque JV5

# ## JV5.1 · SOLID y código limpio
# 
# ### Explicado fácil
# SOLID son cinco reglas para que el código sea como un juego de bloques: fácil de ampliar sin romper lo que ya funciona. Un senior las usa para que el sistema crezca sin dolor.
# 
# ### Desarrollo
# **SOLID.**
# 
# - **S**, responsabilidad única: una clase, una razón para cambiar.
# - **O**, abierto/cerrado: abierta a extensión, cerrada a modificación.
# - **L**, sustitución de Liskov: una subclase reemplaza a su padre sin sorpresas.
# - **I**, segregación de interfaces: pequeñas y específicas.
# - **D**, inversión de dependencias: depender de abstracciones, no de implementaciones.
# 
# **Código limpio.** Nombres que expresan intención, métodos cortos, DRY, KISS, YAGNI, pocos parámetros, sin comentarios que expliquen código confuso (mejor reescribirlo).
# 
# ### Sintaxis clave
# 
# ```java
# S
# O
# L
# I
# D
# DRY
# KISS
# YAGNI
# nombres claros
# métodos cortos
# ```
# 


ejecutar("java", r'''interface Notificador {
    void enviar(String mensaje);
}
class Correo implements Notificador {
    public void enviar(String m) { System.out.println("Correo: " + m); }
}
class Sms implements Notificador {
    public void enviar(String m) { System.out.println("SMS: " + m); }
}
class Pedidos {
    private final Notificador notificador;
    Pedidos(Notificador n) { this.notificador = n; }
    void crear() { notificador.enviar("Pedido creado"); }
}
public class Main {
    public static void main(String[] args) {
        new Pedidos(new Correo()).crear();
        new Pedidos(new Sms()).crear();
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Correo: Pedido creado
# SMS: Pedido creado
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significa la S de SOLID?
# 2. ¿Qué es DRY?
# 3. ¿Qué ventaja da inyectar el Notificador por constructor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Responsabilidad única
# 2. No repetir la misma lógica
# 3. Se puede cambiar o simular sin tocar la clase
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué dice el principio de inversión de dependencias?
# - A) Usar variables globales
# - B) Usar herencia siempre
# - C) Depender de abstracciones, no de clases concretas
# - D) Evitar interfaces
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las clases dependen de interfaces.
# 
# </details>

# ## JV5.2 · Patrones de diseño en Java
# 
# ### Explicado fácil
# Los patrones son recetas probadas. Builder es armar una pizza paso a paso, Factory es pedir al restaurante sin saber cómo la hace, Observer es suscribirte a las novedades.
# 
# ### Desarrollo
# **Patrones.** *Creacionales:* **Factory**, **Builder** (objetos complejos paso a paso), **Singleton** (cuidado con el estado global). *Estructurales:* **Adapter**, **Decorator**, **Facade**. *De comportamiento:* **Strategy**, **Observer**, **Command**, **Template Method**. En Java moderno muchos se simplifican con lambdas, records e interfaces.
# 
# ```java
# interface Descuento { double aplicar(double p); }
# Descuento vip = p -> p * 0.9;            // Strategy con lambda
# System.out.println(vip.aplicar(100));    // 90.0
# ```
# 
# ### Sintaxis clave
# 
# ```java
# Factory
# Builder
# Singleton
# Adapter
# Decorator
# Strategy
# Observer
# Template Method
# ```
# 


ejecutar("java", r'''import java.util.function.*;

public class Main {
    static class Pedido {
        final String cliente; final double total; final boolean urgente;
        private Pedido(Builder b) { cliente = b.cliente; total = b.total; urgente = b.urgente; }
        static class Builder {
            String cliente; double total; boolean urgente;
            Builder cliente(String c) { cliente = c; return this; }
            Builder total(double t) { total = t; return this; }
            Builder urgente(boolean u) { urgente = u; return this; }
            Pedido build() { return new Pedido(this); }
        }
        public String toString() { return cliente + " $" + total + (urgente ? " (urgente)" : ""); }
    }
    public static void main(String[] args) {
        Pedido p = new Pedido.Builder().cliente("Ana").total(120).urgente(true).build();
        System.out.println(p);
        Function<Double, Double> iva = x -> x * 1.15;
        Function<Double, Double> descuento = x -> x * 0.9;
        System.out.println(iva.andThen(descuento).apply(100.0));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana $120.0 (urgente)
# 103.49999999999999
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace el patrón Strategy?
# 2. ¿Cuál es el riesgo del Singleton?
# 3. ¿Qué patrón añade comportamiento sin cambiar la clase?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Permite intercambiar algoritmos
# 2. Introduce estado global difícil de probar
# 3. Decorator
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué patrón construye objetos complejos paso a paso?
# - A) Observer
# - B) Singleton
# - C) Builder
# - D) Adapter
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Builder separa la construcción de la representación.
# 
# </details>

# ## JV5.3 · Spring Boot y arquitectura de una API
# 
# ### Explicado fácil
# Spring Boot es una caja de herramientas completa para armar servicios web en Java con poca configuración: tú pones las reglas del negocio, él se encarga de arrancar el servidor, conectar partes y exponer la API.
# 
# ### Desarrollo
# **Spring Boot.** Arranca una aplicación con servidor embebido. Conceptos: **inyección de dependencias** (por constructor), controladores (`@RestController`, `@GetMapping`, `@PostMapping`), servicios (`@Service`), repositorios (Spring Data JPA) y configuración (`application.yml`, perfiles).
# 
# **Capas:** controlador $\to$ servicio $\to$ repositorio $\to$ base de datos, con **DTO** de entrada y salida, validación (`@Valid`) y manejo central de errores (`@ControllerAdvice`). `Actuator` expone salud y métricas.
# 
# ```java
# @RestController
# class ProductoController {
#     @GetMapping("/api/productos/{id}")
#     Producto uno(@PathVariable long id) { return servicio.buscar(id); }
# }
# ```
# 
# ### Sintaxis clave
# 
# ```java
# @SpringBootApplication
# @RestController
# @Service
# @Repository
# Spring Data JPA
# @Valid
# @ControllerAdvice
# Actuator
# ```
# 


ejecutar("java", r'''@RestController
@RequestMapping("/api/productos")
class ProductoController {
    private final ProductoService servicio;
    ProductoController(ProductoService servicio) { this.servicio = servicio; }

    @GetMapping("/{id}")
    ProductoDto leer(@PathVariable Long id) {
        return servicio.buscar(id);
    }
    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    ProductoDto crear(@Valid @RequestBody ProductoDto dto) {
        return servicio.crear(dto);
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# GET /api/productos/1 → 200 {"id":1,"nombre":"Laptop","precio":800.0}
# POST /api/productos → 201 Created
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve un DTO?
# 2. ¿Qué hace Spring Data JPA?
# 3. ¿Qué ofrece Actuator?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para transportar datos entre capas sin exponer las entidades
# 2. Genera repositorios que acceden a la base de datos
# 3. Métricas y estado de salud de la aplicación
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué capa contiene las reglas de negocio en una API por capas?
# - A) Servicio
# - B) Controlador
# - C) Base de datos
# - D) Vista
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El servicio concentra la lógica de negocio.
# 
# </details>

# ## JV5.4 · Pruebas: JUnit 5 y Mockito
# 
# ### Explicado fácil
# Las pruebas automáticas son la red de seguridad del acróbata: te dejan atreverte a cambiar el código porque si algo se rompe, lo sabes enseguida. Mockito crea dobles de actuación para lo que no quieres usar de verdad.
# 
# ### Desarrollo
# **JUnit 5.** `@Test`, `@BeforeEach`, `@ParameterizedTest`, aserciones `assertEquals`, `assertThrows`. **Mockito** crea dobles: `when(…).thenReturn(…)`, `verify(…)`.
# 
# ```java
# @Test void sumaDosPositivos() { assertEquals(5, Calculadora.sumar(2, 3)); }
# @Test void divideEntreCero() { assertThrows(ArithmeticException.class, () -> Calculadora.dividir(1, 0)); }
# ```
# 
# **Pirámide de pruebas:** muchas unitarias (rápidas), algunas de integración (base de datos real con Testcontainers) y pocas de extremo a extremo. Cobertura con JaCoCo; calidad con SonarQube.
# 
# ### Sintaxis clave
# 
# ```java
# @Test
# assertEquals
# assertThrows
# Mockito (when / verify)
# Testcontainers
# JaCoCo
# pirámide de pruebas
# ```
# 


ejecutar("java", r'''import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class PedidoServiceTest {
    @Test
    void calculaTotalConEnvio() {
        Envios envios = mock(Envios.class);
        when(envios.costo("Quito")).thenReturn(5.0);
        PedidoService s = new PedidoService(envios);
        assertEquals(105.0, s.total(100.0, "Quito"));
        verify(envios).costo("Quito");
    }
    @Test
    void rechazaTotalesNegativos() {
        PedidoService s = new PedidoService(mock(Envios.class));
        assertThrows(IllegalArgumentException.class, () -> s.total(-1, "Quito"));
    }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Resultado esperado al ejecutar mvn test: Tests run: 2, Failures: 0, Errors: 0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve verify en Mockito?
# 2. ¿Qué es Testcontainers?
# 3. ¿Qué mide JaCoCo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para comprobar que se llamó a un método
# 2. Una librería que levanta bases de datos reales en contenedores para pruebas
# 3. La cobertura de código
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué forma tiene la pirámide de pruebas?
# - A) Igual cantidad de todas
# - B) Solo E2E
# - C) Muchas unitarias, algunas de integración y pocas E2E
# - D) Solo manuales
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las unitarias son baratas y rápidas, por eso hay más.
# 
# </details>

# ## JV5.5 · La JVM, memoria y rendimiento
# 
# ### Explicado fácil
# La JVM es el motor del auto. Un senior entiende cómo respira (memoria) y cómo se limpia (recolector de basura) para diagnosticar por qué el programa se pone lento o se queda sin memoria.
# 
# ### Desarrollo
# **Memoria de la JVM.** *Heap* (objetos; generación joven y vieja) y *stack* (variables locales y llamadas). El **recolector de basura** libera objetos sin referencias; los más usados: **G1** (por defecto), **ZGC** y **Shenandoah** (pausas muy cortas). Se ajusta con `-Xms` y `-Xmx`. La compilación **JIT** optimiza el código caliente.
# 
# **Herramientas:** `jcmd`, `jstack` (hilos), `jmap` (memoria), VisualVM, Java Flight Recorder y JMH (microbenchmarks). Problemas típicos: fugas de memoria y la consulta **N+1** con JPA.
# 
# ### Sintaxis clave
# 
# ```java
# heap / stack
# GC (G1, ZGC)
# -Xmx
# JIT
# JFR
# jstack
# JMH
# fugas de memoria
# consulta N+1
# ```
# 


ejecutar("java", r'''Diagnóstico típico (en la terminal):
java -Xms512m -Xmx2g -XX:+UseG1GC -jar app.jar
jcmd <pid> GC.heap_info        # estado del heap
jstack <pid>                   # hilos y bloqueos
jcmd <pid> JFR.start duration=60s filename=perfil.jfr
''')


# ### Ejercicios
# 1. ¿Qué es una fuga de memoria en Java?
# 2. ¿Qué es el problema N+1?
# 3. ¿Qué herramienta mide microbenchmarks?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Objetos que ya no se usan pero siguen referenciados
# 2. Hacer una consulta extra por cada fila de un resultado
# 3. JMH
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace el recolector de basura?
# - A) Comprime el código
# - B) Libera objetos sin referencias
# - C) Cierra hilos
# - D) Borra archivos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Recupera la memoria de objetos inalcanzables.
# 
# </details>

# ## JV5.6 · Arquitectura: microservicios, hexagonal y seguridad
# 
# ### Explicado fácil
# Un sistema grande se organiza como una ciudad: barrios independientes (servicios) con calles claras (APIs). La arquitectura hexagonal pone las reglas de negocio en el centro y deja la tecnología (base de datos, web) en los bordes, intercambiable.
# 
# ### Desarrollo
# **Monolito modular vs microservicios.** Los microservicios dan independencia de despliegue y escalado, pero añaden complejidad (red, consistencia, observabilidad); se justifican por el tamaño del equipo y del dominio, no por moda. **Arquitectura hexagonal** (puertos y adaptadores) y Clean Architecture aíslan el dominio.
# 
# **Comunicación:** REST, gRPC o mensajería (Kafka, RabbitMQ). **Resiliencia:** *timeouts*, reintentos, *circuit breaker*. **Seguridad:** OAuth2/JWT. **Observabilidad:** OpenTelemetry. **Despliegue:** Docker y Kubernetes.
# 
# #### 💬 Conversación de estudio: «Java en empresas»
# 
# **Arquitecta Sonia:** En un proyecto real aplicamos SOLID y código limpio, y patrones como Strategy o Factory cuando ayudan.
# 
# **Dev Rubén:** ¿Con qué construimos la API?
# 
# **Sonia:** Con Spring Boot: controladores, servicios y repositorios. Y probamos con JUnit 5 y Mockito.
# 
# **Rubén:** ¿Y el rendimiento?
# 
# **Sonia:** Hay que entender la JVM, el recolector de basura y medir antes de ajustar.
# 
# ### Fórmulas y reglas
# 
# ```java
# monolito modular
# microservicios
# hexagonal
# Kafka
# circuit breaker
# OAuth2
# OpenTelemetry
# Docker
# Kubernetes
# ```
# 

# ### Otro ejemplo
# 
# ```
# Preguntas de un diseño senior:
# ☐ ¿Qué problema de negocio resuelve y cómo se mide el éxito?
# ☐ ¿Monolito modular o microservicios? ¿Por qué?
# ☐ ¿Qué pasa si un servicio falla o responde lento?
# ☐ ¿Cómo se versiona la API y se migran los datos?
# ☐ ¿Cómo se autentica, autoriza y se protegen los datos?
# ☐ ¿Cómo se observa, se despliega y se revierte?
# ```

# ### Ejercicios
# 1. ¿Cuándo conviene un monolito modular?
# 2. ¿Qué es la arquitectura hexagonal?
# 3. ¿Qué herramienta estandariza trazas y métricas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando el equipo y el dominio aún no justifican la complejidad de microservicios
# 2. Aislar el dominio de la tecnología mediante puertos y adaptadores
# 3. OpenTelemetry
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve un circuit breaker?
# - A) Para crear hilos
# - B) Para cifrar datos
# - C) Para evitar saturar a un servicio que está fallando
# - D) Para compilar
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Corta las llamadas a un servicio caído y le da tiempo a recuperarse.
# 
# </details>
