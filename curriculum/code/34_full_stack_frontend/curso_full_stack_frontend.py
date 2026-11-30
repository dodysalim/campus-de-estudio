#!/usr/bin/env python
# coding: utf-8

# # Full Stack: Frontend
# 
# HTML, CSS, Flexbox y Grid, accesibilidad, JavaScript moderno, DOM, fetch, React, estado, TypeScript, rendimiento, pruebas, seguridad y arquitectura.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **FE1**: 1. HTML: la estructura de una página; 2. CSS: colores, espacio y el modelo de caja; 3. Diseño con Flexbox y Grid, y diseño adaptable; 4. Accesibilidad (a11y) y buen diseño de interfaz
# - **FE2**: 1. Variables, funciones y estructuras modernas; 2. El DOM y los eventos; 3. Asincronía y fetch: hablar con una API; 4. Almacenamiento, formularios y validación en el cliente
# - **FE3**: 1. React: componentes, estado y props; 2. Gestión de estado, rutas y datos del servidor; 3. TypeScript y calidad de código; 4. Rendimiento web y Core Web Vitals; 5. Pruebas del frontend; 6. Seguridad del frontend y arquitectura senior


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


# # Bloque FE1

# ## FE1.1 · HTML: la estructura de una página
# 
# ### Explicado fácil
# HTML es el esqueleto de la casa: dice qué es un título, un párrafo, una lista o una imagen, sin preocuparse por el color de las paredes.
# 
# ### Desarrollo
# Un documento HTML tiene `<!doctype html>`, `<html lang>`, `<head>` (metadatos, título, CSS) y `<body>` (contenido). Usa elementos **semánticos**: `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`, `<h1>`–`<h6>`, `<p>`, `<ul>/<ol>/<li>`, `<a href>`, `<img alt>`.
# 
# ```html
# <form>
#   <label for="correo">Correo</label>
#   <input id="correo" type="email" required>
#   <button>Enviar</button>
# </form>
# ```
# 
# Semántica = mejor accesibilidad, buscadores y mantenimiento. Un solo `<h1>` por página.
# 
# ### Sintaxis clave
# 
# ```
# <header> <nav> <main> <section> <article> <footer>
# <a href>
# <img alt>
# <form> <label> <input>
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```html
# <!doctype html>
# <html lang="es">
# <head>
#   <meta charset="utf-8">
#   <meta name="viewport" content="width=device-width, initial-scale=1">
#   <title>Mi tienda</title>
# </head>
# <body>
#   <header><h1>Mi tienda</h1><nav><a href="/">Inicio</a></nav></header>
#   <main>
#     <article><h2>Mouse</h2><img src="mouse.jpg" alt="Mouse inalámbrico negro"><p>$15</p></article>
#   </main>
#   <footer>© 2026</footer>
# </body>
# </html>
# ```

# ### Ejercicios
# 1. ¿Qué etiqueta agrupa la navegación?
# 2. ¿Cuántos <h1> por página?
# 3. ¿Por qué usar etiquetas semánticas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. <nav>
# 2. Uno
# 3. Mejoran accesibilidad, SEO y mantenimiento
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve el atributo alt de una imagen?
# - A) Animarla
# - B) Describirla para lectores de pantalla y cuando no carga
# - C) Enlazarla
# - D) Cambiar su tamaño
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Accesibilidad y respaldo.
# 
# </details>

# ## FE1.2 · CSS: colores, espacio y el modelo de caja
# 
# ### Explicado fácil
# Si HTML es el esqueleto, CSS es la decoración: colores, tamaños, márgenes. Cada elemento es una caja con contenido, relleno (padding), borde y margen.
# 
# ### Desarrollo
# Selectores: etiqueta, `.clase`, `#id`, descendientes, pseudoclases (`:hover`, `:focus`). **Cascada y especificidad:** gana la regla más específica y, a igualdad, la última. **Modelo de caja:** `content + padding + border + margin`; con `box-sizing: border-box` el ancho incluye relleno y borde.
# 
# ```css
# :root { --color: #2563eb; }
# .boton { background: var(--color); padding: 0.5rem 1rem; border-radius: 6px; }
# .boton:hover { filter: brightness(1.1); }
# ```
# 
# Usa `rem` para tamaños y variables CSS para temas.
# 
# ### Sintaxis clave
# 
# ```
# selector { propiedad: valor }
# especificidad
# box-sizing: border-box
# rem
# variables --x
# :hover
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```css
# :root { --azul: #2563eb; --radio: 8px; }
# * { box-sizing: border-box; }
# .boton {
#   background: var(--azul);
#   color: white;
#   padding: .6rem 1.2rem;
#   border-radius: var(--radio);
#   border: 0;
# }
# .boton:hover { filter: brightness(1.1); }
# ```

