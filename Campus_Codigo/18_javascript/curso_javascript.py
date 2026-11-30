#!/usr/bin/env python
# coding: utf-8

# # JavaScript
# 
# El lenguaje de la web: funciones, arreglos, objetos, JSON, asincronía, clases y fetch. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **JS1**: 1. Qué es JavaScript y la consola; 2. Variables y tipos: let, const y typeof; 3. Operadores y template strings; 4. Condicionales; 5. Bucles
# - **JS2**: 1. Funciones y funciones flecha; 2. Arreglos y sus métodos: map, filter, reduce; 3. Objetos y desestructuración; 4. JSON: el formato de los datos; 5. El DOM: manipular la página
# - **JS3**: 1. Asincronía: promesas y async/await; 2. Clases y herencia; 3. Manejo de errores y depuración; 4. Consumir una API con fetch; 5. Proyecto: lista de tareas
# - **JS4**: 1. Promesas y async/await; 2. El bucle de eventos (event loop); 3. Módulos ES y clases modernas; 4. Iteradores, generadores y Symbol; 5. Manejo de errores, closures y patrones funcionales
# - **JS5**: 1. TypeScript: tipos que previenen errores; 2. Node.js: servidores, streams y variables de entorno; 3. Rendimiento en el navegador; 4. Pruebas y calidad: Vitest, Jest, Playwright; 5. Seguridad web: XSS, CSRF, CORS y dependencias; 6. Arquitectura frontend y backend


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


# # Bloque JS1

# ## JS1.1 · Qué es JavaScript y la consola
# 
# ### Explicado fácil
# JavaScript es el lenguaje que hace que las páginas web se muevan: botones que responden, menús que se abren, mapas que se arrastran. Si una página web fuera un cuerpo, HTML sería el esqueleto, CSS la ropa y JavaScript los músculos. Hoy también se usa en servidores con Node.js.
# 
# ### Desarrollo
# **Qué es JavaScript.** Lenguaje interpretado y dinámico que corre en el **navegador** y en el **servidor** (Node.js). No tiene relación con Java, salvo el nombre. Se prueba en la consola del navegador (F12) o con `node archivo.js`.
# 
# ```js
# // Comentario de una línea  /* o de varias */
# console.log("¡Hola!");
# console.log(2 + 3);
# ```
# 
# `console.log()` muestra información. Las instrucciones pueden terminar con `;`. Es el lenguaje de la web: lo que ves moverse y reaccionar en una página casi siempre es JavaScript.
# 
# ### Sintaxis clave
# 
# ```javascript
# console.log(valor)
# // comentario
# node archivo.js
# F12 abre la consola
# ```
# 


