#!/usr/bin/env python
# coding: utf-8

# # C++
# 
# Rendimiento y control: tipos, punteros, memoria, clases, plantillas y la biblioteca estándar. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **CP1**: 1. Qué es C++ y tu primer programa; 2. Variables y tipos; 3. Decisiones y bucles; 4. Funciones
# - **CP2**: 1. Arreglos y vector; 2. Strings; 3. Punteros y referencias; 4. Memoria dinámica y smart pointers; 5. Estructuras y enumeraciones
# - **CP3**: 1. Clases y objetos; 2. Herencia y polimorfismo (virtual); 3. Plantillas (templates); 4. STL: map, set y algoritmos; 5. Proyecto: gestor de calificaciones
# - **CP4**: 1. Punteros inteligentes y RAII; 2. Plantillas (templates); 3. STL: contenedores y algoritmos; 4. Semántica de movimiento y la regla de cinco; 5. Lambdas, std::function y programación funcional
# - **CP5**: 1. Concurrencia: hilos, mutex y atómicos; 2. Rendimiento: caché, perfiles y optimización; 3. Sistemas de build: CMake, sanitizers y paquetes; 4. Pruebas, excepciones y seguridad; 5. Diseño de software y estándares modernos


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


# # Bloque CP1

# ## CP1.1 · Qué es C++ y tu primer programa
# 
# ### Explicado fácil
# C++ es un lenguaje muy veloz que se usa donde cada milisegundo cuenta: videojuegos, sistemas operativos, robots y finanzas. Es como un auto de carreras: potente, pero exige que sepas manejar. A diferencia de Python, el programa se traduce completo a lenguaje de máquina antes de ejecutarse (compilación).
# 
# ### Desarrollo
# **C++** es un lenguaje **compilado**, de tipado estático y multiparadigma. Un programa mínimo incluye cabeceras con `#include` y la función `main()` como punto de entrada.
# 
# ```cpp
# #include <iostream>
# int main() {
#     std::cout << "¡Hola, mundo!" << std::endl;
#     return 0;
# }
# ```
# 
# `std::cout` (de `<iostream>`) escribe con el operador `<<`; `std::endl` o `'\n'` da salto de línea. Se compila con `g++ hola.cpp -o hola` y se ejecuta con `./hola`. `using namespace std;` evita escribir `std::`, aunque en proyectos grandes se prefiere el prefijo explícito.
# 
# ### Sintaxis clave
# 
# ```cpp
# #include <iostream>
# int main() { … return 0; }
# cout << texto << endl;
# g++ a.cpp -o a
# ```
# 