# ### Ejercicios
# 1. ¿Qué es una variable CSS?
# 2. ¿Qué hace box-sizing: border-box?
# 3. ¿Qué regla gana en la cascada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un valor reutilizable con --nombre
# 2. Incluye padding y borde en el ancho
# 3. La más específica; si empatan, la última
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué incluye el modelo de caja?
# - A) Contenido, padding, borde y margen
# - B) Solo el contenido
# - C) Color y fuente
# - D) Solo el borde
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cuatro capas.
# 
# </details>

# ## FE1.3 · Diseño con Flexbox y Grid, y diseño adaptable
# 
# ### Explicado fácil
# Flexbox acomoda cosas en una fila o columna como libros en un estante; Grid las acomoda en filas y columnas como una hoja cuadriculada. El diseño adaptable hace que se vea bien en celular y en pantalla grande.
# 
# ### Desarrollo
# **Flexbox** (una dimensión): `display:flex; justify-content` (eje principal); `align-items` (eje cruzado); `gap`; `flex-wrap`. **Grid** (dos dimensiones):
# 
# ```css
# .galeria { display: grid; gap: 1rem;
#            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
# @media (min-width: 768px) { .menu { flex-direction: row; } }
# ```
# 
# Enfoque **mobile-first**: se diseña primero para pantallas pequeñas y se amplía con `@media (min-width: …)`. No olvides `<meta name="viewport" content="width=device-width, initial-scale=1">`.
# 
# ### Sintaxis clave
# 
# ```
# display:flex
# justify-content
# align-items
# gap
# display:grid
# repeat(auto-fit, minmax())
# @media
# mobile-first
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```css
# .tarjetas {
#   display: grid;
#   grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
#   gap: 1rem;
# }
# .barra { display: flex; justify-content: space-between; align-items: center; }
# @media (min-width: 768px) {
#   .barra { padding: 1rem 3rem; }
# }
# ```

# ### Ejercicios
# 1. ¿Qué significa mobile-first?
# 2. ¿Qué hace gap?
# 3. ¿Qué hace una media query?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Diseñar primero para pantallas pequeñas
# 2. Separa los elementos
# 3. Aplica estilos según el tamaño de pantalla
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué sistema es ideal para una cuadrícula de tarjetas?
# - A) Grid
# - B) Flexbox
# - C) Float
# - D) Tablas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Grid maneja filas y columnas.
# 
# </details>

# ## FE1.4 · Accesibilidad (a11y) y buen diseño de interfaz
# 
# ### Explicado fácil
# Una página accesible la puede usar todo el mundo: quien no ve, quien no oye, quien solo usa teclado, quien tiene sol en la pantalla.
# 
# ### Desarrollo
# Pautas **WCAG**: perceptible, operable, comprensible y robusto. Prácticas: HTML semántico, `alt` en imágenes, `<label>` asociado a cada campo, **contraste mínimo 4,5:1**, foco visible, navegación completa con teclado, objetivos táctiles de al menos 44 px, no depender solo del color. **ARIA** solo cuando el HTML nativo no basta. Verifica con Lighthouse o axe y prueba con lector de pantalla.
# 
# #### 💬 Conversación de estudio: «Una página desde cero»
# 
# **Mentora Karla:** HTML da la estructura y CSS el estilo. ¿Cómo marcarías un título y un párrafo?
# 
# **Aprendiz Joel:** Con <h1> y <p>. Y las etiquetas semánticas como <header>, <nav> y <main>.
# 
# **Karla:** ¿Y para organizar el diseño?
# 
# **Joel:** Con Flexbox alineo en una dimensión y con Grid, en dos. Todo cabe en una caja: contenido, padding, borde y margen.
# 
# **Karla:** ¿Y en un teléfono?
# 
# **Joel:** Diseño adaptable con media queries. Y accesibilidad: texto alternativo, buen contraste y que se pueda usar con teclado.
# 
# ### Sintaxis clave
# 
# ```
# WCAG
# contraste 4,5:1
# foco visible
# navegación con teclado
# ARIA
# Lighthouse / axe
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```html
# <label for="correo">Correo electrónico</label>
# <input id="correo" type="email" required autocomplete="email">
# <button type="submit">Enviar</button>
# 
# <!-- Contraste: texto #1f2937 sobre #ffffff = 14,7:1 ✔ -->
# ```

