#!/usr/bin/env python
# coding: utf-8

# # Go
# 
# Simple y veloz: slices, mapas, structs, interfaces, concurrencia con goroutines y servidores web. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **GO1**: 1. Qué es Go y tu primer programa; 2. Variables, tipos y constantes; 3. Decisiones y bucles; 4. Funciones y retornos múltiples
# - **GO2**: 1. Arreglos y slices; 2. Mapas; 3. Structs y métodos; 4. Interfaces
# - **GO3**: 1. Goroutines y WaitGroup; 2. Canales; 3. Pruebas y paquetes; 4. Servidor web con net/http
# - **GO4**: 1. Genéricos en Go; 2. Goroutines, canales y select; 3. context: cancelación y plazos; 4. Errores: wrap, errors.Is y errors.As; 5. Biblioteca estándar: net/http, JSON y archivos
# - **GO5**: 1. Diseño idiomático: interfaces pequeñas y paquetes; 2. Pruebas, tablas, benchmarks y fuzzing; 3. Rendimiento: pprof, escape analysis y GC; 4. Observabilidad y servicios en producción; 5. Módulos, herramientas y CI para equipos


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


# # Bloque GO1

# ## GO1.1 · Qué es Go y tu primer programa
# 
# ### Explicado fácil
# Go (o Golang) lo creó Google para escribir programas rápidos y sencillos que atienden a millones de usuarios. Es como una navaja suiza pequeña: pocas piezas, todas útiles. Docker y Kubernetes están hechos con Go.
# 
# ### Desarrollo
# **Go** es un lenguaje compilado, de tipado estático, con recolector de basura y concurrencia integrada. Todo archivo empieza con `package`; el ejecutable usa `package main` y la función `main()`. Las importaciones no usadas **dan error**.
# 
# ```go
# package main
# 
# import "fmt"
# 
# func main() {
#     fmt.Println("¡Hola, mundo!")
# }
# ```
# 
# `go run hola.go` compila y ejecuta; `go build` genera el binario; `gofmt` da formato único al código, así que no hay discusiones de estilo.
# 
# ### Sintaxis clave
# 
# ```go
# package main
# import "fmt"
# func main() { … }
# go run a.go
# go build
# gofmt
# ```
# 