ejecutar("js", r'''// Mi primer programa
console.log("Hola, mundo");
console.log("Aprendo JavaScript");
console.log(2 + 3);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Aprendo JavaScript
# 5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Dónde puede correr JavaScript además del navegador?
# 2. ¿Qué son HTML, CSS y JavaScript en una página?
# 3. ¿Cómo se comenta una línea?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En el servidor con Node.js
# 2. Estructura, estilo y comportamiento
# 3. Con //
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Con qué se muestra un mensaje en la consola?
# - A) echo
# - B) console.log()
# - C) alert only
# - D) print()
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. console.log escribe en la consola.
# 
# </details>

# ## JS1.2 · Variables y tipos: let, const y typeof
# 
# ### Explicado fácil
# let es una caja cuyo contenido puedes cambiar; const es una caja sellada que no se reemplaza. Es buena práctica usar const por defecto y let solo cuando el valor debe cambiar.
# 
# ### Desarrollo
# **Declarar.** `const` (no se reasigna), `let` (se puede reasignar) y `var` (código antiguo: evítalo). Tipos primitivos: `number`, `string`, `boolean`, `null`, `undefined`, `bigint`, `symbol`. Objetos y arreglos son por referencia. `typeof` da el tipo.
# 
# ```js
# const pi = 3.14;
# let edad = 20; edad = 21;
# console.log(typeof "hola", typeof 5, typeof null);   // string number object
# console.log(0 == "0", 0 === "0");                    // true false
# ```
# 
# JavaScript convierte tipos solo (*coerción*) y sorprende; usa **`===`** (igualdad estricta). `null` es «vacío a propósito»; `undefined` es «aún sin valor».
# 
# ### Sintaxis clave
# 
# ```javascript
# const x = 1
# let y = 2
# typeof valor
# === igualdad estricta
# null vs undefined
# ```
# 


ejecutar("js", r'''const nombre = "Ana";
let edad = 28;
edad = edad + 1;
const activo = true;
console.log(nombre, edad, activo);
console.log(typeof nombre, typeof edad, typeof activo, typeof undefined);
console.log("5" == 5, "5" === 5);
console.log("5" + 3, "5" - 3);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 29 true
# string number boolean undefined
# true false
# 53 2
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué palabra declara una constante?
# 2. ¿Qué da "5" + 3?
# 3. ¿Cuál es la diferencia entre null y undefined?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. const
# 2. "53" (concatena)
# 3. null es ausencia intencional; undefined es no asignado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué operador compara valor y tipo sin conversión?
# - A) ===
# - B) ==
# - C) =
# - D) !=
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. === es la igualdad estricta.
# 
# </details>

# ## JS1.3 · Operadores y template strings
# 
# ### Explicado fácil
# Los template strings son frases con huecos: escribes el texto entre acentos graves y metes los valores con \${ }. Así no armas el texto con muchos signos más.
# 
# ### Desarrollo
# **Operadores.** Aritméticos `+ - * / % **`; asignación `+= -= ++ --`; lógicos `&& || !`. `a ?? b` da `b` si `a` es `null` o `undefined`; `obj?.prop` accede sin fallar si `obj` no existe. **Template strings** con acentos graves.
# 
# ```js
# const nombre = "Ana", edad = 20;
# console.log(`Hola ${nombre}, el año que viene tendrás ${edad + 1}`);
# const config = {};
# console.log(config?.color ?? "azul");     // azul
# ```
# 
# **Valores *falsy*:** `false`, `0`, `""`, `null`, `undefined`, `NaN`. Cuidado: `0 || 5` da $5$ (usa `??` si $0$ es válido).
# 
# ### Sintaxis clave
# 
# ```javascript
# `texto ${var}`
# a ** b
# a ?? b
# obj?.prop
# valores falsy: 0, "", null, undefined, NaN, false
# ```
# 


ejecutar("js", r'''const nombre = "Luis";
const precio = 12.5;
const cantidad = 3;
console.log(`${nombre} compró ${cantidad} por $${(precio * cantidad).toFixed(2)}`);
console.log(17 % 5, 2 ** 10);
const usuario = { perfil: null };
console.log(usuario.perfil?.edad ?? "sin dato");
console.log(Boolean(0), Boolean("hola"));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Luis compró 3 por $37.50
# 2 1024
# sin dato
# false true
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ??
# 2. ¿Cuál es el resultado de 2 ** 3?
# 3. ¿Es "" verdadero o falso?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Usa el valor derecho si el izquierdo es null o undefined
# 2. 8
# 3. Falso (falsy)
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué sintaxis permite insertar variables en un texto?
# - A) texto(var)
# - B) "texto + var"
# - C) `texto \${var}`
# - D) 'texto {var}'
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Los acentos graves con \${ } crean template strings.
# 
# </details>

# ## JS1.4 · Condicionales
# 
# ### Explicado fácil
# Un condicional es una bifurcación: si hay sol, salgo; si no, me quedo. switch es una tabla de opciones.
# 
# ### Desarrollo
# **Condicionales.**
# 
# ```js
# if (nota >= 14) { console.log("Aprobado"); }
# else if (nota >= 10) { console.log("Supletorio"); }
# else { console.log("Reprobado"); }
# 
# const estado = activo ? "activo" : "inactivo";    // ternario
# switch (dia) {
#   case "sab": case "dom": console.log("Fin de semana"); break;
#   default: console.log("Laborable");
# }
# ```
# 
# En `switch`, el `break` evita que continúe al caso siguiente. Usa `===` en las condiciones y `&&`/`||` como atajos solo cuando sean legibles.
# 
# ### Sintaxis clave
# 
# ```javascript
# if / else if / else
# c ? a : b
# switch (x) { case 1: … break; default: … }
# ```
# 


ejecutar("js", r'''const nota = 15;
if (nota >= 18) {
  console.log("Excelente");
} else if (nota >= 14) {
  console.log("Aprobado");
} else {
  console.log("Reprobado");
}
console.log(nota >= 14 ? "Pasa" : "No pasa");
const dia = 3;
switch (dia) {
  case 1: console.log("Lunes"); break;
  case 3: console.log("Miércoles"); break;
  default: console.log("Otro");
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Aprobado
# Pasa
# Miércoles
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el operador ternario?
# 2. ¿Qué muestra el ejemplo con nota = 10?
# 3. ¿Para qué sirve default?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un if/else en una expresión: c ? a : b
# 2. Reprobado y No pasa
# 3. Para el caso que no coincide con ninguno
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué pasa en un switch si omites break?
# - A) Da error
# - B) Continúa ejecutando el siguiente caso
# - C) Se detiene
# - D) Nada
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Sin break se produce la caída (fall-through).
# 
# </details>

# ## JS1.5 · Bucles
# 
# ### Explicado fácil
# Un bucle repite una tarea: for cuando sabes cuántas veces, while mientras una condición sea cierta, for...of para pasear por cada elemento de una lista.
# 
# ### Desarrollo
# **Bucles.**
# 
# ```js
# for (let i = 0; i < 3; i++) console.log(i);
# for (const x of ["a", "b"]) console.log(x);      // recorre VALORES
# for (const k in { a: 1, b: 2 }) console.log(k);  // recorre CLAVES
# let n = 1; while (n < 100) n *= 2;               // 128
# ```
# 
# `break` sale y `continue` salta a la siguiente vuelta. Para listas, `forEach`, `map` y `filter` suelen ser más claros que un `for` clásico.
# 
# #### 💬 Conversación de estudio: «Primeros pasos en JavaScript»
# 
# **Mentora Elena:** Abre la consola del navegador y escribe console.log("Hola").
# 
# **Alumno Nico:** ¿Cómo guardo un valor?
# 
# **Elena:** Con let si cambia y const si no. Con typeof ves su tipo, y con template strings insertas variables: `Hola ${nombre}`.
# 
# **Nico:** ¿Y la diferencia entre == y ===?
# 
# **Elena:** === compara valor y tipo, sin conversiones; úsalo casi siempre.
# 
# ### Sintaxis clave
# 
# ```javascript
# for (let i = 0; i < n; i++)
# for (const x of lista)
# for (const k in obj)
# while
# break / continue
# ```
# 


ejecutar("js", r'''for (let i = 1; i <= 5; i++) {
  process.stdout.write(i + " ");
}
console.log();
let total = 0, n = 1;
while (n <= 5) { total += n; n++; }
console.log("Suma:", total);
for (const fruta of ["pera", "manzana", "uva"]) {
  console.log("Me gusta la", fruta);
}
const precios = { laptop: 800, mouse: 15 };
for (const clave in precios) console.log(clave, precios[clave]);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 2 3 4 5 
# Suma: 15
# Me gusta la pera
# Me gusta la manzana
# Me gusta la uva
# laptop 800
# mouse 15
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué recorre for...in en un objeto?
# 2. ¿Qué hace continue?
# 3. ¿Cuántas veces corre for (let i=0;i<3;i++)?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sus claves
# 2. Pasa a la siguiente vuelta
# 3. 3
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué bucle recorre los valores de un arreglo?
# - A) loop
# - B) for...in
# - C) for...of
# - D) while only
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. for...of itera sobre los valores.
# 
# </details>

# # Bloque JS2

# ## JS2.1 · Funciones y funciones flecha
# 
# ### Explicado fácil
# Una función es una receta con nombre. La función flecha es la versión corta, como escribir una nota rápida en lugar de una carta formal.
# 
# ### Desarrollo
# **Funciones.** Declaración `function f(a, b) { return a + b }` o **flecha** `const f = (a, b) => a + b`. Admiten parámetros por defecto y *rest* (`...args`); devuelven `undefined` si no hay `return`.
# 
# ```js
# const saludar = (nombre = "amigo") => `Hola, ${nombre}`;
# const suma = (...nums) => nums.reduce((a, b) => a + b, 0);
# console.log(saludar(), suma(1, 2, 3));      // Hola, amigo 6
# [1, 2, 3].forEach(x => console.log(x * 2)); // callback
# ```
# 
# Las funciones son **valores**: se guardan en variables, se pasan como *callbacks* y se devuelven. Las flechas no tienen su propio `this`.
# 
# ### Sintaxis clave
# 
# ```javascript
# function f(a) { return a }
# const f = a => a
# f(a = 0)
# (...args)
# callbacks
# ```
# 


ejecutar("js", r'''function area(base, altura = 1) {
  return base * altura;
}
const saludar = (nombre) => `Hola, ${nombre}`;
const sumar = (...nums) => nums.reduce((a, b) => a + b, 0);
console.log(area(4, 5), area(4));
console.log(saludar("Ana"));
console.log(sumar(1, 2, 3, 4));
const aplicar = (valor, fn) => fn(valor);
console.log(aplicar(5, x => x * x));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 20 4
# Hola, Ana
# 10
# 25
# ```
# 
# </details>

# ### Ejercicios
# 1. Escribe una flecha que devuelva el doble.
# 2. ¿Qué es un callback?
# 3. ¿Qué devuelve una función sin return?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. const doble = n => n * 2
# 2. Una función pasada como argumento
# 3. undefined
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es una función flecha?
# - A) Una clase
# - B) Una función sin parámetros
# - C) Una sintaxis corta para funciones: (x) => …
# - D) Un bucle
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es una forma abreviada de escribir funciones.
# 
# </details>

# ## JS2.2 · Arreglos y sus métodos: map, filter, reduce
# 
# ### Explicado fácil
# map es transformar toda la fruta en jugo; filter es quedarte solo con la fruta madura; reduce es juntar todo en un solo resultado, como sumar todo el dinero de la caja.
# 
# ### Desarrollo
# **Métodos mutantes:** `push`, `pop`, `shift`, `unshift`, `splice`, `sort`. **No mutantes y funcionales:** `map` (transforma), `filter` (selecciona), `reduce` (acumula), `find`, `some`, `every`, `slice`, `includes`, `join`. Se encadenan.
# 
# ```js
# const n = [1, 2, 3, 4, 5, 6];
# const r = n.filter(x => x % 2 === 0).map(x => x ** 2);   // [4, 16, 36]
# console.log(r, r.reduce((a, b) => a + b, 0));            // 56
# const [primero, segundo] = n;                            // desestructuración
# const todos = [...n, 7, 8];                              // spread
# ```
# 
# ### Sintaxis clave
# 
# ```javascript
# arr.map(x => …)
# arr.filter(x => …)
# arr.reduce((acc, x) => …, inicial)
# arr.find
# [...a, ...b]
# const [p, s] = arr
# ```
# 


ejecutar("js", r'''const nums = [1, 2, 3, 4, 5, 6];
const dobles = nums.map(n => n * 2);
const pares = nums.filter(n => n % 2 === 0);
const suma = nums.reduce((acc, n) => acc + n, 0);
console.log(dobles, pares, suma);
const frutas = ["pera", "manzana"];
frutas.push("uva");
console.log(frutas.includes("uva"), frutas.join(" - "));
const [primera, ...resto] = frutas;
console.log(primera, resto);
console.log(nums.find(n => n > 3));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [ 2, 4, 6, 8, 10, 12 ] [ 2, 4, 6 ] 21
# true pera - manzana - uva
# pera [ 'manzana', 'uva' ]
# 4
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué devuelve [1,2,3].map(n => n + 1)?
# 2. ¿Modifica map el arreglo original?
# 3. ¿Cómo copias un arreglo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. [2, 3, 4]
# 2. No, devuelve uno nuevo
# 3. [...arr]
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método reduce un arreglo a un solo valor?
# - A) reduce
# - B) map
# - C) filter
# - D) find
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. reduce acumula todos los elementos.
# 
# </details>

# ## JS2.3 · Objetos y desestructuración
# 
# ### Explicado fácil
# Un objeto es una ficha con campos con nombre: nombre, edad, ciudad. Es como una cédula: cada dato tiene su etiqueta.
# 
# ### Desarrollo
# **Objetos.** Pares clave–valor entre llaves; acceso con punto o corchetes; se agregan, cambian y eliminan propiedades en cualquier momento. Un **método** es una función dentro de un objeto.
# 
# ```js
# const persona = { nombre: "Ana", edad: 20, saludar() { return `Hola, soy ${this.nombre}`; } };
# persona.ciudad = "Quito";
# const { nombre, edad } = persona;                 // desestructuración
# const copia = { ...persona, edad: 21 };           // spread: copia con cambio
# console.log(Object.keys(persona), persona.saludar());
# ```
# 
# `Object.keys`, `Object.values` y `Object.entries` listan el contenido.
# 
# ### Sintaxis clave
# 
# ```javascript
# const o = { clave: valor }
# o.clave
# Object.keys(o)
# const { a, b } = o
# { ...o, nueva: 1 }
# ```
# 


ejecutar("js", r'''const persona = {
  nombre: "Ana",
  edad: 28,
  saludar() { return `Soy ${this.nombre}`; }
};
persona.ciudad = "Quito";
const { nombre, edad } = persona;
console.log(nombre, edad);
console.log(persona.saludar());
console.log(Object.keys(persona));
const actualizado = { ...persona, edad: 29 };
console.log(actualizado.edad, persona.edad);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ana 28
# Soy Ana
# [ 'nombre', 'edad', 'saludar', 'ciudad' ]
# 29 28
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace Object.keys(o)?
# 2. ¿Qué es un método?
# 3. ¿Qué hace { ...a, x: 1 }?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve un arreglo con las claves
# 2. Una función guardada en un objeto
# 3. Copia a y agrega o cambia x
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se accede a la propiedad edad de un objeto p?
# - A) p.edad
# - B) p->edad
# - C) p(edad)
# - D) p::edad
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Con notación de punto: p.edad.
# 
# </details>

# ## JS2.4 · JSON: el formato de los datos
# 
# ### Explicado fácil
# JSON es el idioma común para intercambiar datos entre programas, como un formulario estándar que todos entienden. Parece un objeto de JavaScript, pero es texto.
# 
# ### Desarrollo
# **JSON** es un formato de texto para datos: objetos `{}`, arreglos `[]`, cadenas, números, `true`, `false`, `null`. Las **claves van siempre con comillas dobles**.
# 
# ```js
# const obj = { id: 1, nombre: "Ana", tags: ["a", "b"] };
# const texto = JSON.stringify(obj);          // '{"id":1,"nombre":"Ana","tags":["a","b"]}'
# const de_nuevo = JSON.parse(texto);
# console.log(de_nuevo.tags[1]);              // b
# ```
# 
# Las APIs web casi siempre devuelven JSON; es la base para configuraciones y para transmitir datos entre cliente y servidor.
# 
# ### Sintaxis clave
# 
# ```javascript
# JSON.stringify(obj)
# JSON.parse(texto)
# claves con comillas dobles
# ```
# 


ejecutar("js", r'''const producto = { id: 1, nombre: "Laptop", precio: 800, etiquetas: ["tech", "oficina"] };
const texto = JSON.stringify(producto);
console.log(texto);
const copia = JSON.parse(texto);
console.log(copia.etiquetas[1]);
console.log(JSON.stringify(producto, null, 2));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# {"id":1,"nombre":"Laptop","precio":800,"etiquetas":["tech","oficina"]}
# oficina
# {
#   "id": 1,
#   "nombre": "Laptop",
#   "precio": 800,
#   "etiquetas": [
#     "tech",
#     "oficina"
#   ]
# }
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comillas exige JSON en las claves?
# 2. ¿Qué hace JSON.parse?
# 3. ¿Para qué se usa JSON en las APIs?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dobles
# 2. Convierte texto JSON en un objeto
# 3. Para intercambiar datos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué convierte un objeto en texto JSON?
# - A) JSON.text
# - B) JSON.stringify
# - C) toString
# - D) JSON.parse
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. stringify serializa; parse hace el camino inverso.
# 
# </details>

# ## JS2.5 · El DOM: manipular la página
# 
# ### Explicado fácil
# El DOM es el 'mapa' de la página web que el navegador construye. JavaScript puede leer ese mapa y cambiar cualquier parte: un texto, un color, un botón.
# 
# ### Desarrollo
# **DOM.** Representación en árbol de la página. Se selecciona con `document.querySelector('#id')` o `querySelectorAll('.clase')`, se modifica con `textContent`, `classList`, `style`, y se reacciona a eventos con `addEventListener`.
# 
# ```html
# <button id="btn">Contar</button> <p id="out">0</p>
# <script>
#   let n = 0;
#   document.querySelector("#btn").addEventListener("click", () => {
#     document.querySelector("#out").textContent = ++n;
#   });
# </script>
# ```
# 
# El código del DOM solo funciona en el navegador, no en Node.js. React y Vue automatizan este trabajo.
# 
# #### 💬 Conversación de estudio: «Arreglos y objetos»
# 
# **Profesor Camilo:** Tienes [1, 2, 3, 4]. ¿Cómo obtienes los dobles?
# 
# **Alumna Daniela:** Con map: arr.map(x => x * 2). Con filter me quedo con los pares y con reduce sumo.
# 
# **Camilo:** ¿Y un objeto?
# 
# **Daniela:** Pares clave–valor; con desestructuración saco campos: const { nombre } = persona. JSON es el texto para intercambiar objetos, y con el DOM cambio la página.
# 
# ### Sintaxis clave
# 
# ```javascript
# document.querySelector("…")
# el.textContent = "…"
# el.classList.add("clase")
# el.addEventListener("click", fn)
# ```
# 

# *Este ejemplo se pega en la consola del navegador (F12) o en un archivo HTML; aquí se muestra el código.*
# 
# ```javascript
# <button id="btn">Haz clic</button>
# <p id="msg"></p>
# <script>
#   const btn = document.querySelector("#btn");
#   let veces = 0;
#   btn.addEventListener("click", () => {
#     veces++;
#     document.querySelector("#msg").textContent = `Clics: ${veces}`;
#   });
# </script>
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (En el navegador) Cada clic sube el contador y muestra: Clics: 1, Clics: 2…
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué escucha addEventListener?
# 2. ¿Funciona document en Node.js?
# 3. ¿Qué propiedad cambia el texto de un elemento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Eventos como click o keydown
# 2. No, es propio del navegador
# 3. textContent
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método selecciona un elemento por su selector CSS?
# - A) select()
# - B) getElement
# - C) querySelector
# - D) findNode
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. querySelector recibe un selector CSS.
# 
# </details>

# # Bloque JS3

# ## JS3.1 · Asincronía: promesas y async/await
# 
# ### Explicado fácil
# Pedir una pizza no te obliga a quedarte parado esperando: sigues con tus cosas y cuando llega suena el timbre. Las promesas y async/await permiten que el programa no se congele mientras espera datos de internet o de un archivo.
# 
# ### Desarrollo
# **Asincronía.** JavaScript tiene **un solo hilo**, pero maneja tareas lentas sin bloquear. Una **Promise** representa un valor futuro: *pendiente*, *cumplida* o *rechazada*. Se encadena con `.then()`/`.catch()`; `async/await` lo hace leer como código normal.
# 
# ```js
# const esperar = ms => new Promise(res => setTimeout(res, ms));
# async function main() {
#   console.log("inicio");
#   await esperar(1000);
#   console.log("1 segundo después");
# }
# main();
# ```
# 
# Una función `async` siempre devuelve una promesa. `Promise.all([...])` espera varias en paralelo.
# 
# ### Sintaxis clave
# 
# ```javascript
# new Promise(…)
# .then()
# .catch()
# async function f() { await … }
# Promise.all([…])
# ```
# 


ejecutar("js", r'''const esperar = (ms, valor) => new Promise(resolve => setTimeout(() => resolve(valor), ms));

async function principal() {
  console.log("Pidiendo datos...");
  const a = await esperar(100, "datos A");
  console.log(a);
  const [b, c] = await Promise.all([esperar(50, "datos B"), esperar(80, "datos C")]);
  console.log(b, c);
  try {
    await Promise.reject(new Error("falló"));
  } catch (e) {
    console.log("Error capturado:", e.message);
  }
}
principal();
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Pidiendo datos...
# datos A
# datos B datos C
# Error capturado: falló
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué estados tiene una Promise?
# 2. ¿Cómo manejas errores con async/await?
# 3. ¿Qué hace Promise.all?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pendiente, cumplida y rechazada
# 2. Con try/catch
# 3. Espera a que varias promesas terminen en paralelo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra espera el resultado de una promesa?
# - A) then only
# - B) wait
# - C) await
# - D) pause
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. await pausa la función async hasta que la promesa se resuelva.
# 
# </details>

# ## JS3.2 · Clases y herencia
# 
# ### Explicado fácil
# Una clase es un molde para crear objetos parecidos, como el molde de galletas. La herencia permite crear un molde nuevo a partir de otro y agregarle detalles.
# 
# ### Desarrollo
# **Clases.** Un molde con `constructor` y métodos; `new` crea instancias; `extends` hereda y `super()` llama al constructor del padre; `#campo` es privado; `static` define métodos de la clase. Son azúcar sintáctico sobre los *prototipos*.
# 
# ```js
# class Cuenta {
#   #saldo = 0;
#   depositar(m) { if (m <= 0) throw new Error("Monto inválido"); this.#saldo += m; }
#   get saldo() { return this.#saldo; }
# }
# class Ahorro extends Cuenta { static tasa = 0.03; }
# const c = new Ahorro(); c.depositar(100); console.log(c.saldo);  // 100
# ```
# 
# ### Sintaxis clave
# 
# ```javascript
# class A { constructor() { } método() { } }
# extends
# super()
# #privado
# static
# ```
# 


ejecutar("js", r'''class Animal {
  constructor(nombre) { this.nombre = nombre; }
  hablar() { return `${this.nombre} hace un sonido`; }
}
class Perro extends Animal {
  hablar() { return `${this.nombre} dice Guau`; }
}
class Cuenta {
  #saldo = 0;
  depositar(m) { this.#saldo += m; }
  get saldo() { return this.#saldo; }
}
console.log(new Animal("Bicho").hablar());
console.log(new Perro("Rex").hablar());
const c = new Cuenta();
c.depositar(50);
console.log(c.saldo);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Bicho hace un sonido
# Rex dice Guau
# 50
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve extends?
# 2. ¿Qué es el constructor?
# 3. ¿Qué hace super()?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para heredar de otra clase
# 2. El método que inicializa el objeto
# 3. Llama al constructor de la clase padre
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se marca un campo privado en una clase?
# - A) _campo obligatorio
# - B) #campo
# - C) hidden
# - D) private
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El prefijo # hace el campo privado.
# 
# </details>

# ## JS3.3 · Manejo de errores y depuración
# 
# ### Explicado fácil
# Los errores son normales; lo importante es atraparlos y entender qué pasó, como un médico que lee los síntomas.
# 
# ### Desarrollo
# **Errores.** `try { } catch (e) { } finally { }` captura; `throw new Error("mensaje")` lanza uno propio. Tipos comunes: `TypeError`, `ReferenceError`, `SyntaxError`.
# 
# ```js
# try {
#   JSON.parse("{mal}");
# } catch (e) {
#   console.error("JSON inválido:", e.message);
# } finally {
#   console.log("fin");
# }
# ```
# 
# **Depurar:** `console.log`, `console.table`, `console.error`, el depurador del navegador (puntos de interrupción, `debugger`) y la pestaña *Network*. Valida siempre los datos de fuera y escribe mensajes de error claros.
# 
# ### Sintaxis clave
# 
# ```javascript
# try / catch / finally
# throw new Error("…")
# console.table
# debugger
# ```
# 


ejecutar("js", r'''function dividir(a, b) {
  if (b === 0) throw new Error("No se puede dividir entre cero");
  return a / b;
}
try {
  console.log(dividir(10, 2));
  console.log(dividir(1, 0));
} catch (e) {
  console.log("Error:", e.message);
} finally {
  console.log("Listo");
}
try {
  null.nombre;
} catch (e) {
  console.log(e.name);
}
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5
# Error: No se puede dividir entre cero
# Listo
# TypeError
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué error da null.x?
# 2. ¿Qué muestra console.table?
# 3. ¿Para qué sirve finally?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. TypeError
# 2. Una tabla con los datos
# 3. Para código que siempre debe ejecutarse
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra lanza un error propio?
# - A) error
# - B) throw
# - C) fail
# - D) raise
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. throw lanza una excepción.
# 
# </details>

# ## JS3.4 · Consumir una API con fetch
# 
# ### Explicado fácil
# Una API es un mostrador de servicio: pides datos con una dirección y el servidor te los devuelve, normalmente en JSON. fetch es la función con la que haces el pedido desde JavaScript.
# 
# ### Desarrollo
# **fetch.** `fetch(url)` devuelve una promesa con la respuesta; `response.json()` la convierte en objeto; se revisa `response.ok`. Métodos HTTP: `GET` (leer), `POST` (crear), `PUT`/`PATCH` (actualizar), `DELETE` (borrar).
# 
# ```js
# async function crear(datos) {
#   const r = await fetch("/api/productos", {
#     method: "POST",
#     headers: { "Content-Type": "application/json" },
#     body: JSON.stringify(datos),
#   });
#   if (!r.ok) throw new Error(`Error ${r.status}`);
#   return r.json();
# }
# ```
# 
# `fetch` **no** rechaza por un 404 o 500: hay que revisar `r.ok`. Maneja también los errores de red.
# 
# ### Sintaxis clave
# 
# ```javascript
# const r = await fetch(url)
# await r.json()
# r.ok
# method: "POST"
# body: JSON.stringify(datos)
# ```
# 


ejecutar("js", r'''async function obtenerUsuarios() {
  const respuesta = await fetch("https://jsonplaceholder.typicode.com/users?_limit=2");
  if (!respuesta.ok) throw new Error("Error " + respuesta.status);
  const usuarios = await respuesta.json();
  for (const u of usuarios) console.log(u.id, u.name);
}
obtenerUsuarios().catch(e => console.log("Falló:", e.message));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 Leanne Graham
# 2 Ervin Howell
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace response.json()?
# 2. ¿Qué es response.ok?
# 3. ¿Qué método HTTP crea un recurso?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Convierte el cuerpo de la respuesta en un objeto
# 2. Indica si el estado HTTP fue exitoso (200 a 299)
# 3. POST
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método HTTP se usa para leer datos?
# - A) POST
# - B) DELETE
# - C) PUT
# - D) GET
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. GET solicita información.
# 
# </details>

# ## JS3.5 · Proyecto: lista de tareas
# 
# ### Explicado fácil
# Una lista de tareas es el primer proyecto de casi todos los programadores: agregar, marcar como hecha, borrar y contar. Reúne arreglos, objetos y funciones en algo útil.
# 
# ### Desarrollo
# **Estado y funciones.** El estado (la lista de tareas) es un arreglo de objetos `{ id, texto, hecha }`. Cada operación devuelve un estado nuevo: agregar, completar, borrar.
# 
# ```js
# const agregar = (t, texto) => [...t, { id: Date.now(), texto, hecha: false }];
# const completar = (t, id) => t.map(x => x.id === id ? { ...x, hecha: true } : x);
# const borrar = (t, id) => t.filter(x => x.id !== id);
# localStorage.setItem("tareas", JSON.stringify(tareas));   // persistir
# ```
# 
# Después se conecta con el DOM para pintar la lista y con `localStorage` para que no se pierda al recargar. Separar **lógica** y **presentación** facilita las pruebas.
# 
# #### 💬 Conversación de estudio: «JavaScript moderno»
# 
# **Líder Ximena:** Una promesa es un valor que llegará en el futuro. ¿Cómo la usas?
# 
# **Dev Pablo:** Con .then() o, mejor, con async/await, que hace que el código se lea de arriba abajo.
# 
# **Ximena:** ¿Cómo pides datos a una API?
# 
# **Pablo:** const r = await fetch(url); const datos = await r.json();. Y siempre dentro de try/catch para manejar errores de red.
# 
# **Ximena:** ¿Y para la lista de tareas?
# 
# **Pablo:** Un arreglo de objetos, funciones para agregar y borrar, clases si el proyecto crece, y render al DOM cada vez que cambia el estado.
# 
# ### Sintaxis clave
# 
# ```javascript
# estado = [{ id, texto, hecha }]
# agregar / completar / borrar
# render
# localStorage
# ```
# 


ejecutar("js", r'''let tareas = [];
let nextId = 1;
const agregar = (texto) => { tareas = [...tareas, { id: nextId++, texto, hecha: false }]; };
const completar = (id) => { tareas = tareas.map(t => t.id === id ? { ...t, hecha: true } : t); };
const borrar = (id) => { tareas = tareas.filter(t => t.id !== id); };
agregar("Estudiar JavaScript");
agregar("Hacer ejercicio");
agregar("Leer");
completar(1);
borrar(2);
console.log(tareas);
console.log("Pendientes:", tareas.filter(t => !t.hecha).length);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [
#   { id: 1, texto: 'Estudiar JavaScript', hecha: true },
#   { id: 3, texto: 'Leer', hecha: false }
# ]
# Pendientes: 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve localStorage?
# 2. ¿Cómo borras una tarea con filter?
# 3. ¿Por qué separar lógica de presentación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para guardar datos en el navegador
# 2. tareas.filter(t => t.id !== id)
# 3. Para poder probar y cambiar cada parte por separado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué guarda el estado de una lista de tareas?
# - A) Un arreglo de objetos
# - B) Una sola cadena
# - C) Un número
# - D) Un booleano
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cada tarea es un objeto dentro de un arreglo.
# 
# </details>

# # Bloque JS4

# ## JS4.1 · Promesas y async/await
# 
# ### Explicado fácil
# Una promesa es un pagaré: 'te daré el resultado luego'. async/await te deja escribir esperas como si fueran líneas normales, sin quedar atascado en callbacks anidados.
# 
# ### Desarrollo
# **Combinar promesas.** `Promise.all` (todas; falla si una falla), `Promise.allSettled` (espera todas y reporta cada resultado), `Promise.race` (la primera que termine), `Promise.any` (la primera exitosa). Los errores se capturan con `try/catch`.
# 
# ```js
# const [a, b] = await Promise.all([fetch("/a"), fetch("/b")]);   // en paralelo
# const resultados = await Promise.allSettled([p1, p2, p3]);
# ```
# 
# **Error clásico:** usar `await` dentro de un `for` cuando las tareas son independientes (las vuelve secuenciales y lentas); mejor lanzar todas y esperar con `Promise.all`.
# 
# ### Sintaxis clave
# 
# ```javascript
# Promise
# then / catch
# async / await
# Promise.all
# allSettled
# race
# any
# ```
# 


ejecutar("js", r'''const espera = (ms, v) => new Promise(r => setTimeout(() => r(v), ms));
async function main() {
  const a = await espera(50, "A");
  const b = await espera(50, "B");
  console.log(a, b);
  const [c, d] = await Promise.all([espera(50, "C"), espera(50, "D")]);
  console.log(c, d);
  const r = await Promise.allSettled([espera(10, 1), Promise.reject(new Error("falló"))]);
  console.log(r.map(x => x.status));
}
main();
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A B
# C D
# [ 'fulfilled', 'rejected' ]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué devuelve una función async?
# 2. ¿Qué espera allSettled?
# 3. ¿Para qué sirve await?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una promesa
# 2. A todas, sin importar si fallan
# 3. Para esperar el resultado de una promesa
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace Promise.all?
# - A) Espera a todas y falla si una falla
# - B) Espera solo a la primera
# - C) Ignora errores
# - D) Cancela promesas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Devuelve un arreglo con todos los resultados o rechaza al primer error.
# 
# </details>

# ## JS4.2 · El bucle de eventos (event loop)
# 
# ### Explicado fácil
# JavaScript tiene un solo mesero que atiende de a una mesa por vez, pero anota los pedidos largos y vuelve cuando están listos. Ese mesero es el event loop.
# 
# ### Desarrollo
# **Event loop.** JS ejecuta en un hilo con una **pila de llamadas**. Las tareas asíncronas pasan a colas: **microtareas** (promesas, `queueMicrotask`) tienen prioridad sobre las **macrotareas** (`setTimeout`, eventos de E/S). Orden: código síncrono $\to$ microtareas $\to$ siguiente macrotarea.
# 
# ```js
# console.log("A");
# setTimeout(() => console.log("B"), 0);
# Promise.resolve().then(() => console.log("C"));
# console.log("D");          // A D C B
# ```
# 
# Un cálculo pesado **bloquea todo**; se soluciona con *Web Workers* o `worker_threads`, o partiendo el trabajo.
# 
# ### Sintaxis clave
# 
# ```javascript
# pila
# microtareas
# macrotareas
# setTimeout
# queueMicrotask
# Web Workers
# ```
# 


ejecutar("js", r'''console.log("1 síncrono");
setTimeout(() => console.log("4 macrotarea"), 0);
Promise.resolve().then(() => console.log("3 microtarea"));
console.log("2 síncrono");
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1 síncrono
# 2 síncrono
# 3 microtarea
# 4 macrotarea
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuántos hilos usa el JS principal?
# 2. ¿Qué bloquea el event loop?
# 3. ¿Cómo evitar el bloqueo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno
# 2. Cálculos pesados síncronos
# 3. Workers o dividir el trabajo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué se ejecuta antes?
# - A) Depende del navegador
# - B) setTimeout 0
# - C) Una microtarea de promesa
# - D) Ambas a la vez
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las microtareas van antes que las macrotareas.
# 
# </details>

# ## JS4.3 · Módulos ES y clases modernas
# 
# ### Explicado fácil
# Los módulos son cajones separados con etiqueta: cada archivo exporta lo que quiere compartir e importa lo que necesita. Las clases son moldes para crear objetos parecidos.
# 
# ### Desarrollo
# **Módulos ES.** `export` / `import` (nombrados y por defecto) organizan el código; en Node se usa `"type": "module"` o la extensión `.mjs`.
# 
# ```js
# // util.js
# export const IVA = 0.15;
# export default function total(p) { return p * (1 + IVA); }
# // main.js
# import total, { IVA } from "./util.js";
# ```
# 
# Las clases tienen `constructor`, getters/setters, campos privados `#`, `static` y herencia. También se pueden crear objetos con **funciones fábrica** y composición: prefiere composición sobre herencia profunda.
# 
# ### Sintaxis clave
# 
# ```javascript
# export / import
# class
# extends
# super
# #privado
# static
# getters
# ```
# 


ejecutar("js", r'''class Cuenta {
  #saldo = 0;
  constructor(titular) { this.titular = titular; }
  depositar(m) { if (m <= 0) throw new Error("monto inválido"); this.#saldo += m; return this; }
  get saldo() { return this.#saldo; }
  static desde(obj) { return new Cuenta(obj.titular); }
}
class Ahorro extends Cuenta {
  interes(p) { return this.saldo * p; }
}
const c = new Ahorro("Ana").depositar(1000);
console.log(c.saldo, c.interes(0.05));
console.log(c.saldo === 1000, c.hasOwnProperty("saldo"));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1000 50
# true false
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace extends?
# 2. ¿Qué es un getter?
# 3. ¿Qué ventaja da export?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Hereda de otra clase
# 2. Una propiedad calculada al leerla
# 3. Compartir funciones entre archivos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se declara un campo privado en una clase?
# - A) _x
# - B) private x
# - C) \$x
# - D) #x
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El prefijo # lo hace realmente privado.
# 
# </details>

# ## JS4.4 · Iteradores, generadores y Symbol
# 
# ### Explicado fácil
# Un generador es una máquina de caramelos que entrega uno cada vez que lo pides, sin fabricar todos de golpe. Sirve para listas enormes o infinitas.
# 
# ### Desarrollo
# **Iterables.** Un objeto es iterable si implementa `[Symbol.iterator]()`, que devuelve un objeto con `next()`. Los **generadores** (`function*` con `yield`) producen valores perezosamente y pueden pausarse. `for…of`, spread y desestructuración consumen iterables; `async function*` con `for await…of` procesa flujos.
# 
# ```js
# function* naturales() { let i = 1; while (true) yield i++; }
# const it = naturales();
# console.log(it.next().value, it.next().value);   // 1 2
# ```
# 
# `Map`, `Set`, `WeakMap` y `WeakSet` complementan a los objetos.
# 
# ### Sintaxis clave
# 
# ```javascript
# Symbol.iterator
# function*
# yield
# for…of
# for await
# Map
# Set
# WeakMap
# ```
# 


ejecutar("js", r'''function* fibonacci() {
  let [a, b] = [0, 1];
  while (true) { yield a; [a, b] = [b, a + b]; }
}
const primeros = [];
for (const n of fibonacci()) { if (n > 50) break; primeros.push(n); }
console.log(primeros);
const m = new Map([["a", 1], ["b", 2]]);
console.log([...m.keys()], new Set([1, 2, 2, 3]).size);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# [
#   0, 1,  1,  2,  3,
#   5, 8, 13, 21, 34
# ]
# [ 'a', 'b' ] 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué estructura elimina duplicados?
# 2. ¿Qué es un iterable?
# 3. ¿Para qué sirve for await…of?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Set
# 2. Un objeto recorrible con for…of
# 3. Para recorrer flujos asíncronos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué palabra entrega un valor desde un generador?
# - A) push
# - B) return
# - C) yield
# - D) emit
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. yield pausa y entrega un valor.
# 
# </details>

# ## JS4.5 · Manejo de errores, closures y patrones funcionales
# 
# ### Explicado fácil
# Un closure es una mochila: la función se lleva consigo las variables del lugar donde nació. Es la base de muchos patrones, como contadores privados y funciones parciales.
# 
# ### Desarrollo
# **Errores propios.** `class MiError extends Error` con la propiedad `cause`; en promesas, siempre maneja rechazos y escucha `unhandledrejection`.
# 
# **Patrones funcionales.** *Closures* (la función recuerda su entorno), *currying*, composición (`pipe`/`compose`), memoización, *debounce* y *throttle*.
# 
# ```js
# const contador = () => { let n = 0; return () => ++n; };   // closure
# const c = contador(); c(); console.log(c());                // 2
# const memo = f => { const m = new Map(); return x => m.get(x) ?? (m.set(x, f(x)), m.get(x)); };
# ```
# 
# **Inmutabilidad:** spread, `Object.freeze`, `structuredClone`.
# 
# #### 💬 Conversación de estudio: «Cómo funciona por dentro»
# 
# **Ingeniera Gabriela:** JavaScript tiene un solo hilo. ¿Cómo hace asincronía?
# 
# **Alumno Hugo:** Con el event loop: ejecuta la pila de llamadas y, cuando está libre, toma tareas pendientes. Las promesas pasan antes por la cola de microtareas.
# 
# **Gabriela:** ¿Y qué es un closure?
# 
# **Hugo:** Una función que recuerda las variables del lugar donde nació. Los módulos ES organizan el código con import y export.
# 
# ### Sintaxis clave
# 
# ```javascript
# try / catch
# Error.cause
# closure
# currying
# memoización
# ?.
# ??
# structuredClone
# ```
# 


ejecutar("js", r'''const memo = fn => { const c = new Map(); return n => c.has(n) ? c.get(n) : (c.set(n, fn(n)), c.get(n)); };
let llamadas = 0;
const cuadrado = memo(n => { llamadas++; return n * n; });
cuadrado(9); cuadrado(9); cuadrado(9);
console.log(llamadas);
class ErrorValidacion extends Error {}
try { throw new ErrorValidacion("edad inválida", { cause: "negativa" }); }
catch (e) { console.log(e instanceof ErrorValidacion, e.message, e.cause); }
const u = { perfil: null };
console.log(u.perfil?.nombre ?? "anónimo");
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 1
# true edad inválida negativa
# anónimo
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un closure?
# 2. ¿Qué hace ?.
# 3. ¿Qué es memoizar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una función que recuerda su entorno de creación
# 2. Evita error si el valor intermedio es null o undefined
# 3. Guardar resultados para no recalcular
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace el operador ??
# - A) Usa el valor derecho si el izquierdo es null o undefined
# - B) Compara tipos
# - C) Suma
# - D) Niega
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Nulo coalescente.
# 
# </details>

# # Bloque JS5

# ## JS5.1 · TypeScript: tipos que previenen errores
# 
# ### Explicado fácil
# TypeScript es JavaScript con etiquetas de seguridad: el editor te avisa cuando intentas meter texto donde va un número, antes de ejecutar.
# 
# ### Desarrollo
# **TypeScript** añade **tipos estáticos**: `interface` y `type`, uniones (`string | number`), literales, genéricos `<T>`, utilidades (`Partial`, `Pick`, `Omit`, `Record`, `ReturnType`), *narrowing* con `typeof`/`in`/discriminantes, y `unknown` en lugar de `any`. Se configura con `tsconfig.json` (`strict: true`) y se compila a JavaScript.
# 
# ```ts
# interface Usuario { id: number; nombre: string; email?: string }
# function saludar(u: Usuario): string { return `Hola ${u.nombre}`; }
# type Resultado = { ok: true; dato: Usuario } | { ok: false; error: string };
# ```
# 
# Los tipos se **borran en ejecución**: para datos externos hay que validar (por ejemplo con Zod).
# 
# ### Sintaxis clave
# 
# ```javascript
# interface
# type
# unión
# genéricos
# Partial / Pick / Omit
# unknown
# strict
# Zod
# ```
# 

# *Este ejemplo se pega en la consola del navegador (F12) o en un archivo HTML; aquí se muestra el código.*
# 
# ```javascript
# // Ejemplo en TypeScript (no se ejecuta en Node sin compilar)
# type Resultado<T> = { ok: true; valor: T } | { ok: false; error: string };
# 
# function dividir(a: number, b: number): Resultado<number> {
#   return b === 0 ? { ok: false, error: "división por cero" } : { ok: true, valor: a / b };
# }
# const r = dividir(10, 2);
# if (r.ok) console.log(r.valor); else console.log(r.error);
# ```

# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace Partial<T>?
# 2. ¿Por qué validar datos externos con Zod?
# 3. ¿Qué activa strict?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Vuelve opcionales todas las propiedades
# 2. Porque los tipos desaparecen en ejecución
# 3. Comprobaciones de tipo más estrictas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué tipo es más seguro que any?
# - A) void
# - B) unknown
# - C) never
# - D) object
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. unknown obliga a comprobar el tipo antes de usarlo.
# 
# </details>

# ## JS5.2 · Node.js: servidores, streams y variables de entorno
# 
# ### Explicado fácil
# Node es JavaScript fuera del navegador: lee archivos, abre servidores y habla con bases de datos. Los streams son tuberías: procesas un archivo enorme por trocitos sin llenarlo todo en memoria.
# 
# ### Desarrollo
# **Node.js.** Módulos: `fs/promises`, `path`, `http`, `events`, `stream`, `worker_threads`, `node:test`. Frameworks: Express, Fastify, NestJS. **Streams** (`Readable`, `Writable`, `Transform`, `pipeline`) para datos grandes. Configuración con `process.env` y archivos `.env`; **nunca** secretos en el código. Paquetes: `npm`/`pnpm`, `package-lock.json`, `npm audit`.
# 
# ```js
# import { createServer } from "node:http";
# createServer((req, res) => res.end("Hola")).listen(process.env.PORT ?? 3000);
# ```
# 
# Buenas prácticas: manejar `SIGTERM` para apagar con elegancia, *logs* estructurados (`pino`) y validar la entrada.
# 
# ### Sintaxis clave
# 
# ```javascript
# fs/promises
# http
# EventEmitter
# streams
# process.env
# Express / Fastify
# pino
# SIGTERM
# ```
# 


ejecutar("js", r'''const { Readable, Transform } = require("node:stream");
const { pipeline } = require("node:stream/promises");
const mayus = new Transform({ transform(chunk, enc, cb) { cb(null, chunk.toString().toUpperCase()); } });
const salida = [];
const destino = new (require("node:stream").Writable)({ write(c, e, cb) { salida.push(c.toString()); cb(); } });
pipeline(Readable.from(["hola ", "mundo"]), mayus, destino).then(() => console.log(salida.join("")));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# HOLA MUNDO
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Dónde se guardan los secretos?
# 2. ¿Qué es EventEmitter?
# 3. ¿Qué hace npm audit?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En variables de entorno, no en el código
# 2. Una clase para emitir y escuchar eventos
# 3. Revisa vulnerabilidades en dependencias
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirven los streams?
# - A) Para dibujar
# - B) Para cifrar
# - C) Para compilar
# - D) Para procesar datos por partes sin cargarlos todos
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Ahorran memoria con datos grandes.
# 
# </details>

# ## JS5.3 · Rendimiento en el navegador
# 
# ### Explicado fácil
# Una página rápida se siente bien. El truco: descargar menos, ejecutar menos y no bloquear al usuario.
# 
# ### Desarrollo
# **Core Web Vitals.** **LCP** (carga del contenido principal), **INP** (respuesta a la interacción) y **CLS** (estabilidad visual).
# 
# **Técnicas.** División de código (*code splitting*) y carga diferida (*lazy loading*); compresión y caché; imágenes modernas (WebP/AVIF); fuentes optimizadas; evitar reflujos del DOM (leer y escribir por lotes); delegación de eventos; virtualización de listas largas; `requestAnimationFrame` para animaciones; *Web Workers* para cálculo pesado. Se mide con **Lighthouse** y el panel *Performance*; primero medir, luego optimizar.
# 
# ### Sintaxis clave
# 
# ```javascript
# LCP
# INP
# CLS
# code splitting
# lazy loading
# requestAnimationFrame
# Web Workers
# Lighthouse
# ```
# 


ejecutar("js", r'''const t0 = performance.now();
let suma = 0;
for (let i = 0; i < 1e6; i++) suma += i;
const ms = performance.now() - t0;
console.log(suma, ms >= 0);
// Regla: medir primero; optimizar solo lo que mide lento.
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 499999500000 true
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es code splitting?
# 2. ¿Qué herramienta audita rendimiento?
# 3. ¿Para qué un Web Worker?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dividir el JS en partes que se cargan cuando se necesitan
# 2. Lighthouse
# 3. Para cálculos pesados fuera del hilo principal
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué mide CLS?
# - A) Estabilidad visual
# - B) Velocidad de red
# - C) Memoria
# - D) Uso de CPU
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cumulative Layout Shift: saltos de diseño.
# 
# </details>

# ## JS5.4 · Pruebas y calidad: Vitest, Jest, Playwright
# 
# ### Explicado fácil
# Una app sin pruebas es como puente sin inspección. Las pruebas unitarias revisan piezas; las de extremo a extremo manejan el navegador como un usuario.
# 
# ### Desarrollo
# **Pruebas.** Unitarias con Vitest, Jest o `node:test` (`describe`, `it`, `expect`); dobles (*mocks*, *spies*); componentes con Testing Library; extremo a extremo con Playwright o Cypress.
# 
# ```js
# import { describe, it, expect } from "vitest";
# describe("suma", () => { it("suma dos números", () => expect(suma(2, 3)).toBe(5)); });
# ```
# 
# **Calidad estática:** ESLint, Prettier, TypeScript. Cobertura con c8/istanbul. **CI** (GitHub Actions): instalar, lintear, probar y construir en cada cambio. Principio: probar **comportamiento**, no detalles internos.
# 
# ### Sintaxis clave
# 
# ```javascript
# describe / it / expect
# mock
# Testing Library
# Playwright
# ESLint
# Prettier
# CI
# ```
# 


ejecutar("js", r'''const test = require("node:test");
const assert = require("node:assert");
const suma = (a, b) => a + b;
test("suma dos números", () => { assert.strictEqual(suma(2, 3), 5); });
test("suma negativos", () => { assert.strictEqual(suma(-1, -1), -2); });
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ✔ suma dos números
# ✔ suma negativos
# 2 pruebas pasaron, 0 fallaron
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ESLint?
# 2. ¿Qué es un mock?
# 3. ¿Qué se prueba, comportamiento o detalles internos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Detecta errores y problemas de estilo
# 2. Un doble de prueba que reemplaza una dependencia
# 3. Comportamiento
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué herramienta automatiza un navegador para pruebas E2E?
# - A) Playwright
# - B) Prettier
# - C) ESLint
# - D) Webpack
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Playwright o Cypress.
# 
# </details>

# ## JS5.5 · Seguridad web: XSS, CSRF, CORS y dependencias
# 
# ### Explicado fácil
# Nunca confíes en lo que escribe el usuario. Es como recibir paquetes: se inspeccionan antes de abrirlos.
# 
# ### Desarrollo
# **XSS** (inyección de scripts): escapar la salida, usar `textContent` en vez de `innerHTML`, sanitizar HTML (DOMPurify) y definir *Content-Security-Policy*. **CSRF** (peticiones falsas desde otro sitio): `SameSite` en cookies y tokens. **CORS** controla qué orígenes pueden llamar a tu API.
# 
# **Autenticación.** Cookies `HttpOnly` y `Secure`; JWT con caducidad corta; OAuth2/OIDC. **Inyección SQL:** consultas parametrizadas. Auditoría de dependencias con `npm audit`; nunca confiar en datos del cliente.
# 
# ### Sintaxis clave
# 
# ```javascript
# XSS
# CSP
# CSRF
# SameSite
# CORS
# HttpOnly
# consultas parametrizadas
# npm audit
# ```
# 


ejecutar("js", r'''const entrada = "<img src=x onerror=alert(1)>";
const escapar = s => s.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
console.log(escapar(entrada));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# &lt;img src=x onerror=alert(1)&gt;
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué atributo evita que JS lea la cookie?
# 2. ¿Qué controla CORS?
# 3. ¿Cómo se evita la inyección SQL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. HttpOnly
# 2. Qué orígenes pueden llamar a tu API
# 3. Con consultas parametrizadas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué previene XSS al mostrar texto del usuario?
# - A) Usar var
# - B) Usar textContent o escapar la salida
# - C) Quitar CORS
# - D) Usar eval
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Nunca insertar HTML no confiable con innerHTML.
# 
# </details>

# ## JS5.6 · Arquitectura frontend y backend
# 
# ### Explicado fácil
# A medida que crece, una aplicación necesita planos: dónde va la lógica, dónde el estado y cómo se comunican las piezas.
# 
# ### Desarrollo
# **Frontend.** Componentes (React, Vue, Svelte); estado local vs global vs de servidor (TanStack Query); enrutamiento; renderizado en cliente, en servidor (**SSR**) y estático (**SSG**) con Next.js o Nuxt; accesibilidad (ARIA, teclado).
# 
# **Backend.** Capas (rutas $\to$ servicios $\to$ repositorios); API REST o GraphQL; validación en el borde; colas de tareas; caché (Redis); observabilidad (logs, métricas, trazas); Docker para despliegue.
# 
# **Criterio.** Documentar decisiones (ADR), elegir un monorepo si compartes código, y dejar que los requisitos, no la moda, decidan la tecnología.
# 
# #### 💬 Conversación de estudio: «JavaScript profesional»
# 
# **Arquitecta Mónica:** TypeScript añade tipos y atrapa errores antes de ejecutar. Node.js ejecuta JavaScript en el servidor.
# 
# **Dev Iván:** ¿Qué riesgos de seguridad debo cuidar?
# 
# **Mónica:** XSS, si insertas contenido sin escapar; CSRF, con tokens y cookies SameSite; CORS bien configurado; y dependencias actualizadas.
# 
# **Iván:** ¿Y las pruebas?
# 
# **Mónica:** Vitest o Jest para unidades, y Playwright para recorrer la aplicación como un usuario.
# 
# ### Fórmulas y reglas
# 
# ```javascript
# componentes
# SSR / SSG
# TanStack Query
# REST / GraphQL
# Redis
# Docker
# ADR
# monorepo
# ```
# 

# ### Otro ejemplo
# 
# ```
# Arquitectura de ejemplo:
# Navegador (React) → API (Node/Fastify)
#    rutas → servicios → repositorios → PostgreSQL
#    caché: Redis · colas: BullMQ · logs: pino
# CI/CD: lint → tests → build → imagen Docker → despliegue
# ```

# ### Ejercicios
# 1. ¿Para qué sirve Redis como caché?
# 2. ¿Qué es un ADR?
# 3. ¿Qué ventaja da separar rutas, servicios y repositorios?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para guardar resultados frecuentes en memoria
# 2. Un registro de una decisión de arquitectura
# 3. Cada capa tiene una responsabilidad y se prueba por separado
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa SSR?
# - A) Script de servidor
# - B) Estilos simples
# - C) Renderizado en el servidor
# - D) Servicio seguro
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Server-Side Rendering.
# 
# </details>