# ### Ejercicios
# 1. ¿Para qué sirve <label>?
# 2. ¿Cuándo usar ARIA?
# 3. ¿Qué herramienta audita accesibilidad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para asociar texto a un campo
# 2. Cuando el HTML nativo no es suficiente
# 3. Lighthouse o axe
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué contraste mínimo recomienda WCAG para texto normal?
# - A) 3:1
# - B) 4,5:1
# - C) 10:1
# - D) 2:1
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. AA = 4,5:1.
# 
# </details>

# # Bloque FE2

# ## FE2.1 · Variables, funciones y estructuras modernas
# 
# ### Explicado fácil
# JavaScript es el cerebro de la página: guarda datos, decide y reacciona a lo que haces.
# 
# ### Desarrollo
# `const` (no reasignable) y `let`. Tipos: `number`, `string`, `boolean`, `null`, `undefined`, `object`, `array`. Compara con `===`.
# 
# ```javascript
# const precios = [10, 25, 40];
# const total = precios.reduce((a, p) => a + p, 0);        // 75
# const caros = precios.filter(p => p > 20).map(p => p * 1.15);
# const { nombre, edad = 18 } = persona;                    // desestructuración
# const copia = [...precios, 50];                           // spread
# console.log(`Total: ${total}`);
# ```
# 
# ### Sintaxis clave
# 
# ```
# const / let
# =>
# {a, b} = obj
# [...arr]
# map / filter / reduce
# ===
# `plantilla ${x}`
# ```
# 