ejecutar("cpp", r'''#include <iostream>
using namespace std;

int main() {
    cout << "Hola, mundo" << endl;
    cout << "Aprendo C++" << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Aprendo C++
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comando compila con g++?
# 2. ¿Qué hace #include?
# 3. ¿Qué significa que C++ sea compilado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. g++ archivo.cpp -o programa
# 2. Incluye una cabecera (biblioteca) en el programa
# 3. El código se traduce a lenguaje de máquina antes de ejecutarse
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función es el punto de entrada de un programa C++?
# - A) start()
# - B) run()
# - C) init()
# - D) main()
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. main es la primera función que se ejecuta.
# 
# </details>

# ## CP1.2 · Variables y tipos
# 
# ### Explicado fácil
# En C++ cada caja tiene un tamaño y un tipo fijos: una caja para enteros, otra para decimales, otra para letras. Si metes algo que no cabe, se pierde información.
# 
# ### Desarrollo
# **Tipos fundamentales.** `int`, `long`, `long long`; `float`, `double`; `char`; `bool`; y `std::string`. `auto` deja que el compilador deduzca el tipo; `const` crea una constante; `sizeof` da el tamaño en bytes.
# 
# ```cpp
# int a = 7, b = 2;
# std::cout << a / b << " " << static_cast<double>(a) / b << "\n";   // 3 3.5
# auto x = 2.5;                  // double
# const int N = 10;
# ```
# 
# **Ojo:** la división entre enteros **descarta los decimales**; se usa un *cast* como `static_cast<double>(x)` para dividir con decimales.
# 
# ### Sintaxis clave
# 
# ```cpp
# int x = 5;
# double d = 3.14;
# char c = 'A';
# bool b = true;
# string s = "hola";
# const int N = 10;
# auto v = 2.5;
# ```
# 


ejecutar("cpp", r'''int edad = 28;
double altura = 1.65;
char inicial = 'A';
bool estudiante = true;
string nombre = "Ana";
const int MAXIMO = 100;
cout << nombre << " " << edad << " " << altura << " " << inicial << " " << estudiante << endl;
cout << 7 / 2 << " " << 7 / 2.0 << " " << static_cast<double>(7) / 2 << endl;
cout << sizeof(int) << " " << sizeof(double) << endl;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28 1.65 A 1
# 3 3.5 3.5
# 4 8
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace auto?
# 2. ¿Qué palabra crea una constante?
# 3. ¿Qué tipo guarda texto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Deduce el tipo automáticamente
# 2. const
# 3. string
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué resultado da 7 / 2 con enteros?
# - A) 3
# - B) 3.5
# - C) 4
# - D) Error
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La división entera descarta los decimales.
# 
# </details>

# ## CP1.3 · Decisiones y bucles
# 
# ### Explicado fácil
# if decide el camino; for repite un número conocido de veces; while repite mientras algo sea cierto. Son las mismas ideas de siempre con llaves.
# 
# ### Desarrollo
# **Decisiones y bucles.**
# 
# ```cpp
# if (nota >= 14) std::cout << "Aprobado\n";
# else if (nota >= 10) std::cout << "Supletorio\n";
# else std::cout << "Reprobado\n";
# 
# for (int i = 0; i < 5; i++) { /* ... */ }
# for (auto x : v) { /* recorre un contenedor */ }
# while (n < 100) n *= 2;
# ```
# 
# `switch` compara con constantes; `break` y `continue` controlan el flujo; los lógicos son `&&`, `||`, `!`. **Error clásico:** escribir `=` (asignación) donde va `==` (comparación): el compilador lo avisa con `-Wall`.
# 
# ### Sintaxis clave
# 
# ```cpp
# if / else
# switch
# for (int i = 0; i < n; i++)
# while
# for (auto x : v)
# && || !
# ```
# 


ejecutar("cpp", r'''int nota = 15;
if (nota >= 18) cout << "Excelente" << endl;
else if (nota >= 14) cout << "Aprobado" << endl;
else cout << "Reprobado" << endl;
for (int i = 1; i <= 5; i++) cout << i << " ";
cout << endl;
int suma = 0, n = 1;
while (n <= 5) { suma += n; n++; }
cout << "Suma = " << suma << endl;
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Aprobado
# 1 2 3 4 5 
# Suma = 15
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué bucle usarías para recorrer una lista completa?
# 2. ¿Qué es do-while?
# 3. ¿Qué muestra el ejemplo con nota = 10?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. for (auto x : lista)
# 2. Un bucle que ejecuta al menos una vez
# 3. Reprobado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador compara igualdad en C++?
# - A) equals
# - B) =
# - C) ==
# - D) ===
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. == compara; = asigna.
# 
# </details>

# ## CP1.4 · Funciones
# 
# ### Explicado fácil
# Una función es una receta con nombre: la escribes una vez y la usas cuantas veces quieras. En C++ debes declarar el tipo de lo que devuelve y de cada ingrediente.
# 
# ### Desarrollo
# **Funciones.** Se declaran con tipo de retorno, nombre y parámetros. Los parámetros se pasan **por valor** (copia) o **por referencia** con `&` para modificar el original o evitar copias grandes (`const string& s`). Hay sobrecarga y valores por defecto; los **prototipos** permiten usar una función antes de definirla.
# 
# ```cpp
# int sumar(int a, int b) { return a + b; }
# void duplicar(int& x) { x *= 2; }          // modifica el original
# double area(double r, double pi = 3.14159) { return pi * r * r; }
# ```
# 
# #### 💬 Conversación de estudio: «Mi primer programa en C++»
# 
# **Instructora Silvia:** Hoy escribimos tu primer programa. Todo programa en C++ empieza en la función main.
# 
# **Alumno Hugo:** Pongo #include <iostream>, luego int main() y dentro cout << "Hola mundo";.
# 
# **Silvia:** Bien. ¿Y qué hace falta antes de ejecutarlo?
# 
# **Hugo:** Compilarlo, por ejemplo con g++ hola.cpp -o hola. C++ no se interpreta: se traduce a código máquina.
# 
# **Silvia:** ¿Qué tipos de datos básicos conoces?
# 
# **Hugo:** int para enteros, double para decimales, bool para verdadero o falso y string para texto. Y con if, for y while tomo decisiones y repito.
# 
# **Silvia:** Perfecto. Cuando el programa crezca, lo ordenaremos en funciones.
# 
# ### Sintaxis clave
# 
# ```cpp
# tipo f(tipo a) { return …; }
# void
# int& x referencia
# const T& x
# sobrecarga
# ```
# 


ejecutar("cpp", r'''#include <iostream>
using namespace std;

int sumar(int a, int b) { return a + b; }
double sumar(double a, double b) { return a + b; }
void duplicar(int& x) { x *= 2; }
int potencia(int base, int exp = 2) {
    int r = 1;
    for (int i = 0; i < exp; i++) r *= base;
    return r;
}
int main() {
    cout << sumar(2, 3) << " " << sumar(1.5, 2.5) << endl;
    int n = 7; duplicar(n);
    cout << n << endl;
    cout << potencia(3) << " " << potencia(2, 10) << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5 4
# 14
# 9 1024
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre pasar por valor y por referencia?
# 2. ¿Qué es la sobrecarga?
# 3. ¿Qué significa void?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Por valor se copia; por referencia se usa el original
# 2. Funciones con el mismo nombre y distintos parámetros
# 3. Que no devuelve nada
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué símbolo pasa un parámetro por referencia?
# - A) *
# - B) @
# - C) #
# - D) &
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El & indica referencia.
# 
# </details>

# # Bloque CP2

# ## CP2.1 · Arreglos y vector
# 
# ### Explicado fácil
# Un arreglo es una fila de casilleros de tamaño fijo; un vector es una fila elástica que crece cuando hace falta. En la práctica casi siempre usas vector.
# 
# ### Desarrollo
# **Arreglos y `vector`.** `int a[5]` tiene tamaño fijo. `std::vector<T>` es el arreglo dinámico de la biblioteca estándar: `push_back`, `size`, `at(i)`/`v[i]`, `pop_back`, `sort(v.begin(), v.end())`.
# 
# ```cpp
# #include <vector>
# #include <algorithm>
# std::vector<int> v = {4, 1, 3};
# v.push_back(2);
# std::sort(v.begin(), v.end());             // 1 2 3 4
# for (int x : v) std::cout << x << " ";
# ```
# 
# `v[i]` **no verifica** el rango (comportamiento indefinido si te sales); `v.at(i)` lanza una excepción.
# 
# ### Sintaxis clave
# 
# ```cpp
# vector<int> v;
# v.push_back(x)
# v.size()
# v[i]
# sort(v.begin(), v.end())
# for (int x : v)
# ```
# 


ejecutar("cpp", r'''#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;
int main() {
    vector<int> notas = {15, 9, 18};
    notas.push_back(12);
    sort(notas.begin(), notas.end());
    for (int n : notas) cout << n << " ";
    cout << endl << "Tamaño: " << notas.size() << endl;
    int suma = 0;
    for (int n : notas) suma += n;
    cout << "Promedio: " << static_cast<double>(suma) / notas.size() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 9 12 15 18 
# Tamaño: 4
# Promedio: 13.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ventaja tiene vector sobre un arreglo fijo?
# 2. ¿Cómo ordenas un vector v?
# 3. ¿Qué hace v.size()?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cambia de tamaño dinámicamente
# 2. sort(v.begin(), v.end())
# 3. Devuelve el número de elementos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método agrega un elemento al final de un vector?
# - A) add
# - B) append
# - C) insert_end
# - D) push_back
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. push_back agrega al final.
# 
# </details>

# ## CP2.2 · Strings
# 
# ### Explicado fácil
# En C++ moderno el texto se maneja con string, que sabe unirse, cortarse y buscarse solo, a diferencia del antiguo arreglo de caracteres de C.
# 
# ### Desarrollo
# **std::string.** Ofrece `length()`, `substr(pos, n)`, `find(texto)`, `append` o `+`, comparación con `==` y acceso `s[i]`. Se convierte a número con `stoi`, `stod` y a texto con `to_string`. `getline` lee una línea completa. Los strings son **mutables**.
# 
# ```cpp
# std::string s = "Hola, mundo";
# std::cout << s.substr(0, 4) << " " << s.find("mundo") << " " << s.length() << "\n";  // Hola 6 11
# int n = std::stoi("42") + 1;               // 43
# std::string linea; std::getline(std::cin, linea);
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# string s = "hola";
# s.length()
# s.substr(a, n)
# s.find(x)
# s + t
# stoi(s)
# to_string(n)
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <string>
using namespace std;
int main() {
    string s = "Programar en C++";
    cout << s.length() << endl;
    cout << s.substr(0, 9) << endl;
    cout << s.find("C++") << endl;
    string t = s + " es genial";
    cout << t << endl;
    cout << stoi("42") + 8 << " " << to_string(3.5) << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 16
# Programar
# 13
# Programar en C++ es genial
# 50 3.500000
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué función convierte "42" en entero?
# 2. ¿Qué hace substr(0, 5)?
# 3. ¿Qué devuelve find si no encuentra?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. stoi
# 2. Toma 5 caracteres desde la posición 0
# 3. string::npos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué devuelve s.length()?
# - A) El primer carácter
# - B) El número de caracteres
# - C) El último carácter
# - D) La capacidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. length da la cantidad de caracteres.
# 
# </details>

# ## CP2.3 · Punteros y referencias
# 
# ### Explicado fácil
# Un puntero es una nota que dice 'la caja está en tal dirección', no la caja misma. Una referencia es un segundo nombre para la misma caja. Son poderosos y peligrosos: una dirección mal usada puede llevarte a una casa que no existe.
# 
# ### Desarrollo
# **Punteros.** Cada variable vive en una dirección de memoria. `&x` es su dirección; `*p` accede al valor apuntado (*desreferenciar*). Un puntero guarda una dirección; `nullptr` indica «no apunta a nada». Una **referencia** es un alias que no puede ser nula ni cambiar de objeto.
# 
# ```cpp
# int x = 10;
# int* p = &x;       // p apunta a x
# *p = 20;           // x ahora vale 20
# int& r = x;        // r es otro nombre de x
# r++;               // x vale 21
# ```
# 
# Usar un puntero nulo o ya liberado es un error grave; se prefieren referencias y punteros inteligentes.
# 
# ### Sintaxis clave
# 
# ```cpp
# int* p = &x;
# *p = valor
# p == nullptr
# int& r = x;
# &x dirección
# ```
# 


ejecutar("cpp", r'''#include <iostream>
using namespace std;
int main() {
    int x = 10;
    int* p = &x;
    *p = 25;
    cout << x << " " << *p << endl;
    int& r = x;
    r++;
    cout << x << endl;
    int* nulo = nullptr;
    cout << (nulo == nullptr) << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 25 25
# 26
# 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué guarda un puntero?
# 2. ¿Qué es nullptr?
# 3. ¿Qué diferencia hay entre puntero y referencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una dirección de memoria
# 2. Un puntero que no apunta a nada
# 3. La referencia es un alias fijo y no puede ser nula
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador obtiene la dirección de una variable?
# - A) *
# - B) ->
# - C) ::
# - D) &
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. & da la dirección; * accede al valor.
# 
# </details>

# ## CP2.4 · Memoria dinámica y smart pointers
# 
# ### Explicado fácil
# Pedir memoria dinámica es alquilar un cuarto: tú decides cuándo devolver la llave. Si olvidas devolverla, se pierde (fuga de memoria). Los smart pointers devuelven la llave automáticamente.
# 
# ### Desarrollo
# **Memoria dinámica.** `new` reserva en el *heap* y `delete` libera. Olvidar `delete` causa **fugas**; un `delete` doble provoca fallos. C++ moderno usa **RAII** y punteros inteligentes: `unique_ptr` (un dueño) y `shared_ptr` (varios dueños con conteo), creados con `make_unique` y `make_shared`; se liberan solos al salir del ámbito.
# 
# ```cpp
# #include <memory>
# auto p = std::make_unique<int>(5);         // sin delete manual
# auto q = std::make_shared<std::string>("hola");
# ```
# 
# **Regla:** evita `new`/`delete` manuales.
# 
# ### Sintaxis clave
# 
# ```cpp
# new / delete
# unique_ptr<T> p = make_unique<T>(…)
# shared_ptr
# RAII
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <memory>
using namespace std;
struct Caja { int valor; Caja(int v) : valor(v) { cout << "crear " << v << endl; } ~Caja() { cout << "destruir " << valor << endl; } };
int main() {
    {
        auto c = make_unique<Caja>(1);
        cout << c->valor << endl;
    }
    cout << "fuera del bloque" << endl;
    auto a = make_shared<Caja>(2);
    auto b = a;
    cout << a.use_count() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# crear 1
# 1
# destruir 1
# fuera del bloque
# crear 2
# 2
# destruir 2
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una fuga de memoria?
# 2. ¿Qué función crea un unique_ptr?
# 3. ¿Qué significa RAII?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Memoria reservada que nunca se libera
# 2. make_unique
# 3. Los recursos se liberan automáticamente al salir de su ámbito
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué puntero inteligente tiene un único dueño?
# - A) raw_ptr
# - B) shared_ptr
# - C) unique_ptr
# - D) weak_ptr
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. unique_ptr no se puede copiar: un solo dueño.
# 
# </details>

# ## CP2.5 · Estructuras y enumeraciones
# 
# ### Explicado fácil
# Una estructura es una ficha que junta varios datos de distinto tipo: nombre, edad y altura de una persona.
# 
# ### Desarrollo
# **struct.** Agrupa datos relacionados con campos públicos por defecto. Se inicializa con llaves y se accede con punto (`p.nombre`) o flecha (`ptr->nombre`) si es puntero. **enum class** define constantes con nombre sin conflictos.
# 
# ```cpp
# struct Persona { std::string nombre; int edad; };
# Persona p{"Ana", 20};
# Persona* q = &p;
# std::cout << p.nombre << " " << q->edad << "\n";
# enum class Color { Rojo, Verde };
# std::vector<Persona> tabla;                // una tabla de registros
# ```
# 
# La única diferencia entre `struct` y `class` es la visibilidad por defecto (pública vs privada).
# 
# #### 💬 Conversación de estudio: «Memoria: el corazón de C++»
# 
# **Mentor Rodolfo:** Un arreglo clásico tiene tamaño fijo; un vector crece cuando le agregas elementos.
# 
# **Alumna Karen:** ¿Y qué es un puntero?
# 
# **Rodolfo:** Una variable que guarda la dirección de memoria de otra. Si p apunta a x, *p es el valor de x. Una referencia es otro nombre para la misma variable.
# 
# **Karen:** ¿Y si reservo memoria con new?
# 
# **Rodolfo:** Debes liberarla con delete; si te olvidas, hay una fuga de memoria, y si la usas después de liberarla, un error grave.
# 
# **Karen:** Eso asusta.
# 
# **Rodolfo:** Por eso hoy se usan punteros inteligentes, como unique_ptr, que liberan la memoria solos al terminar su alcance.
# 
# ### Sintaxis clave
# 
# ```cpp
# struct Persona { string nombre; int edad; };
# p.nombre
# ptr->nombre
# enum class Color { Rojo, Verde }
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <vector>
#include <string>
using namespace std;
struct Persona { string nombre; int edad; };
enum class Nivel { Bajo, Medio, Alto };
int main() {
    vector<Persona> grupo = {{"Ana", 28}, {"Luis", 35}, {"Sofía", 30}};
    int total = 0;
    for (const auto& p : grupo) { cout << p.nombre << " " << p.edad << endl; total += p.edad; }
    cout << "Edad media: " << total / grupo.size() << endl;
    Nivel n = Nivel::Medio;
    cout << (n == Nivel::Medio ? "Nivel medio" : "otro") << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28
# Luis 35
# Sofía 30
# Edad media: 31
# Nivel medio
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve struct?
# 2. ¿Qué ventaja da enum class?
# 3. ¿Cómo accedes a un campo de una struct p?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para agrupar datos relacionados
# 2. Constantes con nombre sin conflictos
# 3. p.campo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador accede a un campo mediante un puntero?
# - A) &
# - B) .
# - C) ->
# - D) ::
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La flecha -> accede a miembros desde un puntero.
# 
# </details>

# # Bloque CP3

# ## CP3.1 · Clases y objetos
# 
# ### Explicado fácil
# Una clase es el plano de una casa y los objetos son las casas. Los datos privados son lo que está dentro de las paredes: se accede solo por las puertas que tú definas.
# 
# ### Desarrollo
# **Clases.** Agrupan atributos y funciones miembro; pueden ser `public`, `private` o `protected` (por defecto, privados en `class`). El **constructor** inicializa y el **destructor** libera recursos. Se recomiendan la **lista de inicialización** y los métodos `const` que no modifican el objeto. Declaración en `.h`, implementación en `.cpp`.
# 
# ```cpp
# class Cuenta {
#     double saldo_;
# public:
#     explicit Cuenta(double s) : saldo_(s) {}
#     double saldo() const { return saldo_; }
#     void depositar(double m) { saldo_ += m; }
# };
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# class A { private: … public: A(…); ~A(); tipo metodo() const; };
# this
# lista de inicialización
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <string>
using namespace std;
class Cuenta {
private:
    string titular;
    double saldo;
public:
    Cuenta(string t, double s = 0) : titular(t), saldo(s) {}
    void depositar(double m) { if (m > 0) saldo += m; }
    bool retirar(double m) { if (m > saldo) return false; saldo -= m; return true; }
    double getSaldo() const { return saldo; }
};
int main() {
    Cuenta c("Ana", 100);
    c.depositar(50);
    cout << c.retirar(30) << " " << c.retirar(500) << " " << c.getSaldo() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 0 120
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un constructor?
# 2. ¿Para qué sirve el destructor?
# 3. ¿Qué significa un método const?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una función que inicializa el objeto
# 2. Para liberar recursos al destruir el objeto
# 3. Que no modifica el objeto
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué modificador oculta un miembro fuera de la clase?
# - A) virtual
# - B) public
# - C) private
# - D) static
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. private restringe el acceso a la clase.
# 
# </details>

# ## CP3.2 · Herencia y polimorfismo (virtual)
# 
# ### Explicado fácil
# Un hijo hereda rasgos del padre. virtual permite que, aunque hables con el objeto a través del 'padre', se ejecute la versión del hijo verdadero: llamas 'animal' y responde el perro.
# 
# ### Desarrollo
# **Polimorfismo.** `class Hija : public Padre` hereda. El método del padre se declara `virtual` y el de la hija `override`; se usa mediante punteros o referencias al padre. Una función virtual pura (`= 0`) hace la clase **abstracta**. El **destructor del padre debe ser `virtual`** si se borran objetos mediante un puntero al padre.
# 
# ```cpp
# struct Figura { virtual double area() const = 0; virtual ~Figura() = default; };
# struct Circulo : Figura {
#     double r; explicit Circulo(double r) : r(r) {}
#     double area() const override { return 3.14159 * r * r; }
# };
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# class H : public P
# virtual
# override
# virtual void f() = 0;
# destructor virtual
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <memory>
#include <vector>
using namespace std;
class Animal {
public:
    virtual string sonido() const { return "..."; }
    virtual ~Animal() = default;
};
class Perro : public Animal { public: string sonido() const override { return "Guau"; } };
class Gato : public Animal { public: string sonido() const override { return "Miau"; } };
int main() {
    vector<unique_ptr<Animal>> zoo;
    zoo.push_back(make_unique<Perro>());
    zoo.push_back(make_unique<Gato>());
    zoo.push_back(make_unique<Animal>());
    for (const auto& a : zoo) cout << a->sonido() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Guau
# Miau
# ...
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una clase abstracta?
# 2. ¿Para qué sirve override?
# 3. ¿Por qué el destructor del padre debe ser virtual?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una con funciones virtuales puras; no se puede instanciar
# 2. Para indicar y verificar que se sobrescribe un método virtual
# 3. Para liberar bien los objetos hijos mediante un puntero al padre
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra activa el polimorfismo en el método del padre?
# - A) final
# - B) static
# - C) virtual
# - D) const
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. virtual permite que se ejecute la versión del hijo.
# 
# </details>

# ## CP3.3 · Plantillas (templates)
# 
# ### Explicado fácil
# Una plantilla es un molde universal: escribes la función una vez y sirve para enteros, decimales o texto, como una receta de masa que funciona con cualquier relleno.
# 
# ### Desarrollo
# **Plantillas.** `template <typename T>` define funciones o clases **genéricas** que el compilador especializa para cada tipo usado; se evita duplicar código. `vector` y `map` son plantillas. Con C++20, los **conceptos** restringen qué tipos se aceptan.
# 
# ```cpp
# template <typename T>
# T mayor(T a, T b) { return a > b ? a : b; }
# mayor(3, 7);        // int
# mayor(2.5, 1.5);    // double
# template <typename T> class Caja { T valor; public: Caja(T v) : valor(v) {} T get() const { return valor; } };
# ```
# 
# Los errores de plantillas son largos de leer; empieza con ejemplos simples.
# 
# ### Sintaxis clave
# 
# ```cpp
# template <typename T> T f(T a, T b)
# vector<int>
# clase genérica template <typename T> class Caja
# ```
# 


ejecutar("cpp", r'''#include <iostream>
using namespace std;
template <typename T>
T maximo(T a, T b) { return a > b ? a : b; }
template <typename T>
class Caja {
    T valor;
public:
    Caja(T v) : valor(v) {}
    T get() const { return valor; }
};
int main() {
    cout << maximo(3, 7) << " " << maximo(2.5, 1.5) << " " << maximo(string("pera"), string("uva")) << endl;
    Caja<int> a(5); Caja<string> b("hola");
    cout << a.get() << " " << b.get() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 7 2.5 uva
# 5 hola
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué ventaja tienen las plantillas?
# 2. ¿Es vector<int> una plantilla?
# 3. ¿Quién genera el código para cada tipo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Escribir código una vez para muchos tipos
# 2. Sí, vector es una clase genérica
# 3. El compilador
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra declara una plantilla?
# - A) class only
# - B) generic
# - C) template
# - D) typename only
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. template <typename T> inicia una plantilla.
# 
# </details>

# ## CP3.4 · STL: map, set y algoritmos
# 
# ### Explicado fácil
# La STL es una caja de herramientas lista: contenedores para guardar datos (como map, la agenda de contactos) y algoritmos para ordenar, buscar y contar sin escribir bucles a mano.
# 
# ### Desarrollo
# **STL.** Contenedores: `vector`, `list`, `map` (clave–valor ordenado), `unordered_map` (más rápido, sin orden), `set`, `queue`. Los algoritmos de `<algorithm>` trabajan con iteradores: `sort`, `find`, `count`, `accumulate`, `max_element`, `transform`. Las **lambdas** `[](int x){ return x > 3; }` personalizan el comportamiento.
# 
# ```cpp
# std::map<std::string, int> edades{{"Ana", 20}, {"Luis", 25}};
# std::vector<int> v = {1, 5, 3, 8};
# int n = std::count_if(v.begin(), v.end(), [](int x){ return x > 3; });   // 2
# ```
# 
# Para elegir contenedor piensa en cómo accederás: por posición, por clave, ordenado o no.
# 
# ### Sintaxis clave
# 
# ```cpp
# map<K,V>
# unordered_map
# set
# sort
# find
# count_if
# accumulate
# lambda [](…){…}
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <map>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
int main() {
    map<string, int> stock = {{"laptop", 5}, {"mouse", 20}};
    stock["silla"] = 8;
    for (const auto& [nombre, cant] : stock) cout << nombre << ": " << cant << endl;
    vector<int> v = {5, 3, 8, 1, 9};
    sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
    for (int x : v) cout << x << " ";
    cout << endl;
    cout << accumulate(v.begin(), v.end(), 0) << " " << count_if(v.begin(), v.end(), [](int x) { return x > 4; }) << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# laptop: 5
# mouse: 20
# silla: 8
# 9 8 5 3 1 
# 26 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace sort con una lambda?
# 2. ¿Qué es un iterador?
# 3. ¿Qué diferencia hay entre map y unordered_map?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ordena con el criterio personalizado
# 2. Un objeto que recorre un contenedor (begin, end)
# 3. map mantiene orden; unordered_map es más rápido sin orden
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué contenedor asocia claves con valores?
# - A) map
# - B) vector
# - C) set
# - D) stack
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. map guarda pares clave-valor.
# 
# </details>

# ## CP3.5 · Proyecto: gestor de calificaciones
# 
# ### Explicado fácil
# Juntas clases, vectores y algoritmos: una pequeña aplicación que guarda alumnos, calcula promedios y muestra el mejor. Es el tipo de ejercicio con el que se aprende C++ de verdad.
# 
# ### Desarrollo
# **Estructura del proyecto.** Entidades con clases (`Alumno`), contenedores (`vector`) y algoritmos para procesar. Se separan interfaz y lógica, se usan `const` y referencias para eficiencia, se **validan** los datos de entrada y se compila con advertencias (`-Wall -Wextra`). Para proyectos mayores: **CMake** y pruebas con **GoogleTest**.
# 
# ```cpp
# struct Alumno { std::string nombre; double nota; };
# double promedio(const std::vector<Alumno>& v) {
#     double s = 0; for (const auto& a : v) s += a.nota;
#     return v.empty() ? 0 : s / v.size();
# }
# ```
# 
# #### 💬 Conversación de estudio: «Objetos y STL»
# 
# **Profesora Lidia:** Una clase agrupa datos y funciones. Herencia y polimorfismo permiten que Animal tenga un método virtual hablar() y Perro lo redefina.
# 
# **Alumno Esteban:** ¿Y las plantillas?
# 
# **Lidia:** Permiten escribir una función o clase para varios tipos. Y la STL trae contenedores como vector, map y set y algoritmos como sort.
# 
# **Esteban:** Para el gestor de calificaciones usaría un map de nombre a nota.
# 
# **Lidia:** Exacto.
# 
# ### Sintaxis clave
# 
# ```cpp
# class Alumno
# vector<Alumno>
# algoritmos
# -Wall -Wextra
# CMake
# GoogleTest
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <numeric>
using namespace std;
class Alumno {
    string nombre; vector<double> notas;
public:
    Alumno(string n, vector<double> ns) : nombre(n), notas(ns) {}
    string getNombre() const { return nombre; }
    double promedio() const { return accumulate(notas.begin(), notas.end(), 0.0) / notas.size(); }
};
int main() {
    vector<Alumno> curso = { {"Ana", {18, 16, 17}}, {"Luis", {12, 14, 13}}, {"Sofía", {19, 20, 18}} };
    auto mejor = max_element(curso.begin(), curso.end(), [](const Alumno& a, const Alumno& b) { return a.promedio() < b.promedio(); });
    for (const auto& a : curso) cout << a.getNombre() << ": " << a.promedio() << endl;
    cout << "Mejor: " << mejor->getNombre() << endl;
    return 0;
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana: 17
# Luis: 13
# Sofía: 19
# Mejor: Sofía
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué herramienta se usa para construir proyectos C++ grandes?
# 2. ¿Qué framework se usa para pruebas?
# 3. ¿Por qué usar const y referencias?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. CMake
# 2. GoogleTest
# 3. Para evitar copias y proteger datos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué bandera activa más advertencias del compilador?
# - A) -std
# - B) -O3
# - C) -Wall
# - D) -o
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. -Wall activa advertencias comunes.
# 
# </details>

# # Bloque CP4

# ## CP4.1 · Punteros inteligentes y RAII
# 
# ### Explicado fácil
# RAII es la regla 'quien abre, cierra': un objeto toma un recurso al nacer y lo devuelve solo al morir. Los punteros inteligentes aplican esa idea a la memoria, así no olvidas liberarla.
# 
# ### Desarrollo
# **RAII.** Liga la vida de un recurso (memoria, archivo, *mutex*) a la de un objeto: se adquiere en el constructor y se libera en el destructor. `unique_ptr` tiene un único dueño y no se copia (se mueve con `std::move`); `shared_ptr` cuenta referencias; `weak_ptr` observa sin poseer y evita ciclos. **Regla de cero:** si usas tipos RAII no necesitas escribir destructor ni copia.
# 
# ```cpp
# auto a = std::make_unique<int>(5);
# auto b = std::move(a);                 // a queda vacío
# std::weak_ptr<int> w;                  // no cuenta como dueño
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# unique_ptr
# shared_ptr
# weak_ptr
# make_unique
# std::move
# RAII
# regla de cero
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <memory>
struct Recurso {
    Recurso() { std::cout << "abre\n"; }
    ~Recurso() { std::cout << "cierra\n"; }
};
int main() {
    {
        auto r = std::make_unique<Recurso>();
        std::cout << "usando\n";
    }
    auto a = std::make_shared<int>(7);
    auto b = a;
    std::cout << *a << " refs=" << a.use_count() << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# abre
# usando
# cierra
# 7 refs=2
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significa RAII?
# 2. ¿Para qué sirve weak_ptr?
# 3. ¿Qué función crea un unique_ptr?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El recurso se adquiere en el constructor y se libera en el destructor
# 2. Para observar sin aumentar el conteo y evitar ciclos
# 3. make_unique
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué puntero inteligente tiene un único dueño?
# - A) auto_ptr
# - B) shared_ptr
# - C) unique_ptr
# - D) weak_ptr
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. unique_ptr no se puede copiar.
# 
# </details>

# ## CP4.2 · Plantillas (templates)
# 
# ### Explicado fácil
# Una plantilla es un molde de galletas: escribes la forma una vez y el compilador fabrica una versión para cada tipo (int, double, string).
# 
# ### Desarrollo
# **Plantillas avanzadas.** Funciones y clases genéricas resueltas **en compilación**; se pueden **especializar**. C++20 añade **conceptos**: `template<std::integral T>`. Las plantillas **variádicas** aceptan cantidad variable de argumentos; `if constexpr` elige código en compilación.
# 
# ```cpp
# template <std::integral T>
# T doble(T x) { return x * 2; }
# template <typename... Args>
# auto suma(Args... a) { return (a + ...); }     // pliegue
# ```
# 
# **Ventaja:** rendimiento sin coste en ejecución. **Costo:** tiempos de compilación y mensajes de error largos.
# 
# ### Sintaxis clave
# 
# ```cpp
# template<typename T>
# especialización
# concepts
# plantillas variádicas
# if constexpr
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <concepts>
template <std::integral T>
T cuadrado(T x) { return x * x; }
template <typename T, typename... Resto>
T sumar(T a, Resto... r) { return (a + ... + r); }
int main() {
    std::cout << cuadrado(7) << "\n";
    std::cout << sumar(1, 2, 3, 4) << " " << sumar(1.5, 2.5) << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 49
# 10 4
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué son los concepts?
# 2. ¿Qué hace if constexpr?
# 3. ¿Qué ventaja tiene una plantilla?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Restricciones sobre los tipos de una plantilla
# 2. Elige una rama en compilación
# 3. Genericidad sin costo en ejecución
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuándo se resuelven las plantillas?
# - A) En ejecución
# - B) Al enlazar solamente
# - C) Nunca
# - D) En compilación
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El compilador genera el código para cada tipo.
# 
# </details>

# ## CP4.3 · STL: contenedores y algoritmos
# 
# ### Explicado fácil
# La STL es una caja de herramientas lista: vector para listas, map para diccionarios y algoritmos como sort o find que funcionan con todos.
# 
# ### Desarrollo
# **Contenedores.** `vector`, `array`, `list`, `deque`, `map`/`unordered_map`, `set`/`unordered_set`, `priority_queue`. Los **iteradores** unen contenedores y algoritmos.
# 
# | Operación | Costo |
# |---|---|
# | acceso a `vector` | $O(1)$ |
# | búsqueda en `map` | $O(\log n)$ |
# | búsqueda en `unordered_map` | $O(1)$ promedio |
# 
# Algoritmos de `<algorithm>`: `sort`, `find_if`, `transform`, `accumulate`, `count_if`. C++20 **ranges** componen con `|`:
# 
# ```cpp
# auto r = v | std::views::filter([](int x){ return x % 2 == 0; })
#            | std::views::transform([](int x){ return x * x; });
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# vector
# unordered_map
# sort
# find_if
# accumulate
# transform
# ranges
# ```
# 


ejecutar("cpp", r'''#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <vector>
int main() {
    std::vector<int> v{5, 2, 9, 1, 7};
    std::ranges::sort(v);
    for (int x : v) std::cout << x << " ";
    std::cout << "\n";
    std::cout << std::accumulate(v.begin(), v.end(), 0) << "\n";
    auto pares_cuad = v | std::views::filter([](int x) { return x % 2 == 1; }) | std::views::transform([](int x) { return x * x; });
    for (int x : pares_cuad) std::cout << x << " ";
    std::cout << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 2 5 7 9 
# 24
# 1 25 49 81 
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace std::accumulate?
# 2. ¿Qué une contenedores y algoritmos?
# 3. ¿Qué es un range view?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Suma o combina los elementos de un rango
# 2. Los iteradores
# 3. Una vista perezosa sobre una secuencia
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué complejidad tiene buscar en un unordered_map?
# - A) O(1) promedio
# - B) O(n)
# - C) O(log n)
# - D) O(n²)
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Usa tabla hash.
# 
# </details>

# ## CP4.4 · Semántica de movimiento y la regla de cinco
# 
# ### Explicado fácil
# Mover es mudar el contenido de una caja a otra sin copiar cosa por cosa: más rápido y barato cuando el original ya no se usará.
# 
# ### Desarrollo
# **Movimiento.** Un *lvalue* tiene nombre y dirección; un *rvalue* es temporal. `T&&` (referencia rvalue) permite el constructor y la asignación **por movimiento**, que «roba» los recursos en lugar de copiarlos. `std::move` solo **convierte** en rvalue (no mueve por sí mismo).
# 
# **Regla de cinco:** si defines destructor, constructor de copia, asignación por copia, constructor de movimiento o asignación por movimiento, probablemente debes definir los cinco. Además, el compilador aplica **RVO**: al devolver un local no copia nada.
# 
# ```cpp
# std::vector<int> a(1000), b = std::move(a);   // b toma el buffer; a queda vacío
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# lvalue / rvalue
# T&&
# std::move
# std::forward
# regla de cinco
# RVO
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <string>
#include <utility>
#include <vector>
int main() {
    std::string a = "una cadena bastante larga para evitar optimizaciones pequeñas";
    std::string b = std::move(a);
    std::cout << "a vacía: " << std::boolalpha << a.empty() << "\n";
    std::cout << "b: " << b.size() << " caracteres\n";
    std::vector<std::string> v;
    v.push_back(std::move(b));
    std::cout << v.size() << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# a vacía: true
# b: 62 caracteres
# 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un rvalue?
# 2. ¿Qué dice la regla de cero?
# 3. ¿Para qué sirve std::forward?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un valor temporal sin nombre
# 2. Usa tipos RAII y no escribas los cinco especiales
# 3. Para reenviar argumentos conservando su categoría
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace realmente std::move?
# - A) Libera memoria
# - B) Convierte a rvalue para permitir el movimiento
# - C) Elimina el objeto
# - D) Copia
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es solo un cast; el movimiento lo hace el constructor.
# 
# </details>

# ## CP4.5 · Lambdas, std::function y programación funcional
# 
# ### Explicado fácil
# Una lambda es una función pequeña sin nombre que escribes justo donde la necesitas y que puede 'capturar' variables de su alrededor.
# 
# ### Desarrollo
# **Lambdas.** Sintaxis `[captura](parámetros) -> retorno { cuerpo }`. Capturas: `[=]` por copia, `[&]` por referencia, `[x, &y]` mixtas, `[this]`. Las lambdas genéricas usan `auto` en los parámetros. `std::function` guarda cualquier invocable (con costo); las plantillas son más rápidas.
# 
# ```cpp
# int umbral = 3;
# auto mayor = [umbral](int x){ return x > umbral; };
# std::function<int(int)> f = [](int x){ return x + 1; };
# auto suma = [](auto a, auto b){ return a + b; };
# ```
# 
# Se usan con algoritmos, hilos y *callbacks*.
# 
# #### 💬 Conversación de estudio: «C++ moderno»
# 
# **Ingeniero Marcelo:** RAII significa que un recurso se adquiere en el constructor y se libera en el destructor, sin importar cómo termine la función.
# 
# **Becaria Daniela:** Entonces un archivo o un mutex se cierran solos aunque haya una excepción.
# 
# **Marcelo:** Exacto. Eso es lo que hacen unique_ptr y lock_guard. Ahora, ¿qué problema tiene copiar un vector enorme?
# 
# **Daniela:** Es lento. Con semántica de movimiento, std::move transfiere los recursos en vez de copiarlos.
# 
# **Marcelo:** Bien; de ahí viene la regla de cinco. Y para algoritmos de la STL, usamos lambdas: sort(v.begin(), v.end(), [](int a, int b){ return a > b; });
# 
# **Daniela:** Que ordena de mayor a menor sin escribir una función aparte.
# 
# ### Sintaxis clave
# 
# ```cpp
# [captura](params){…}
# [=]
# [&]
# auto en parámetros
# std::function
# std::bind
# ```
# 


ejecutar("cpp", r'''#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>
int main() {
    int umbral = 10;
    std::vector<int> v{4, 12, 7, 20, 15};
    int n = std::count_if(v.begin(), v.end(), [umbral](int x) { return x > umbral; });
    std::cout << n << "\n";
    auto sumar = [](auto a, auto b) { return a + b; };
    std::cout << sumar(2, 3) << " " << sumar(1.5, 2.0) << "\n";
    std::function<int(int)> fact = [&](int k) { return k <= 1 ? 1 : k * fact(k - 1); };
    std::cout << fact(5) << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 3
# 5 3.5
# 120
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una lambda genérica?
# 2. ¿Cuándo es std::function más lenta?
# 3. ¿Qué hace count_if?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una con parámetros auto
# 2. Por el borrado de tipo y posible asignación dinámica
# 3. Cuenta los elementos que cumplen una condición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa [&] en una lambda?
# - A) Captura por referencia
# - B) Captura por copia
# - C) Sin captura
# - D) Captura this
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El & indica referencia.
# 
# </details>

# # Bloque CP5

# ## CP5.1 · Concurrencia: hilos, mutex y atómicos
# 
# ### Explicado fácil
# Varios cocineros en la misma cocina: si dos tocan la misma olla a la vez, sale un desastre. El mutex es el candado de la olla.
# 
# ### Desarrollo
# **Concurrencia.** `std::thread` (o `std::jthread` en C++20, que se une solo), `std::mutex` con `lock_guard`/`scoped_lock`, `std::atomic` para contadores sin candado, `condition_variable` para esperar eventos, `std::async`/`future` para resultados diferidos.
# 
# ```cpp
# std::atomic<int> contador{0};
# std::vector<std::jthread> hilos;
# for (int i = 0; i < 4; i++) hilos.emplace_back([&]{ for (int j = 0; j < 1000; j++) contador++; });
# // al salir del ámbito se unen; contador == 4000
# ```
# 
# **Peligros:** carreras de datos (comportamiento indefinido), *deadlocks* (adquirir siempre en el mismo orden) y falsa compartición. Herramienta: **ThreadSanitizer** (`-fsanitize=thread`).
# 
# ### Sintaxis clave
# 
# ```cpp
# std::thread
# jthread
# mutex
# lock_guard
# atomic
# condition_variable
# async
# ThreadSanitizer
# ```
# 


ejecutar("cpp", r'''#include <atomic>
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>
int main() {
    std::atomic<int> a{0};
    int b = 0;
    std::mutex m;
    std::vector<std::thread> hs;
    for (int i = 0; i < 4; i++)
        hs.emplace_back([&] {
            for (int k = 0; k < 10000; k++) {
                a++;
                std::lock_guard<std::mutex> g(m);
                b++;
            }
        });
    for (auto& h : hs) h.join();
    std::cout << a << " " << b << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 40000 40000
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve lock_guard?
# 2. ¿Qué es un deadlock?
# 3. ¿Qué ventaja tiene std::atomic?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para bloquear un mutex con RAII
# 2. Hilos que se esperan mutuamente para siempre
# 3. Operaciones seguras entre hilos sin mutex
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta detecta carreras de datos?
# - A) Valgrind massif
# - B) gprof
# - C) clang-format
# - D) ThreadSanitizer
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. -fsanitize=thread.
# 
# </details>

# ## CP5.2 · Rendimiento: caché, perfiles y optimización
# 
# ### Explicado fácil
# El procesador es veloz, pero la memoria es lenta. Programas rápidos recorren datos en orden y juntos, para que el procesador no espere.
# 
# ### Desarrollo
# **Primero medir:** `perf`, VTune, `gprof`, `valgrind --tool=callgrind`, Google Benchmark.
# 
# **Principios.** Localidad de caché (estructura de arreglos *SoA* frente a arreglo de estructuras *AoS*); evitar asignaciones dinámicas en bucles calientes; `reserve`; pasar por `const&` los tipos grandes; usar vectores en lugar de listas enlazadas; `string_view` y `span` para no copiar. Banderas: `-O2`/`-O3`, LTO y PGO.
# 
# ```cpp
# std::vector<int> v; v.reserve(1'000'000);          // evita reasignaciones
# for (int i = 0; i < 1'000'000; i++) v.push_back(i);
# ```
# 
# ### Sintaxis clave
# 
# ```cpp
# perf
# Google Benchmark
# localidad de caché
# SoA / AoS
# reserve
# string_view
# -O3
# LTO
# PGO
# ```
# 


ejecutar("cpp", r'''#include <chrono>
#include <iostream>
#include <vector>
int main() {
    const int N = 2000;
    std::vector<int> m(N * N, 1);
    long long s1 = 0, s2 = 0;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) s1 += m[i * N + j];
    for (int j = 0; j < N; j++) for (int i = 0; i < N; i++) s2 += m[i * N + j];
    std::cout << s1 << " " << s2 << "\n";
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 4000000 4000000
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace vector::reserve?
# 2. ¿Qué es string_view?
# 3. ¿Qué es PGO?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Reserva capacidad para evitar reasignaciones
# 2. Una vista de solo lectura sin copiar
# 3. Optimización guiada por perfiles
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué recorrido de una matriz es más amigable con la caché?
# - A) Aleatorio
# - B) Por filas (memoria contigua)
# - C) Diagonal
# - D) Por columnas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los datos contiguos se leen de la caché.
# 
# </details>

# ## CP5.3 · Sistemas de build: CMake, sanitizers y paquetes
# 
# ### Explicado fácil
# Un proyecto grande necesita una receta automática para compilarse igual en cualquier computador. CMake es esa receta.
# 
# ### Desarrollo
# **CMake.** Describe objetivos (`add_executable`, `add_library`), propiedades (`target_include_directories`, `target_link_libraries`, `target_compile_features`) y opciones. Generadores: Ninja, Make, Visual Studio. Paquetes: `vcpkg`, `Conan`, `FetchContent`.
# 
# ```cmake
# cmake_minimum_required(VERSION 3.20)
# project(app CXX)
# add_executable(app main.cpp)
# target_compile_features(app PRIVATE cxx_std_20)
# target_compile_options(app PRIVATE -Wall -Wextra)
# ```
# 
# **Calidad:** advertencias (`-Wall -Wextra -Werror`), `clang-tidy`, `cppcheck`, **sanitizers** (`-fsanitize=address,undefined`), `ccache` para compilar más rápido.
# 
# ### Sintaxis clave
# 
# ```cpp
# CMakeLists.txt
# target_link_libraries
# Ninja
# vcpkg
# Conan
# clang-tidy
# -fsanitize
# ccache
# ```
# 


ejecutar("cpp", r'''cmake_minimum_required(VERSION 3.20)
project(app CXX)
set(CMAKE_CXX_STANDARD 20)
add_library(nucleo src/nucleo.cpp)
target_include_directories(nucleo PUBLIC include)
add_executable(app src/main.cpp)
target_link_libraries(app PRIVATE nucleo)
target_compile_options(app PRIVATE -Wall -Wextra -fsanitize=address,undefined)
''')


# ### Ejercicios
# 1. ¿Qué es vcpkg?
# 2. ¿Qué hace clang-tidy?
# 3. ¿Qué opción trata las advertencias como errores?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un gestor de paquetes de C++
# 2. Análisis estático y sugerencias de modernización
# 3. -Werror
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué detecta AddressSanitizer?
# - A) Lentitud de red
# - B) Errores de memoria como desbordes y uso tras liberar
# - C) Hilos
# - D) Errores de ortografía
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Detecta accesos inválidos a memoria.
# 
# </details>

# ## CP5.4 · Pruebas, excepciones y seguridad
# 
# ### Explicado fácil
# En C++, un fallo de memoria no avisa: corrompe todo en silencio. Por eso un senior usa pruebas, herramientas y reglas claras de seguridad.
# 
# ### Desarrollo
# **Pruebas.** GoogleTest o Catch2; *mocks* con GoogleMock; *fuzzing* con libFuzzer. **Excepciones:** `throw`/`try`/`catch`; garantías (básica, fuerte, sin lanzar); `noexcept` en movimientos y destructores; RAII hace seguro el código ante excepciones. Alternativas: `std::optional`, `std::expected` (C++23), códigos de error.
# 
# ```cpp
# TEST(Calc, Suma) { EXPECT_EQ(sumar(2, 3), 5); }
# std::optional<int> buscar(const std::vector<int>& v, int x);
# ```
# 
# **Seguridad:** evitar punteros crudos y aritmética de punteros, usar `span`, comprobar límites y seguir las **C++ Core Guidelines**.
# 
# ### Sintaxis clave
# 
# ```cpp
# GoogleTest
# Catch2
# fuzzing
# noexcept
# std::optional
# std::expected
# span
# Core Guidelines
# ```
# 


ejecutar("cpp", r'''#include <iostream>
#include <optional>
#include <stdexcept>
#include <vector>
std::optional<int> dividir(int a, int b) {
    if (b == 0) return std::nullopt;
    return a / b;
}
int main() {
    std::cout << dividir(10, 2).value_or(-1) << " " << dividir(1, 0).value_or(-1) << "\n";
    std::vector<int> v{1, 2, 3};
    try { std::cout << v.at(10); }
    catch (const std::out_of_range&) { std::cout << "fuera de rango\n"; }
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5 -1
# fuera de rango
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve optional?
# 2. ¿Qué es el comportamiento indefinido?
# 3. ¿Qué es el fuzzing?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para valores que pueden no existir
# 2. Código sin resultado garantizado por el estándar
# 3. Probar con entradas aleatorias para encontrar fallos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método comprueba límites en un vector?
# - A) data()
# - B) operator[]
# - C) at()
# - D) front()
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. at() lanza std::out_of_range.
# 
# </details>

# ## CP5.5 · Diseño de software y estándares modernos
# 
# ### Explicado fácil
# Un senior de C++ no usa todas las funciones del lenguaje, sino las adecuadas: código simple, seguro y fácil de mantener.
# 
# ### Desarrollo
# **Diseño.** SOLID, composición sobre herencia, interfaces pequeñas, polimorfismo **estático** (plantillas, CRTP, concepts) frente al **dinámico** (`virtual`), `pimpl` para estabilidad binaria e inyección de dependencias.
# 
# **Estándares modernos (C++20/23).** Módulos, *coroutines*, *ranges*, `std::format`, `std::span`, `std::expected`, `std::print`.
# 
# **Interoperabilidad.** API de C estable (`extern "C"`), `pybind11` para Python, FFI. En proyectos de equipo: versionado semántico, integración continua y revisión de código.
# 
# #### 💬 Conversación de estudio: «C++ en producción»
# 
# **Arquitecto Gonzalo:** Dos hilos escriben la misma variable. ¿Qué pasa?
# 
# **Ingeniera Lucía:** Una condición de carrera. Se protege con un mutex o se usa std::atomic.
# 
# **Gonzalo:** ¿Y para rendimiento?
# 
# **Lucía:** Medir con un profiler, cuidar la localidad de caché y no optimizar a ciegas. Con CMake construyo el proyecto, con sanitizers detecto errores de memoria y con pruebas me protejo de regresiones.
# 
# ### Fórmulas y reglas
# 
# ```cpp
# SOLID
# CRTP
# pimpl
# módulos
# coroutines
# std::format
# extern "C"
# pybind11
# semver
# ```
# 

# ### Otro ejemplo
# 
# ```
# Checklist de revisión de código C++:
# ☐ ¿Algún new/delete o puntero crudo con dueño?
# ☐ ¿Parámetros grandes por const&, pequeños por valor?
# ☐ ¿Constructores explicit y miembros const donde corresponde?
# ☐ ¿Comprobación de límites y entradas?
# ☐ ¿Pruebas, sanitizers y clang-tidy limpios?
# ☐ ¿La interfaz pública es mínima y documentada?
# ```

# ### Ejercicios
# 1. ¿Para qué sirve pimpl?
# 2. ¿Qué aportan las coroutines?
# 3. ¿Qué es extern "C"?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ocultar detalles de implementación y estabilizar el ABI
# 2. Programación asíncrona y generadores con sintaxis lineal
# 3. Una interfaz con enlace C estable
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué idioma usa polimorfismo estático?
# - A) goto
# - B) CRTP o plantillas
# - C) macro
# - D) virtual
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Se resuelve en compilación.
# 
# </details>