ejecutar("go", r'''package main

import "fmt"

func main() {
	fmt.Println("Hola, mundo")
	fmt.Println("Aprendo Go")
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Aprendo Go
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace gofmt?
# 2. ¿Qué paquete debe tener un programa ejecutable?
# 3. ¿Qué pasa con una importación no usada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Da formato estándar al código
# 2. main
# 3. Error de compilación
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando ejecuta un programa Go directamente?
# - A) run go
# - B) go start
# - C) go run
# - D) go exec
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. go run compila y ejecuta.
# 
# </details>

# ## GO1.2 · Variables, tipos y constantes
# 
# ### Explicado fácil
# En Go declaras variables con var o con := (el atajo). El compilador adivina el tipo y no te deja usar una variable que no necesitas, para mantener el código limpio.
# 
# ### Desarrollo
# `var x int = 5` declara con tipo; `x := 5` declara y deduce el tipo (solo dentro de funciones). Tipos básicos: `int`, `float64`, `string`, `bool`, `byte`, `rune`. Una variable sin inicializar recibe su **valor cero** (`0`, `""`, `false`). Las conversiones son **explícitas**.
# 
# ```go
# var edad int          // 0
# precio := 12.5        // float64
# const IVA = 0.15
# total := precio * (1 + IVA)
# n := 7
# mitad := float64(n) / 2   // 3.5
# ```
# 
# Una variable declarada y no usada es error de compilación.
# 
# ### Sintaxis clave
# 
# ```go
# var x int = 5
# x := 5
# const PI = 3.14
# float64(x)
# valor cero
# ```
# 


ejecutar("go", r'''nombre := "Ana"
var edad int = 28
altura := 1.65
activa := true
const Maximo = 100
var vacio int
fmt.Println(nombre, edad, altura, activa, Maximo, vacio)
fmt.Printf("%T %T %T\n", edad, altura, nombre)
fmt.Println(7/2, 7.0/2, float64(7)/2)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28 1.65 true 100 0
# int float64 string
# 3 3.5 3.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué valor tiene una variable int sin inicializar?
# 2. ¿Se convierten tipos automáticamente?
# 3. ¿Qué muestra %T en Printf?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 0
# 2. No, hay que convertir explícitamente
# 3. El tipo de la variable
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador declara y asigna deduciendo el tipo?
# - A) <-
# - B) =
# - C) :=
# - D) ==
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. := declara y asigna dentro de funciones.
# 
# </details>

# ## GO1.3 · Decisiones y bucles
# 
# ### Explicado fácil
# Go tiene un solo bucle, for, que sirve para todo: contar, mientras y recorrer. Menos palabras que recordar.
# 
# ### Desarrollo
# `if` no lleva paréntesis, pero las llaves son obligatorias; puede tener una instrucción inicial. `switch` no necesita `break`. El **único** bucle es `for`, en tres formas; `range` recorre colecciones.
# 
# ```go
# if v := f(); v > 0 { fmt.Println("positivo") }
# for i := 0; i < 3; i++ { fmt.Println(i) }
# for n < 100 { n *= 2 }                 // como while
# for i, c := range []string{"a", "b"} { fmt.Println(i, c) }
# switch { case x > 10: fmt.Println("grande"); default: fmt.Println("chico") }
# ```
# 
# ### Sintaxis clave
# 
# ```go
# if cond { } else { }
# switch { case x > 1: … }
# for i := 0; i < n; i++
# for cond { }
# for i, v := range lista
# ```
# 


ejecutar("go", r'''nota := 15
if nota >= 18 {
	fmt.Println("Excelente")
} else if nota >= 14 {
	fmt.Println("Aprobado")
} else {
	fmt.Println("Reprobado")
}
suma := 0
for i := 1; i <= 5; i++ {
	suma += i
}
fmt.Println("Suma:", suma)
for i, fruta := range []string{"pera", "manzana", "uva"} {
	fmt.Println(i, fruta)
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Aprobado
# Suma: 15
# 0 pera
# 1 manzana
# 2 uva
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Hace falta break en cada case de un switch?
# 2. ¿Qué entrega range?
# 3. ¿Se pueden omitir las llaves en un if?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. Índice y valor
# 3. No, son obligatorias
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuántos tipos de bucle tiene Go?
# - A) Dos: for y while
# - B) Tres
# - C) Cuatro
# - D) Uno: for
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Solo existe for, con distintas formas.
# 
# </details>

# ## GO1.4 · Funciones y retornos múltiples
# 
# ### Explicado fácil
# Las funciones de Go pueden devolver más de un resultado a la vez, como un cajero que te entrega el billete y el recibo en la misma operación. Es muy usado para devolver el resultado y un error.
# 
# ### Desarrollo
# Una función puede **devolver varios valores**; la convención es `(resultado, error)`. `_` ignora un valor. Las funciones son valores (closures). `defer` pospone una instrucción hasta que la función termina, ideal para cerrar recursos.
# 
# ```go
# func dividir(a, b float64) (float64, error) {
#     if b == 0 { return 0, fmt.Errorf("división entre cero") }
#     return a / b, nil
# }
# r, err := dividir(10, 4)    // 2.5, nil
# if err != nil { /* manejar */ }
# defer fmt.Println("al final")
# ```
# 
# #### 💬 Conversación de estudio: «Hola, Go»
# 
# **Mentor Ismael:** Un programa en Go empieza con package main y la función main.
# 
# **Alumna Daniela:** ¿Cómo declaro variables?
# 
# **Ismael:** Con var x int = 3 o, dentro de funciones, x := 3. Go infiere el tipo.
# 
# **Daniela:** ¿Y los bucles?
# 
# **Ismael:** Solo existe for, pero sirve para todo. Una función puede devolver varios valores; es común devolver un resultado y un error.
# 
# ### Sintaxis clave
# 
# ```go
# func f(a, b int) (int, error)
# _ ignora
# defer
# closures
# ```
# 


ejecutar("go", r'''package main

import (
	"errors"
	"fmt"
)

func dividir(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("división entre cero")
	}
	return a / b, nil
}

func contador() func() int {
	n := 0
	return func() int { n++; return n }
}

func main() {
	r, err := dividir(10, 4)
	fmt.Println(r, err)
	_, err = dividir(1, 0)
	fmt.Println(err)
	c := contador()
	c()
	fmt.Println(c())
	defer fmt.Println("fin")
	fmt.Println("trabajando")
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 2.5 <nil>
# división entre cero
# 2
# trabajando
# fin
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve _ ?
# 2. ¿Qué hace defer?
# 3. ¿Cuántos valores puede devolver una función?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para ignorar un valor devuelto
# 2. Pospone la ejecución hasta que la función termine
# 3. Varios
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué patrón se usa en Go para manejar errores?
# - A) Excepciones
# - B) Devolver un valor error
# - C) throw
# - D) try/catch
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Las funciones devuelven (valor, error).
# 
# </details>

# # Bloque GO2

# ## GO2.1 · Arreglos y slices
# 
# ### Explicado fácil
# Un arreglo tiene tamaño fijo; un slice es una 'ventana' flexible sobre los datos que puede crecer con append. En la práctica casi siempre usas slices.
# 
# ### Desarrollo
# Un **slice** es una vista sobre un arreglo: `[]int{1,2,3}` o `make([]int, n, cap)`. `append` agrega (puede reasignar memoria), `len` da la longitud, `cap` la capacidad, `s[a:b]` corta. **Dos slices pueden compartir datos**: modificar uno afecta al otro; `copy` duplica.
# 
# ```go
# s := []int{1, 2, 3}
# s = append(s, 4)          // [1 2 3 4]
# t := s[1:3]               // [2 3], comparte memoria
# t[0] = 99                 // s ahora es [1 99 3 4]
# c := make([]int, len(s)); copy(c, s)
# ```
# 
# ### Sintaxis clave
# 
# ```go
# s := []int{1,2,3}
# append(s, x)
# len(s)
# cap(s)
# s[a:b]
# make([]int, n)
# copy(dst, src)
# ```
# 


ejecutar("go", r'''nums := []int{5, 3, 8}
nums = append(nums, 1, 9)
fmt.Println(nums, len(nums))
fmt.Println(nums[1:4])
cuadrados := make([]int, 0, len(nums))
for _, n := range nums {
	cuadrados = append(cuadrados, n*n)
}
fmt.Println(cuadrados)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [5 3 8 1 9] 5
# [3 8 1]
# [25 9 64 1 81]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre arreglo y slice?
# 2. ¿Qué devuelve len(s)?
# 3. ¿Qué hace s[1:3]?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El arreglo tiene tamaño fijo; el slice es dinámico
# 2. El número de elementos
# 3. Toma los elementos de la posición 1 a la 2
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función agrega elementos a un slice?
# - A) append
# - B) add
# - C) push
# - D) insert
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. append devuelve un slice con los nuevos elementos.
# 
# </details>

# ## GO2.2 · Mapas
# 
# ### Explicado fácil
# Un mapa es una agenda: buscas por una clave (el nombre) y obtienes el valor (el teléfono) muy rápido.
# 
# ### Desarrollo
# `map[K]V` guarda pares clave-valor. Leer una clave inexistente devuelve el valor cero, por eso se usa la forma `v, ok := m[k]`. `delete(m, k)` elimina. El orden de recorrido es **aleatorio**. Los mapas no son seguros para uso concurrente sin sincronización.
# 
# ```go
# edades := map[string]int{"Ana": 20}
# edades["Luis"] = 25
# if e, ok := edades["Eva"]; !ok { fmt.Println("no existe", e) }
# delete(edades, "Ana")
# for k, v := range edades { fmt.Println(k, v) }
# ```
# 
# ### Sintaxis clave
# 
# ```go
# m := map[string]int{}
# m[k] = v
# v, ok := m[k]
# delete(m, k)
# for k, v := range m
# ```
# 


ejecutar("go", r'''stock := map[string]int{"laptop": 5, "mouse": 20}
stock["silla"] = 8
stock["mouse"] -= 2
if n, ok := stock["mouse"]; ok {
	fmt.Println("mouse:", n)
}
_, existe := stock["mesa"]
fmt.Println(existe, len(stock))
delete(stock, "silla")
fmt.Println(stock)
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# mouse: 18
# false 3
# map[laptop:5 mouse:18]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo eliminas una clave?
# 2. ¿Es ordenado el recorrido de un mapa?
# 3. ¿Para qué sirve la forma v, ok := m[k]?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. delete(m, k)
# 2. No
# 3. Para saber si la clave existe
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué devuelve m[k] si la clave no existe?
# - A) El valor cero del tipo
# - B) Error
# - C) nil siempre
# - D) panic
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Devuelve el valor cero; usa v, ok para comprobar.
# 
# </details>

# ## GO2.3 · Structs y métodos
# 
# ### Explicado fácil
# Un struct es una ficha con campos. Los métodos son las acciones que esa ficha sabe hacer. Go no tiene clases, pero con structs y métodos logras lo mismo de forma más simple.
# 
# ### Desarrollo
# `struct` agrupa campos. Los métodos se declaran con un **receptor**; si deben modificar el valor, el receptor es un **puntero**. Mayúscula inicial = público (exportado); minúscula = privado al paquete. Go prefiere **composición** sobre herencia.
# 
# ```go
# type Persona struct { Nombre string; Edad int }
# func (p Persona) Saludar() string { return "Hola, " + p.Nombre }
# func (p *Persona) Cumplir()      { p.Edad++ }
# p := Persona{"Ana", 20}
# p.Cumplir()               // Edad = 21
# ```
# 
# ### Sintaxis clave
# 
# ```go
# type T struct { … }
# func (t T) Metodo()
# func (t *T) Modifica()
# mayúscula = público
# ```
# 


ejecutar("go", r'''package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c *Cuenta) Depositar(m float64) { c.Saldo += m }
func (c Cuenta) Resumen() string {
	return fmt.Sprintf("%s: $%.2f", c.Titular, c.Saldo)
}

func main() {
	c := Cuenta{Titular: "Ana", Saldo: 100}
	c.Depositar(50)
	fmt.Println(c.Resumen())
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana: $150.00
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuándo se usa un receptor puntero?
# 2. ¿Tiene Go clases?
# 3. ¿Qué prefiere Go: herencia o composición?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuando el método debe modificar el valor
# 2. No, usa structs y métodos
# 3. Composición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se hace público un campo o función en Go?
# - A) Con la palabra public
# - B) Con export
# - C) Con #
# - D) Con inicial mayúscula
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La inicial mayúscula lo exporta.
# 
# </details>

# ## GO2.4 · Interfaces
# 
# ### Explicado fácil
# Una interfaz es una lista de habilidades. En Go no hace falta firmar nada: si tu tipo sabe hacer lo que la interfaz pide, ya la cumple automáticamente. 'Si camina como pato y suena como pato, es un pato'.
# 
# ### Desarrollo
# Una **interfaz** es un conjunto de métodos. Un tipo la implementa **automáticamente** si los tiene (tipado estructural, sin `implements`). `any` acepta cualquier valor. La biblioteca estándar usa interfaces pequeñas: `io.Reader`, `fmt.Stringer`.
# 
# ```go
# type Figura interface { Area() float64 }
# type Circulo struct{ R float64 }
# func (c Circulo) Area() float64 { return 3.14159 * c.R * c.R }
# func imprimir(f Figura) { fmt.Println(f.Area()) }
# imprimir(Circulo{2})
# ```
# 
# **Consejo:** interfaces pequeñas, definidas donde se consumen.
# 
# #### 💬 Conversación de estudio: «Tipos propios»
# 
# **Instructor Wilson:** Un arreglo tiene tamaño fijo; un slice es una vista flexible que crece con append.
# 
# **Alumno Esteban:** ¿Y un diccionario?
# 
# **Wilson:** Un map: pares clave–valor, como map[string]int. Un struct agrupa campos y se le asocian métodos.
# 
# **Esteban:** ¿Y las interfaces?
# 
# **Wilson:** Un tipo satisface una interfaz si implementa sus métodos; no hay que declararlo. Eso hace el código muy flexible.
# 
# ### Sintaxis clave
# 
# ```go
# type X interface { Metodo() T }
# implementación implícita
# any
# type switch
# ```
# 


ejecutar("go", r'''package main

import (
	"fmt"
	"math"
)

type Figura interface {
	Area() float64
}
type Circulo struct{ R float64 }
type Rect struct{ B, H float64 }

func (c Circulo) Area() float64 { return math.Pi * c.R * c.R }
func (r Rect) Area() float64    { return r.B * r.H }

func main() {
	figuras := []Figura{Circulo{1}, Rect{3, 4}}
	for _, f := range figuras {
		fmt.Printf("%.2f\n", f.Area())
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
# 1. ¿Qué acepta la interfaz vacía any?
# 2. ¿Qué tamaño de interfaz se recomienda?
# 3. ¿Se necesita declarar que un tipo implementa la interfaz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cualquier valor
# 2. Pequeñas, de pocos métodos
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo implementa un tipo una interfaz en Go?
# - A) Teniendo los métodos requeridos
# - B) Con implements
# - C) Con extends
# - D) Con interface()
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La implementación es implícita.
# 
# </details>

# # Bloque GO3

# ## GO3.1 · Goroutines y WaitGroup
# 
# ### Explicado fácil
# Una goroutine es un trabajador liviano: lanzas miles sin problema. Es como contratar muchos ayudantes que hacen tareas a la vez mientras tú sigues con lo tuyo; WaitGroup es la lista de asistencia para esperar a que todos terminen.
# 
# ### Desarrollo
# `go f()` lanza una **goroutine**, mucho más barata que un hilo del sistema. `main` no las espera: se sincroniza con `sync.WaitGroup` (`Add`, `Done`, `Wait`). *Concurrencia* es organizar tareas independientes; *paralelismo* es ejecutarlas a la vez en varios núcleos.
# 
# ```go
# var wg sync.WaitGroup
# for i := 0; i < 3; i++ {
#     wg.Add(1)
#     go func(n int) { defer wg.Done(); fmt.Println("tarea", n) }(i)
# }
# wg.Wait()
# ```
# 
# Si varias goroutines modifican la misma variable, protégela con `sync.Mutex`.
# 
# ### Sintaxis clave
# 
# ```go
# go f()
# var wg sync.WaitGroup
# wg.Add(1)
# defer wg.Done()
# wg.Wait()
# sync.Mutex
# ```
# 


ejecutar("go", r'''package main

import (
	"fmt"
	"sync"
)

func main() {
	var wg sync.WaitGroup
	var mu sync.Mutex
	total := 0
	for i := 1; i <= 5; i++ {
		wg.Add(1)
		go func(n int) {
			defer wg.Done()
			mu.Lock()
			total += n
			mu.Unlock()
		}(i)
	}
	wg.Wait()
	fmt.Println("Suma:", total)
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Suma: 15
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve WaitGroup?
# 2. ¿Para qué sirve Mutex?
# 3. ¿Concurrencia y paralelismo son lo mismo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para esperar a que terminen varias goroutines
# 2. Para proteger datos compartidos
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra lanza una goroutine?
# - A) go
# - B) async
# - C) spawn
# - D) thread
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. go antes de una llamada la ejecuta concurrentemente.
# 
# </details>

# ## GO3.2 · Canales
# 
# ### Explicado fácil
# Un canal es una tubería entre goroutines: una pone datos por un extremo y otra los recoge por el otro. En vez de compartir memoria, se comunican enviando mensajes.
# 
# ### Desarrollo
# Un **canal** (`chan T`) comunica goroutines: `ch <- v` envía, `v := <-ch` recibe. Sin búfer sincroniza; con búfer (`make(chan T, n)`) encola. `close(ch)` avisa que no hay más datos; `for v := range ch` lee hasta el cierre. `select` espera varios canales. Lema: *no te comuniques compartiendo memoria; comparte memoria comunicándote.*
# 
# ```go
# ch := make(chan int)
# go func() { for i := 1; i <= 3; i++ { ch <- i }; close(ch) }()
# for v := range ch { fmt.Println(v) }
# ```
# 
# ### Sintaxis clave
# 
# ```go
# ch := make(chan int)
# ch <- v
# v := <-ch
# close(ch)
# for v := range ch
# select
# ```
# 


ejecutar("go", r'''package main

import "fmt"

func productor(n int, ch chan<- int) {
	for i := 1; i <= n; i++ {
		ch <- i * i
	}
	close(ch)
}

func main() {
	ch := make(chan int)
	go productor(5, ch)
	for v := range ch {
		fmt.Println("recibido:", v)
	}
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# recibido: 1
# recibido: 4
# recibido: 9
# recibido: 16
# recibido: 25
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace close(ch)?
# 2. ¿Qué es un canal con búfer?
# 3. ¿Para qué sirve select?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Indica que no se enviarán más datos
# 2. Uno que permite encolar varios valores sin bloquear
# 3. Para esperar en varios canales a la vez
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador envía un valor a un canal?
# - A) <<
# - B) ->
# - C) <-
# - D) =>
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. ch <- valor envía; <-ch recibe.
# 
# </details>

# ## GO3.3 · Pruebas y paquetes
# 
# ### Explicado fácil
# Go trae las pruebas incluidas, sin instalar nada: escribes una función de prueba y ejecutas go test. Los paquetes son las carpetas con las que organizas tu código.
# 
# ### Desarrollo
# Los archivos de prueba terminan en `_test.go` y las funciones se llaman `TestX(t *testing.T)`. `go test` las ejecuta. Las **pruebas por tabla** revisan muchos casos a la vez. `go mod init nombre` crea el módulo (`go.mod`); cada carpeta es un paquete.
# 
# ```go
# func TestSumar(t *testing.T) {
#     casos := []struct{ a, b, esp int }{{1, 2, 3}, {0, 0, 0}, {-1, 1, 0}}
#     for _, c := range casos {
#         if got := Sumar(c.a, c.b); got != c.esp {
#             t.Errorf("Sumar(%d,%d)=%d, esperado %d", c.a, c.b, got, c.esp)
#         }
#     }
# }
# ```
# 
# `go test -cover` mide cobertura.
# 
# ### Sintaxis clave
# 
# ```go
# func TestX(t *testing.T)
# go test
# go test -cover
# go mod init
# t.Errorf
# pruebas de tabla
# ```
# 


ejecutar("go", r'''// archivo suma_test.go
package main

import "testing"

func Suma(a, b int) int { return a + b }

func TestSuma(t *testing.T) {
	casos := []struct{ a, b, esperado int }{
		{1, 2, 3}, {0, 0, 0}, {-1, 1, 0},
	}
	for _, c := range casos {
		if r := Suma(c.a, c.b); r != c.esperado {
			t.Errorf("Suma(%d,%d)=%d, esperado %d", c.a, c.b, r, c.esperado)
		}
	}
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# $ go test
# PASS
# ok  	ejemplo	0.002s
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comando ejecuta las pruebas?
# 2. ¿Qué es una prueba de tabla?
# 3. ¿Qué crea go mod init?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. go test
# 2. Una lista de casos revisados con un mismo código
# 3. Un módulo con su archivo go.mod
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo debe terminar el nombre de un archivo de pruebas en Go?
# - A) _test.go
# - B) .go
# - C) Test.go
# - D) _spec.go
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Los archivos de prueba terminan en _test.go.
# 
# </details>

# ## GO3.4 · Servidor web con net/http
# 
# ### Explicado fácil
# Con Go puedes crear un servidor web en pocas líneas, sin frameworks: es la razón de su fama en servicios y APIs.
# 
# ### Desarrollo
# `net/http` crea servidores sin dependencias externas: `http.HandleFunc` registra una ruta y `http.ListenAndServe(":8080", nil)` arranca. `encoding/json` convierte structs a JSON.
# 
# ```go
# type Saludo struct{ Mensaje string `json:"mensaje"` }
# http.HandleFunc("/hola", func(w http.ResponseWriter, r *http.Request) {
#     w.Header().Set("Content-Type", "application/json")
#     json.NewEncoder(w).Encode(Saludo{"hola"})
# })
# log.Fatal(http.ListenAndServe(":8080", nil))
# ```
# 
# En producción añade tiempos de espera, registro y validación.
# 
# #### 💬 Conversación de estudio: «Concurrencia en Go»
# 
# **Ingeniera Teresa:** Una goroutine es una tarea ligera que se lanza con la palabra go.
# 
# **Alumno Santiago:** ¿Y cómo espero a que terminen?
# 
# **Teresa:** Con sync.WaitGroup. Y para comunicarlas, con canales: ch <- valor envía y <-ch recibe.
# 
# **Santiago:** ¿Y un servidor web?
# 
# **Teresa:** Con net/http y http.HandleFunc se levanta en pocas líneas. Y las pruebas viven en archivos _test.go.
# 
# ### Sintaxis clave
# 
# ```go
# http.HandleFunc(ruta, fn)
# http.ListenAndServe(":8080", nil)
# json.NewEncoder(w).Encode(datos)
# ```
# 


ejecutar("go", r'''package main

import (
	"encoding/json"
	"net/http"
)

type Saludo struct {
	Mensaje string `json:"mensaje"`
}

func main() {
	http.HandleFunc("/hola", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(Saludo{Mensaje: "Hola desde Go"})
	})
	http.ListenAndServe(":8080", nil)
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Al visitar http://localhost:8080/hola se responde: {"mensaje":"Hola desde Go"}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué recibe una función manejadora?
# 2. ¿Cómo respondes en formato JSON?
# 3. ¿Cada solicitud se atiende en…?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El ResponseWriter y la solicitud (Request)
# 2. json.NewEncoder(w).Encode(datos)
# 3. Su propia goroutine
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué función inicia un servidor HTTP?
# - A) http.Open()
# - B) http.Serve()
# - C) http.ListenAndServe()
# - D) http.Run()
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. ListenAndServe escucha en el puerto indicado.
# 
# </details>

# # Bloque GO4

# ## GO4.1 · Genéricos en Go
# 
# ### Explicado fácil
# Los genéricos te dejan escribir una función una sola vez que sirve para varios tipos, como una caja que se adapta a lo que le metas.
# 
# ### Desarrollo
# Desde Go 1.18 hay **genéricos**: parámetros de tipo con restricciones (`any`, `comparable`, o conjuntos como `~int | ~float64`). Los paquetes `slices` y `maps` los usan.
# 
# ```go
# func Mapear[T, U any](xs []T, f func(T) U) []U {
#     r := make([]U, 0, len(xs))
#     for _, x := range xs { r = append(r, f(x)) }
#     return r
# }
# dobles := Mapear([]int{1, 2, 3}, func(x int) int { return x * 2 })
# ```
# 
# Úsalos cuando eviten duplicación real; no para todo.
# 
# ### Sintaxis clave
# 
# ```go
# [T any]
# comparable
# constraints
# slices.Sort
# maps.Keys
# ~int | ~float64
# ```
# 


ejecutar("go", r'''package main

import (
	"fmt"
	"slices"
)

type Numero interface{ ~int | ~float64 }

func Sumar[T Numero](xs []T) T {
	var s T
	for _, x := range xs {
		s += x
	}
	return s
}

func Mapear[T, U any](xs []T, f func(T) U) []U {
	r := make([]U, 0, len(xs))
	for _, x := range xs {
		r = append(r, f(x))
	}
	return r
}

func main() {
	fmt.Println(Sumar([]int{1, 2, 3}), Sumar([]float64{1.5, 2.5}))
	fmt.Println(Mapear([]int{1, 2, 3}, func(x int) string { return fmt.Sprint(x * x) }))
	n := []int{5, 2, 8}
	slices.Sort(n)
	fmt.Println(n, slices.Contains(n, 8))
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 6 4
# [1 4 9]
# [2 5 8] true
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Desde qué versión hay genéricos?
# 2. ¿Qué paquete trae slices.Sort?
# 3. ¿Qué es una restricción de tipo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Go 1.18
# 2. slices
# 3. Una interfaz que limita los tipos permitidos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué restricción permite comparar con == ?
# - A) comparable
# - B) any
# - C) Number
# - D) ordered
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. comparable.
# 
# </details>

# ## GO4.2 · Goroutines, canales y select
# 
# ### Explicado fácil
# Una goroutine es un trabajador ligero: puedes lanzar miles. Los canales son tubos por donde se pasan mensajes. El lema de Go: no te comuniques compartiendo memoria; comparte memoria comunicándote.
# 
# ### Desarrollo
# Patrones de concurrencia: **worker pool** (varias goroutines leyendo trabajos de un canal), **pipeline** (etapas conectadas por canales), **fan-out/fan-in**. `select` con `default` o `time.After` evita bloqueos indefinidos. `sync.Mutex` protege datos compartidos.
# 
# ```go
# trabajos := make(chan int, 10); res := make(chan int, 10)
# for w := 0; w < 3; w++ {
#     go func() { for j := range trabajos { res <- j * j } }()
# }
# for i := 1; i <= 5; i++ { trabajos <- i }
# close(trabajos)
# ```
# 
# ### Sintaxis clave
# 
# ```go
# go func()
# chan
# close
# range
# select
# sync.WaitGroup
# worker pool
# ```
# 


ejecutar("go", r'''package main

import (
	"fmt"
	"sync"
)

func trabajador(id int, tareas <-chan int, resultados chan<- int, wg *sync.WaitGroup) {
	defer wg.Done()
	for t := range tareas {
		resultados <- t * t
	}
}

func main() {
	tareas := make(chan int, 10)
	resultados := make(chan int, 10)
	var wg sync.WaitGroup
	for i := 0; i < 3; i++ {
		wg.Add(1)
		go trabajador(i, tareas, resultados, &wg)
	}
	for n := 1; n <= 5; n++ {
		tareas <- n
	}
	close(tareas)
	wg.Wait()
	close(resultados)
	suma := 0
	for r := range resultados {
		suma += r
	}
	fmt.Println("suma de cuadrados:", suma)
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# suma de cuadrados: 55
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve sync.WaitGroup?
# 2. ¿Qué hace select?
# 3. ¿Qué diferencia hay entre canal con y sin búfer?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para esperar a que terminen varias goroutines
# 2. Espera operaciones en varios canales
# 3. El sin búfer sincroniza emisor y receptor
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace close(ch)?
# - A) Indica que no habrá más envíos
# - B) Borra el canal
# - C) Pausa goroutines
# - D) Libera memoria
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Los receptores terminan con range.
# 
# </details>

# ## GO4.3 · context: cancelación y plazos
# 
# ### Explicado fácil
# Si un cliente se va, ¿para qué seguir cocinando su pedido? context avisa a todos los trabajadores que deben parar, o que se acabó el tiempo.
# 
# ### Desarrollo
# `context.Context` transporta **cancelación, plazos** y valores del ámbito de una petición. Se pasa como **primer parámetro** (`ctx`). `WithTimeout`/`WithCancel` devuelven una función `cancel` que siempre se difiere. Las goroutines escuchan `<-ctx.Done()` y consultan `ctx.Err()`.
# 
# ```go
# ctx, cancel := context.WithTimeout(context.Background(), 2*time.Second)
# defer cancel()
# select {
# case <-time.After(3 * time.Second): fmt.Println("terminó")
# case <-ctx.Done():                  fmt.Println(ctx.Err())   // context deadline exceeded
# }
# ```
# 
# ### Sintaxis clave
# 
# ```go
# context.WithCancel
# WithTimeout
# ctx.Done()
# ctx.Err()
# defer cancel()
# ```
# 


ejecutar("go", r'''package main

import (
	"context"
	"fmt"
	"time"
)

func lento(ctx context.Context) error {
	select {
	case <-time.After(500 * time.Millisecond):
		return nil
	case <-ctx.Done():
		return ctx.Err()
	}
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 50*time.Millisecond)
	defer cancel()
	fmt.Println(lento(ctx))
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# context deadline exceeded
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ctx.Done()?
# 2. ¿Por qué defer cancel()?
# 3. ¿Qué usa context además de cancelar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve un canal que se cierra al cancelar
# 2. Para liberar recursos
# 3. Plazos y valores de la petición
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde se pasa el context por convención?
# - A) Campo de struct
# - B) Último parámetro
# - C) Primer parámetro
# - D) Variable global
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. func F(ctx context.Context, …).
# 
# </details>

# ## GO4.4 · Errores: wrap, errors.Is y errors.As
# 
# ### Explicado fácil
# En Go los errores son valores. Para saber qué pasó, los envuelves con contexto, como poner etiquetas en una caja: 'no se pudo abrir config: archivo no existe'.
# 
# ### Desarrollo
# Un `error` implementa `Error() string`. `fmt.Errorf("…: %w", err)` **envuelve**; `errors.Is` busca un error concreto en la cadena; `errors.As` extrae un tipo; `errors.Join` combina varios. Define errores centinela (`var ErrNoExiste = errors.New(…)`).
# 
# ```go
# var ErrNoExiste = errors.New("no existe")
# func buscar(id int) error { return fmt.Errorf("usuario %d: %w", id, ErrNoExiste) }
# if errors.Is(buscar(3), ErrNoExiste) { fmt.Println("no encontrado") }
# ```
# 
# **Reglas:** maneja cada error una vez (o lo registras o lo devuelves) y nunca lo ignores con `_`. `panic` es para fallos irrecuperables.
# 
# ### Sintaxis clave
# 
# ```go
# error
# %w
# errors.Is
# errors.As
# errors.Join
# errores centinela
# panic / recover
# ```
# 


ejecutar("go", r'''package main

import (
	"errors"
	"fmt"
)

var ErrNoExiste = errors.New("no existe")

type ErrValidacion struct{ Campo string }

func (e *ErrValidacion) Error() string { return "campo inválido: " + e.Campo }

func buscar(id int) error {
	if id == 0 {
		return &ErrValidacion{Campo: "id"}
	}
	return fmt.Errorf("usuario %d: %w", id, ErrNoExiste)
}

func main() {
	err := buscar(7)
	fmt.Println(err, errors.Is(err, ErrNoExiste))
	var v *ErrValidacion
	fmt.Println(errors.As(buscar(0), &v), v.Campo)
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# usuario 7: no existe true
# true id
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace errors.Is?
# 2. ¿Qué hace errors.As?
# 3. ¿Cuándo usar panic?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Busca un error concreto en la cadena
# 2. Extrae un error de un tipo específico
# 3. Solo ante errores irrecuperables
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué verbo de fmt.Errorf envuelve un error?
# - A) %s
# - B) %w
# - C) %e
# - D) %v
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. %w permite errors.Is y errors.As.
# 
# </details>

# ## GO4.5 · Biblioteca estándar: net/http, JSON y archivos
# 
# ### Explicado fácil
# Go trae casi todo para armar un servicio web sin dependencias externas: servidor HTTP, JSON, plantillas, archivos y pruebas.
# 
# ### Desarrollo
# Biblioteca estándar: `net/http` (servidor y `http.Client` con tiempo de espera), `encoding/json` (`Marshal`/`Unmarshal`, etiquetas `json:"nombre"`), `os`, `io`, `bufio`, `path/filepath`, `log/slog` (registros estructurados), `time`, `flag`. Desde Go 1.22, `ServeMux` admite métodos y patrones: `"GET /usuarios/{id}"`. `httptest` prueba manejadores sin red.
# 
# ```go
# mux := http.NewServeMux()
# mux.HandleFunc("GET /usuarios/{id}", func(w http.ResponseWriter, r *http.Request) {
#     fmt.Fprintf(w, "usuario %s", r.PathValue("id"))
# })
# ```
# 
# #### 💬 Conversación de estudio: «Go avanzado»
# 
# **Ingeniero Mario:** Los genéricos permiten escribir una función para varios tipos, con restricciones.
# 
# **Dev Lucía:** ¿Cómo cancelo una operación larga?
# 
# **Mario:** Con context: pasas un contexto con plazo o cancelación y todas las funciones lo respetan. Y select espera en varios canales.
# 
# **Lucía:** ¿Y los errores?
# 
# **Mario:** Se envuelven con fmt.Errorf("...: %w", err) y luego se consultan con errors.Is y errors.As.
# 
# ### Sintaxis clave
# 
# ```go
# net/http
# ServeMux
# encoding/json
# slog
# httptest
# io.Reader / io.Writer
# flag
# ```
# 


ejecutar("go", r'''package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
)

type Usuario struct {
	ID     int    `json:"id"`
	Nombre string `json:"nombre"`
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /usuarios/{id}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(Usuario{ID: 1, Nombre: "Ana"})
	})
	req := httptest.NewRequest("GET", "/usuarios/1", nil)
	rec := httptest.NewRecorder()
	mux.ServeHTTP(rec, req)
	fmt.Println(rec.Code, rec.Body.String())
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 200 {"id":1,"nombre":"Ana"}
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirven las etiquetas json:"x"?
# 2. ¿Qué paquete da registros estructurados?
# 3. ¿Qué interfaces se usan para flujos de datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para nombrar los campos en JSON
# 2. log/slog
# 3. io.Reader e io.Writer
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué paquete permite probar handlers HTTP sin red?
# - A) mock
# - B) httptest
# - C) netutil
# - D) testing/net
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. net/http/httptest.
# 
# </details>

# # Bloque GO5

# ## GO5.1 · Diseño idiomático: interfaces pequeñas y paquetes
# 
# ### Explicado fácil
# En Go se prefiere lo simple: interfaces de uno o dos métodos, definidas donde se usan, y paquetes con un propósito claro.
# 
# ### Desarrollo
# Proverbios: *acepta interfaces, devuelve structs*; *cuanto más grande la interfaz, más débil la abstracción*. Las interfaces se definen **en el consumidor**. Composición mediante incrustación. Estructura típica: `cmd/` (binarios), `internal/` (código privado). El **valor cero debe ser útil**. Configuración flexible con *opciones funcionales*:
# 
# ```go
# type Opcion func(*Servidor)
# func ConPuerto(p int) Opcion { return func(s *Servidor) { s.puerto = p } }
# func Nuevo(op ...Opcion) *Servidor { s := &Servidor{puerto: 80}; for _, o := range op { o(s) }; return s }
# ```
# 
# Evita paquetes llamados `util` o `common`.
# 
# ### Sintaxis clave
# 
# ```go
# interfaces pequeñas
# embedding
# internal/
# functional options
# valor cero útil
# cmd/
# ```
# 


ejecutar("go", r'''package main

import "fmt"

type Notificador interface{ Enviar(msg string) error }

type Correo struct{ Servidor string }

func (c Correo) Enviar(msg string) error { fmt.Println("correo vía", c.Servidor+":", msg); return nil }

type Servicio struct{ n Notificador }

type Opcion func(*Servicio)

func ConNotificador(n Notificador) Opcion { return func(s *Servicio) { s.n = n } }

func Nuevo(opts ...Opcion) *Servicio {
	s := &Servicio{n: Correo{Servidor: "smtp.local"}}
	for _, o := range opts {
		o(s)
	}
	return s
}

func main() {
	Nuevo().n.Enviar("hola")
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# correo vía smtp.local: hola
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve internal/?
# 2. ¿Qué son las functional options?
# 3. ¿Qué significa 'valor cero útil'?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para código que otros módulos no pueden importar
# 2. Funciones que configuran un objeto al crearlo
# 3. Que un tipo sin inicializar ya funcione
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde conviene definir una interfaz en Go?
# - A) Donde se consume
# - B) Donde se implementa
# - C) En un paquete util
# - D) Da igual
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El consumidor define lo que necesita.
# 
# </details>

# ## GO5.2 · Pruebas, tablas, benchmarks y fuzzing
# 
# ### Explicado fácil
# Go trae las pruebas incluidas: escribes un archivo _test.go y ejecutas go test. El estilo estrella son las pruebas por tabla: una lista de casos y un solo bucle.
# 
# ### Desarrollo
# `go test ./...` ejecuta todo. Subpruebas con `t.Run`, paralelismo con `t.Parallel`, `t.Helper`, `t.Cleanup`. **Benchmarks** (`BenchmarkX(b *testing.B)`, `-bench`, `-benchmem`), **fuzzing** nativo (`FuzzX`), cobertura (`-cover`) y detector de carreras (`-race`). Los dobles de prueba se hacen con interfaces.
# 
# ```go
# func BenchmarkSumar(b *testing.B) { for i := 0; i < b.N; i++ { Sumar(2, 3) } }
# ```
# 
# ### Sintaxis clave
# 
# ```go
# go test
# TestXxx
# tabla de casos
# t.Run
# -race
# -bench
# Fuzz
# -cover
# ```
# 


ejecutar("go", r'''// archivo suma_test.go (se ejecuta con: go test ./...)
package main

import "testing"

func Suma(a, b int) int { return a + b }

func TestSuma(t *testing.T) {
	casos := []struct {
		nombre string
		a, b, quiero int
	}{
		{"positivos", 2, 3, 5},
		{"negativos", -1, -1, -2},
		{"cero", 0, 0, 0},
	}
	for _, c := range casos {
		t.Run(c.nombre, func(t *testing.T) {
			if got := Suma(c.a, c.b); got != c.quiero {
				t.Errorf("Suma(%d,%d)=%d, quiero %d", c.a, c.b, got, c.quiero)
			}
		})
	}
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# --- PASS: TestSuma (0.00s)
#     --- PASS: TestSuma/positivos (0.00s)
#     --- PASS: TestSuma/negativos (0.00s)
#     --- PASS: TestSuma/cero (0.00s)
# PASS
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo se llaman los archivos de prueba?
# 2. ¿Qué ventaja tienen las pruebas por tabla?
# 3. ¿Qué mide -benchmem?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. *_test.go
# 2. Añadir un caso es añadir una fila
# 3. Asignaciones de memoria por operación
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué bandera detecta carreras de datos?
# - A) -race
# - B) -cover
# - C) -bench
# - D) -v
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. go test -race.
# 
# </details>

# ## GO5.3 · Rendimiento: pprof, escape analysis y GC
# 
# ### Explicado fácil
# Go es rápido, pero se puede hacer lento sin querer. pprof es el cardiólogo: te muestra dónde gasta CPU y memoria el programa.
# 
# ### Desarrollo
# **Mide antes de optimizar.** `pprof` (CPU, memoria, goroutines, bloqueos), `go tool trace` para el planificador. El *escape analysis* (`-gcflags=-m`) muestra qué variables van al heap: menos asignaciones, menos trabajo del GC. Técnicas: preasignar slices, `strings.Builder`, `sync.Pool`, reutilizar buffers. Variables `GOGC` y `GOMEMLIMIT` ajustan el recolector; `benchstat` compara resultados.
# 
# ```go
# res := make([]int, 0, n)          // evita reasignaciones
# var sb strings.Builder
# sb.WriteString("hola")
# ```
# 
# ### Sintaxis clave
# 
# ```go
# pprof
# go tool trace
# escape analysis
# sync.Pool
# strings.Builder
# GOGC
# GOMEMLIMIT
# benchstat
# ```
# 


ejecutar("go", r'''package main

import (
	"fmt"
	"strings"
)

func main() {
	var sb strings.Builder
	sb.Grow(64)
	for i := 0; i < 5; i++ {
		fmt.Fprintf(&sb, "%d,", i)
	}
	fmt.Println(sb.String())
	datos := make([]int, 0, 1000)
	for i := 0; i < 1000; i++ {
		datos = append(datos, i)
	}
	fmt.Println(len(datos), cap(datos))
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 0,1,2,3,4,
# 1000 1000
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve strings.Builder?
# 2. ¿Qué muestra -gcflags=-m?
# 3. ¿Qué hace sync.Pool?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para concatenar cadenas sin copias repetidas
# 2. Qué variables escapan al heap
# 3. Reutiliza objetos temporales
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta perfila CPU y memoria en Go?
# - A) gofmt
# - B) vet
# - C) mod
# - D) pprof
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. go tool pprof.
# 
# </details>

# ## GO5.4 · Observabilidad y servicios en producción
# 
# ### Explicado fácil
# Un servicio en producción es como un avión: necesita instrumentos. Logs, métricas y trazas te dicen qué pasa sin tener que adivinar.
# 
# ### Desarrollo
# Los tres pilares de observabilidad: **logs** estructurados (`slog`), **métricas** (Prometheus) y **trazas** (OpenTelemetry). Endpoints `/healthz` y `/readyz`. **Cierre ordenado:** capturar `SIGTERM` con `signal.NotifyContext` y llamar `server.Shutdown(ctx)`. Configuración por variables de entorno (12-factor). Resiliencia: *timeouts* en clientes, reintentos con retroceso exponencial. Imágenes mínimas (distroless).
# 
# ```go
# ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
# defer stop()
# <-ctx.Done()
# srv.Shutdown(context.Background())
# ```
# 
# ### Sintaxis clave
# 
# ```go
# slog
# Prometheus
# OpenTelemetry
# /healthz
# Shutdown
# NotifyContext
# timeouts
# distroless
# ```
# 


ejecutar("go", r'''package main

import (
	"context"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	log := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	mux := http.NewServeMux()
	mux.HandleFunc("/healthz", func(w http.ResponseWriter, _ *http.Request) { w.Write([]byte("ok")) })
	srv := &http.Server{Addr: ":8080", Handler: mux, ReadTimeout: 5 * time.Second}
	ctx, stop := signal.NotifyContext(context.Background(), syscall.SIGTERM, os.Interrupt)
	defer stop()
	go srv.ListenAndServe()
	<-ctx.Done()
	log.Info("apagando")
	srv.Shutdown(context.Background())
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (se queda corriendo hasta recibir Ctrl+C; entonces imprime {"msg":"apagando"} y termina)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuáles son los tres pilares de observabilidad?
# 2. ¿Para qué un endpoint /healthz?
# 3. ¿Por qué CGO_ENABLED=0?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Logs, métricas y trazas
# 2. Para que el orquestador sepa si el servicio está vivo
# 3. Para generar un binario estático sin dependencias del sistema
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué permite un cierre ordenado del servidor?
# - A) panic
# - B) Server.Shutdown
# - C) runtime.GC
# - D) os.Exit
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Shutdown espera a las peticiones en curso.
# 
# </details>

# ## GO5.5 · Módulos, herramientas y CI para equipos
# 
# ### Explicado fácil
# Un equipo de Go comparte las mismas reglas: formato automático, análisis estático y compilación reproducible.
# 
# ### Desarrollo
# `go.mod`/`go.sum` fijan dependencias; `go mod tidy` las limpia; `go work` maneja varios módulos; versionado semántico. Herramientas: `gofmt`/`goimports`, `go vet`, `staticcheck`, `golangci-lint`, `govulncheck`, `go generate`, compilación cruzada con `GOOS`/`GOARCH`.
# 
# **Canal de CI típico:** lint → `go test -race` → build → escaneo de vulnerabilidades → imagen. Documenta con comentarios de paquete y `ExampleXxx` (ejemplos que también son pruebas).
# 
# #### 💬 Conversación de estudio: «Go en producción»
# 
# **Arquitecto Pablo:** En Go se prefieren interfaces pequeñas y paquetes cohesionados.
# 
# **Ingeniera Nadia:** ¿Y cómo mejoramos el rendimiento?
# 
# **Pablo:** Primero medimos con benchmarks y pprof; luego optimizamos. Las pruebas con tablas cubren muchos casos y el fuzzing busca entradas raras.
# 
# **Nadia:** ¿Y en operación?
# 
# **Pablo:** Logs estructurados, métricas, trazas, apagado ordenado y CI que ejecute pruebas y análisis en cada cambio.
# 
# ### Fórmulas y reglas
# 
# ```go
# go.mod
# go mod tidy
# gofmt
# go vet
# golangci-lint
# govulncheck
# GOOS / GOARCH
# ExampleXxx
# ```
# 

# ### Otro ejemplo
# 
# ```
# Pipeline de CI recomendado:
# 1. gofmt -l . (debe estar vacío)
# 2. go vet ./...
# 3. golangci-lint run
# 4. go test -race -cover ./...
# 5. govulncheck ./...
# 6. GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build -o app ./cmd/app
# 7. construir imagen y desplegar
# ```

# ### Ejercicios
# 1. ¿Qué archivo fija las dependencias?
# 2. ¿Cómo se compila para otro sistema?
# 3. ¿Qué hace go vet?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. go.mod (con go.sum)
# 2. Con GOOS y GOARCH
# 3. Detecta construcciones sospechosas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta busca vulnerabilidades conocidas?
# - A) govulncheck
# - B) gofmt
# - C) go fix
# - D) go doc
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. govulncheck.
# 
# </details>