ejecutar("js", r'''const carrito = [{n:"Mouse",p:15,c:2},{n:"Teclado",p:40,c:1},{n:"Cable",p:5,c:4}];
const total = carrito.reduce((s,{p,c}) => s + p*c, 0);
const caros = carrito.filter(x => x.p > 10).map(x => x.n);
console.log(`Total: $${total}`, caros);
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Total: $90 [ 'Mouse', 'Teclado' ]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Diferencia entre const y let?
# 2. ¿Qué hace ...?
# 3. ¿Qué comparador se recomienda?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. const no se puede reasignar
# 2. Expande o agrupa elementos
# 3. ===
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué método transforma cada elemento de un arreglo?
# - A) some
# - B) filter
# - C) map
# - D) find
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. map devuelve un arreglo transformado.
# 
# </details>

# ## FE2.2 · El DOM y los eventos
# 
# ### Explicado fácil
# El DOM es el árbol de la página que JavaScript puede tocar: encontrar un botón, cambiar su texto, escuchar cuando lo presionas.
# 
# ### Desarrollo
# El navegador convierte el HTML en un árbol de nodos, el **DOM**.
# 
# ```javascript
# const btn = document.querySelector("#guardar");
# btn.addEventListener("click", () => {
#   const li = document.createElement("li");
#   li.textContent = input.value;          // seguro
#   lista.append(li);
#   li.classList.add("nuevo");
# });
# ```
# 
# Eventos: `click`, `input`, `submit`, `keydown`. La **delegación** (escuchar en el padre) evita registrar un manejador por elemento. **No uses `innerHTML` con datos del usuario** (riesgo de XSS).
# 
# ### Sintaxis clave
# 
# ```
# querySelector
# addEventListener
# textContent
# classList
# delegación
# evitar innerHTML con datos del usuario
# ```
# 

# *Este ejemplo se pega en la consola del navegador (F12) o en un archivo HTML; aquí se muestra el código.*
# 
# ```javascript
# const boton = document.querySelector('#sumar');
# const salida = document.querySelector('#contador');
# let n = 0;
# boton.addEventListener('click', () => {
#   n++;
#   salida.textContent = n;      // seguro: no interpreta HTML
#   salida.classList.toggle('par', n % 2 === 0);
# });
# ```

# ### Ejercicios
# 1. ¿Qué es el DOM?
# 2. ¿Qué es delegación de eventos?
# 3. ¿Qué método escucha eventos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El árbol de nodos de la página
# 2. Un listener en el padre que atiende a los hijos
# 3. addEventListener
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se muestra texto del usuario de forma segura?
# - A) eval
# - B) textContent
# - C) document.write
# - D) innerHTML
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. textContent no interpreta HTML.
# 
# </details>

# ## FE2.3 · Asincronía y fetch: hablar con una API
# 
# ### Explicado fácil
# Pedir datos a un servidor tarda. Con async/await esperas la respuesta sin congelar la página.
# 
# ### Desarrollo
# `fetch` devuelve una promesa. Comprueba `response.ok` (fetch **no** falla con 404/500) y maneja errores:
# 
# ```javascript
# async function cargar() {
#   estado = "cargando";
#   try {
#     const r = await fetch("/api/usuarios", { signal: ctrl.signal });
#     if (!r.ok) throw new Error(r.status);
#     datos = await r.json();
#     estado = datos.length ? "ok" : "vacío";
#   } catch (e) { estado = "error"; }
# }
# ```
# 
# La interfaz debe mostrar los cuatro estados: **cargando, éxito, vacío y error**. `AbortController` cancela peticiones obsoletas.
# 
# ### Sintaxis clave
# 
# ```
# fetch
# response.ok
# await response.json()
# try/catch
# AbortController
# estados: cargando / error / vacío
# ```
# 


ejecutar("js", r'''async function obtener(id) {
  const simulado = async (id) => id === 0 ? { ok:false, status:404 } : { ok:true, json: async () => ({ id, nombre:"Producto "+id }) };
  const r = await simulado(id);
  if (!r.ok) throw new Error("HTTP " + r.status);
  return r.json();
}
(async () => {
  console.log(await obtener(7));
  try { await obtener(0); } catch (e) { console.log("error:", e.message); }
})();
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# { id: 7, nombre: 'Producto 7' }
# error: HTTP 404
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué estados debe tener una interfaz con datos remotos?
# 2. ¿Para qué sirve AbortController?
# 3. ¿Se pueden guardar secretos en el frontend?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cargando, éxito, vacío y error
# 2. Para cancelar peticiones
# 3. No, todo es público
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Rechaza fetch la promesa ante un 404?
# - A) Sí
# - B) Solo con POST
# - C) Depende del navegador
# - D) No, hay que revisar response.ok
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Solo rechaza por fallos de red.
# 
# </details>

# ## FE2.4 · Almacenamiento, formularios y validación en el cliente
# 
# ### Explicado fácil
# El navegador tiene una libretita (localStorage) para recordar cosas pequeñas, y los formularios son la forma de pedirle datos al usuario.
# 
# ### Desarrollo
# `localStorage` y `sessionStorage` guardan texto clave-valor por origen; IndexedDB sirve para más datos; para sesiones, cookies `HttpOnly` desde el servidor. **Nunca guardes contraseñas ni tokens sensibles en localStorage.**
# 
# ```javascript
# localStorage.setItem("tema", "oscuro");
# const prefs = JSON.parse(localStorage.getItem("prefs") ?? "{}");
# const datos = Object.fromEntries(new FormData(form));
# ```
# 
# Validación nativa: `required`, `pattern`, `min`, `max`, `type="email"`. Valida en el cliente por comodidad y **siempre también en el servidor**.
# 
# #### 💬 Conversación de estudio: «JavaScript en el navegador»
# 
# **Líder Marco:** El DOM es el árbol de elementos de la página. ¿Cómo reaccionas a un clic?
# 
# **Desarrolladora Ana:** Con addEventListener("click", función) sobre un elemento.
# 
# **Marco:** ¿Y cómo pides datos a una API sin congelar la página?
# 
# **Ana:** Con fetch y async/await, que es asíncrono: espero la respuesta sin bloquear.
# 
# **Marco:** ¿Y el formulario?
# 
# **Ana:** Valido en el cliente para guiar al usuario, pero el servidor vuelve a validar siempre, porque el cliente se puede manipular. Para guardar preferencias uso localStorage.
# 
# ### Sintaxis clave
# 
# ```
# localStorage.setItem / getItem
# JSON.stringify / parse
# FormData
# required / pattern
# validar en cliente y servidor
# ```
# 


ejecutar("js", r'''const memoria = new Map();
const almacen = { setItem:(k,v)=>memoria.set(k,String(v)), getItem:k=>memoria.get(k) ?? null };
almacen.setItem("tema", JSON.stringify({modo:"oscuro", tam:16}));
const conf = JSON.parse(almacen.getItem("tema"));
console.log(conf.modo, conf.tam);
const valido = e => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e);
console.log(valido("ana@correo.com"), valido("ana@"));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# oscuro 16
# true false
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué guarda localStorage?
# 2. ¿Qué hace preventDefault en submit?
# 3. ¿Se guardan contraseñas en localStorage?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pares clave-valor de texto
# 2. Evita el envío automático
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde debe validarse siempre un formulario?
# - A) En ninguno
# - B) En el servidor (y también en el cliente)
# - C) En el CSS
# - D) Solo en el cliente
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El cliente se puede saltar.
# 
# </details>

# # Bloque FE3

# ## FE3.1 · React: componentes, estado y props
# 
# ### Explicado fácil
# En vez de tocar la página elemento por elemento, describes cómo debe verse según los datos, y React actualiza solo lo que cambió. Cada componente es una pieza reutilizable.
# 
# ### Desarrollo
# Un **componente** es una función que devuelve JSX. **Props:** datos que recibe del padre (solo lectura). **Estado:** datos que cambian y provocan nuevo renderizado (`useState`). `useEffect` sincroniza con el exterior (peticiones, suscripciones) y limpia al desmontar. En listas, usa `key` estable.
# 
# ```jsx
# function Contador() {
#   const [n, setN] = useState(0);
#   return <button onClick={() => setN(n + 1)}>Clics: {n}</button>;
# }
# ```
# 
# Compón componentes pequeños; frameworks como Next.js agregan rutas y renderizado en servidor.
# 
# ### Sintaxis clave
# 
# ```
# componente
# JSX
# props
# useState
# useEffect
# key
# composición
# Next.js
# ```
# 


ejecutar("js", r'''function Contador({ inicial = 0 }) {
  const [n, setN] = useState(inicial);
  return (
    <button onClick={() => setN(n + 1)}>
      Pulsaste {n} veces
    </button>
  );
}

<ul>{productos.map(p => <li key={p.id}>{p.nombre}</li>)}</ul>
''')


# ### Ejercicios
# 1. ¿Qué son las props?
# 2. ¿Para qué sirve key en listas?
# 3. ¿Cuándo se usa useEffect?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Datos que el padre pasa al hijo
# 2. Para identificar cada elemento de forma estable
# 3. Para sincronizar con cosas externas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué provoca que React vuelva a renderizar un componente?
# - A) Un clic en cualquier parte
# - B) Cambiar un comentario
# - C) Un cambio de estado o de props
# - D) Escribir CSS
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El estado o las props.
# 
# </details>

# ## FE3.2 · Gestión de estado, rutas y datos del servidor
# 
# ### Explicado fácil
# A medida que la app crece, necesitas un lugar claro donde viven los datos y reglas para compartirlos.
# 
# ### Desarrollo
# Tipos de estado: **local** (un componente), **compartido** (Context, Zustand, Redux Toolkit), **de URL** (rutas y parámetros) y **del servidor** (caché de datos remotos). Para el estado del servidor usa **TanStack Query** o SWR: caché, reintentos, invalidación y estados de carga. Rutas con React Router. Valida las respuestas con **Zod**. Regla: no copies en estado local lo que ya viene del servidor.
# 
# ### Sintaxis clave
# 
# ```
# estado local / global / URL / servidor
# Context
# Zustand
# Redux Toolkit
# TanStack Query
# React Router
# Zod
# ```
# 


ejecutar("js", r'''// Estado del servidor con caché (TanStack Query)
const { data, isLoading, error } = useQuery({
  queryKey: ['productos', pagina],
  queryFn: () => fetch(`/api/productos?page=${pagina}`).then(r => r.json()),
});
if (isLoading) return <Cargando />;
if (error) return <ErrorMsg />;
''')


# ### Ejercicios
# 1. ¿Qué es estado derivado?
# 2. ¿Qué valida esquemas?
# 3. ¿Dónde vive el estado de la URL?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Datos calculables a partir de otro estado, que no se debe duplicar
# 2. Zod
# 3. En los parámetros y la ruta
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué librería administra la caché de datos del servidor?
# - A) Sass
# - B) TanStack Query
# - C) Webpack
# - D) Zod
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Caché, reintentos e invalidación.
# 
# </details>

# ## FE3.3 · TypeScript y calidad de código
# 
# ### Explicado fácil
# TypeScript es JavaScript con etiquetas de seguridad: el editor te avisa de errores antes de ejecutar.
# 
# ### Desarrollo
# TypeScript añade tipos: primitivos, interfaces, uniones, genéricos, tipos utilitarios (`Partial`, `Pick`), *narrowing* y `"strict": true`.
# 
# ```typescript
# interface Usuario { id: number; nombre: string; rol: "admin" | "user"; }
# function saludar(u: Usuario): string { return `Hola, ${u.nombre}`; }
# ```
# 
# Tipa props, estado y respuestas de la API (y valida en ejecución con Zod, porque los tipos desaparecen al compilar). Herramientas: ESLint, Prettier, Husky, Vite, Storybook; organiza el código por *features*.
# 
# ### Sintaxis clave
# 
# ```
# interface
# unión
# genéricos
# strict
# ESLint
# Prettier
# Vite
# Storybook
# estructura por features
# ```
# 

# *Este ejemplo se pega en la consola del navegador (F12) o en un archivo HTML; aquí se muestra el código.*
# 
# ```javascript
# interface Producto { id: number; nombre: string; precio: number }
# type Estado<T> = { cargando: true } | { cargando: false; datos: T } | { error: string };
# 
# function mostrar(e: Estado<Producto[]>) {
#   if ('error' in e) return e.error;
#   if (e.cargando) return 'Cargando…';
#   return e.datos.length + ' productos';
# }
# ```

# ### Ejercicios
# 1. ¿Qué hace 'strict': true?
# 2. ¿Qué es Vite?
# 3. ¿Para qué sirve Storybook?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Activa comprobaciones de tipo estrictas
# 2. Una herramienta rápida de desarrollo y empaquetado
# 3. Para documentar y probar componentes aislados
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué previene TypeScript?
# - A) Errores de tipo antes de ejecutar
# - B) Errores de red
# - C) Lentitud
# - D) XSS
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Detecta inconsistencias al escribir.
# 
# </details>

# ## FE3.4 · Rendimiento web y Core Web Vitals
# 
# ### Explicado fácil
# Una página lenta pierde visitantes: cada segundo extra baja las ventas. Se descarga menos, se ejecuta menos y no se bloquea al usuario.
# 
# ### Desarrollo
# **Core Web Vitals:** LCP (carga del contenido principal, $\le 2{,}5$ s), INP (respuesta a interacciones, $\le 200$ ms), CLS (estabilidad visual, $\le 0{,}1$). Técnicas: *code splitting* y carga diferida, imágenes modernas (WebP/AVIF) con tamaños correctos y `loading="lazy"`, reservar espacio para evitar saltos, caché y CDN, SSR/SSG según el caso. **Mide primero** con Lighthouse y datos reales de usuarios.
# 
# ### Fórmulas y reglas
# 
# ```
# LCP ≤ 2,5 s
# INP ≤ 200 ms
# CLS ≤ 0,1
# code splitting
# lazy
# CDN
# SSR / SSG
# Lighthouse
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista de verificación de rendimiento:
# ☐ Imágenes en WebP/AVIF con width/height definidos (evita saltos)
# ☐ JS dividido por ruta; lo no crítico se carga diferido
# ☐ Fuentes con font-display: swap
# ☐ Cabeceras de caché + CDN
# ☐ Lighthouse ≥ 90 en móvil
# ```

# ### Ejercicios
# 1. ¿Qué es code splitting?
# 2. ¿Qué ayuda a evitar saltos de diseño?
# 3. ¿Con qué se mide?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dividir el JS en partes que se cargan cuando se necesitan
# 2. Definir ancho y alto de imágenes
# 3. Lighthouse y DevTools
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué mide CLS?
# - A) La estabilidad visual
# - B) La velocidad de red
# - C) La memoria
# - D) El tamaño del archivo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cuánto se mueven los elementos al cargar.
# 
# </details>

# ## FE3.5 · Pruebas del frontend
# 
# ### Explicado fácil
# Probar el frontend es comprobar que, al hacer clic, ocurre lo esperado, antes de que lo descubra un cliente.
# 
# ### Desarrollo
# Pruebas **unitarias** (funciones puras, Vitest/Jest), de **componentes** (Testing Library: prueba lo que ve el usuario, no detalles internos), de **integración** con API simulada (MSW) y **extremo a extremo** (Playwright, Cypress). Accesibilidad automática con axe. Prefiere pocas pruebas E2E robustas sobre el flujo crítico, ejecutadas en CI.
# 
# ### Sintaxis clave
# 
# ```
# Vitest / Jest
# Testing Library
# MSW
# Playwright
# axe
# CI
# probar comportamiento
# ```
# 


ejecutar("js", r'''const test = (n, f) => { try { f(); console.log("✔", n); } catch (e) { console.log("✘", n, e.message); } };
const igual = (a,b) => { if (JSON.stringify(a)!==JSON.stringify(b)) throw new Error(`esperaba ${b} y obtuve ${a}`); };
const formatearPrecio = n => "$" + n.toFixed(2);
test("formatea con dos decimales", () => igual(formatearPrecio(5), "$5.00"));
test("formatea miles", () => igual(formatearPrecio(1234.5), "$1234.50"));
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ✔ formatea con dos decimales
# ✔ formatea miles
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué herramienta hace pruebas E2E?
# 2. ¿Para qué sirve MSW?
# 3. ¿Dónde corren las pruebas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Playwright o Cypress
# 2. Para simular respuestas de la API
# 3. En CI en cada cambio
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué enfatiza Testing Library?
# - A) Cobertura 100 %
# - B) Probar variables internas
# - C) Probar lo que ve y hace el usuario
# - D) Medir CSS
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Comportamiento visible.
# 
# </details>

# ## FE3.6 · Seguridad del frontend y arquitectura senior
# 
# ### Explicado fácil
# El navegador es territorio hostil: cualquiera puede ver y modificar tu código. La seguridad real vive en el servidor, pero el frontend no debe abrir puertas.
# 
# ### Desarrollo
# **XSS:** escapa, usa `textContent`, sanea HTML (DOMPurify) y configura **Content-Security-Policy**. **CSRF:** cookies `SameSite` y tokens. Prefiere cookies `HttpOnly` a `localStorage` para tokens. Dependencias: `npm audit` y versiones fijadas. **Arquitectura senior:** monorepo, librería de componentes y sistema de diseño, internacionalización (i18n), *feature flags*, y decisiones documentadas en **ADR**.
# 
# #### 💬 Conversación de estudio: «Frameworks y calidad»
# 
# **Arquitecta Silvia:** En React la interfaz se arma con componentes que reciben props y guardan estado.
# 
# **Desarrollador Nicolás:** ¿Y cuando el estado crece?
# 
# **Silvia:** Usamos gestión de estado, rutas y una librería para datos del servidor con caché. TypeScript agrega tipos y atrapa errores antes de ejecutar.
# 
# **Nicolás:** ¿Cómo sabemos que la página es rápida?
# 
# **Silvia:** Medimos los Core Web Vitals, como LCP e INP. Y probamos con pruebas unitarias y de extremo a extremo, y cuidamos la seguridad, por ejemplo escapando contenido para evitar XSS.
# 
# ### Fórmulas y reglas
# 
# ```
# XSS
# CSP
# SameSite
# HttpOnly
# DOMPurify
# sistema de diseño
# i18n
# feature flags
# ADR
# ```
# 

# ### Otro ejemplo
# 
# ```
# Checklist de seguridad del frontend:
# ☐ Sin innerHTML con datos de usuario
# ☐ CSP restrictiva activada
# ☐ Tokens en cookies HttpOnly + SameSite
# ☐ Sin secretos en el código ni en el bundle
# ☐ npm audit sin vulnerabilidades altas
# ☐ Errores sin detalles internos
# ```

# ### Ejercicios
# 1. ¿Qué es un sistema de diseño?
# 2. ¿Qué hace CSP?
# 3. ¿Qué son los feature flags?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Componentes y reglas compartidas de interfaz
# 2. Limita desde dónde se puede cargar y ejecutar contenido
# 3. Interruptores para activar funciones gradualmente
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde conviene guardar un token de sesión?
# - A) Variable global
# - B) Cookie HttpOnly
# - C) Comentario HTML
# - D) localStorage
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. JavaScript no puede leerla.
# 
# </details>
