#!/usr/bin/env python
# coding: utf-8

# # Excel
# 
# Libros y celdas, fórmulas y referencias, funciones, gráficos, SI, BUSCARX, tablas dinámicas, validación, funciones dinámicas, Power Query, Power Pivot y DAX, VBA y modelado.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **XL1**: 1. Qué es Excel: libros, hojas y celdas; 2. Fórmulas y referencias: relativas, absolutas y mixtas; 3. Funciones básicas: SUMA, PROMEDIO, MAX, MIN y CONTAR; 4. Formato, ordenar, filtrar y tablas; 5. Gráficos en Excel
# - **XL2**: 1. Funciones lógicas: SI, Y, O y SI.ERROR; 2. SUMAR.SI.CONJUNTO, CONTAR.SI y PROMEDIO.SI; 3. BUSCARV, BUSCARX e INDICE + COINCIDIR; 4. Funciones de texto y fecha; 5. Tablas dinámicas; 6. Validación de datos y formato condicional
# - **XL3**: 1. Funciones dinámicas: FILTRAR, ORDENAR, UNICOS, SECUENCIA, LET y LAMBDA; 2. Power Query: limpiar y transformar datos; 3. Power Pivot, modelo de datos y DAX; 4. Macros, VBA y Office Scripts; 5. Análisis, modelado financiero y buenas prácticas de nivel senior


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


# # Bloque XL1

# ## XL1.1 · Qué es Excel: libros, hojas y celdas
# 
# ### Explicado fácil
# Excel es una hoja cuadriculada gigante: cada casilla (celda) guarda un número, un texto o una fórmula que calcula sola.
# 
# ### Desarrollo
# Un **libro** (`.xlsx`) contiene **hojas**; cada hoja tiene columnas (A, B, C…) y filas (1, 2, 3…); su cruce es una **celda** con dirección como `B3`. Un **rango** es un grupo de celdas (`B2:B10`). La barra de fórmulas muestra el contenido; el cuadro de nombres, la dirección. Tipos de dato: número, texto, fecha y fórmula. Atajo útil: `Ctrl + flechas` salta al borde de los datos.
# 
# ### Sintaxis clave
# 
# ```
# celda B3
# rango B2:B10
# hoja
# libro .xlsx
# Ctrl+flechas
# ```
# 


celdas = {"A1": "Producto", "B1": "Precio", "A2": "Lápiz", "B2": 0.5, "A3": "Cuaderno", "B3": 2.25}
for d, v in celdas.items(): print(f"{d:3s} → {v!r}")
print("Rango B2:B3 =", [celdas["B2"], celdas["B3"]])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# A1  → 'Producto'
# B1  → 'Precio'
# A2  → 'Lápiz'
# B2  → 0.5
# A3  → 'Cuaderno'
# B3  → 2.25
# Rango B2:B3 = [0.5, 2.25]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es un rango?
# 2. ¿Qué es un libro?
# 3. ¿Para qué sirve Ctrl+Z?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un grupo de celdas, por ejemplo B2:B10
# 2. El archivo de Excel con sus hojas
# 3. Para deshacer
# 
# </details>
# 
# ### Pregunta de práctica
# La celda en la columna C y fila 5 se llama…
# - A) C5
# - B) 5C
# - C) C-5
# - D) CC5
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Primero la columna, luego la fila.
# 
# </details>

# ## XL1.2 · Fórmulas y referencias: relativas, absolutas y mixtas
# 
# ### Explicado fácil
# Una fórmula empieza con = y calcula con otras celdas. Si cambias un dato, el resultado se actualiza solo.
# 
# ### Desarrollo
# Toda fórmula empieza con `=`. Operadores: `+ − * / ^` y `&` (unir texto). Se respeta el orden: paréntesis, potencias, multiplicación/división, suma/resta.
# 
# - **Relativa** (`B2`): cambia al copiar.
# - **Absoluta** (`$B$2`): no cambia (tecla `F4`).
# - **Mixta** (`B$2`, `$B2`): fija solo fila o columna.
# 
# ```
# =B2*C2          → total por fila
# =B2*$F$1        → precio por una tasa fija en F1
# ```
# 
# Errores típicos: `#¡DIV/0!` (dividir entre cero), `#¡REF!` (referencia borrada), `#¿NOMBRE?` (función mal escrita), `#N/D` (no se encontró).
# 
# ### Sintaxis clave
# 
# ```
# =B2*C2
# =B2*$F$1
# $ ancla
# & une texto
# #¡DIV/0!
# ```
# 


precios = [10, 20, 30]; iva = 0.15           # iva sería la celda anclada $F$1
for i, p in enumerate(precios, 2):
    print(f"fila {i}:  =B{i}*(1+$F$1)  →", round(p * (1 + iva), 2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# fila 2:  =B2*(1+$F$1)  → 11.5
# fila 3:  =B3*(1+$F$1)  → 23.0
# fila 4:  =B4*(1+$F$1)  → 34.5
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Con qué empieza una fórmula?
# 2. ¿Qué significa #¡DIV/0!?
# 3. ¿Qué es una referencia mixta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con =
# 2. División por cero
# 3. Fija solo la fila o la columna
# 
# </details>
# 
# ### Pregunta de práctica
# Para que una referencia no cambie al copiar la fórmula se usa…
# - A) \$ (por ejemplo \$B\$2)
# - B) &
# - C) #
# - D) @
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. F4 inserta los signos \$.
# 
# </details>

# ## XL1.3 · Funciones básicas: SUMA, PROMEDIO, MAX, MIN y CONTAR
# 
# ### Explicado fácil
# Las funciones son atajos: en vez de sumar celda por celda, dices «suma de este rango».
# 
# ### Desarrollo
# Sintaxis: `=FUNCIÓN(argumentos)`. Básicas: `SUMA`, `PROMEDIO`, `MAX`, `MIN`, `CONTAR` (números), `CONTARA` (no vacías), `REDONDEAR(núm; dígitos)`, `MEDIANA`, `MODA`. Autosuma: `Alt + =`. El separador de argumentos es `;` o `,` según tu configuración regional.
# 
# ```
# =SUMA(B2:B6)
# =REDONDEAR(PROMEDIO(B2:B10); 1)
# ```
# 
# Ejemplo: con notas 14, 16, 12, el promedio es $(14+16+12)/3=14$.
# 
# ### Sintaxis clave
# 
# ```
# =SUMA(B2:B6)
# =PROMEDIO()
# =MAX()
# =MIN()
# =CONTAR()
# =REDONDEAR(x;n)
# ```
# 


import statistics as st
ventas = [120, 80, 150, 95, 200]
print("=SUMA(B2:B6)       →", sum(ventas))
print("=PROMEDIO(B2:B6)   →", sum(ventas)/len(ventas))
print("=MAX / =MIN        →", max(ventas), "/", min(ventas))
print("=MEDIANA(B2:B6)    →", st.median(ventas))
print("=REDONDEAR(PROMEDIO(B2:B6);0) →", round(sum(ventas)/len(ventas)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =SUMA(B2:B6)       → 645
# =PROMEDIO(B2:B6)   → 129.0
# =MAX / =MIN        → 200 / 80
# =MEDIANA(B2:B6)    → 120
# =REDONDEAR(PROMEDIO(B2:B6);0) → 129
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace =MAX(B2:B6)?
# 2. ¿Qué atajo inserta la autosuma?
# 3. ¿Qué argumento recibe REDONDEAR?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve el mayor valor
# 2. Alt+=
# 3. El número y la cantidad de decimales
# 
# </details>
# 
# ### Pregunta de práctica
# =CONTAR cuenta…
# - A) Solo texto
# - B) Celdas con números
# - C) Celdas vacías
# - D) Todas las celdas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. CONTARA cuenta las no vacías.
# 
# </details>

# ## XL1.4 · Formato, ordenar, filtrar y tablas
# 
# ### Explicado fácil
# Los datos ordenados y bien presentados se entienden de un vistazo.
# 
# ### Desarrollo
# Formato de celdas: número, moneda, porcentaje, fecha; alineación, bordes, relleno. **Evita combinar celdas** en datos: rompe los filtros. Ordenar (A→Z, por varias columnas) y filtrar (`Ctrl+Shift+L`). Inmovilizar paneles mantiene visibles los encabezados.
# 
# **Formato como tabla** (`Ctrl+T`): rangos con nombre, filtros automáticos, fórmulas con referencias estructuradas (`=[@Precio]*[@Cantidad]`) y ampliación automática al agregar filas. Es la mejor práctica para datos.
# 
# ### Sintaxis clave
# 
# ```
# Ctrl+T (tabla)
# Ctrl+Shift+L (filtro)
# inmovilizar paneles
# formato de número
# ```
# 


import pandas as pd
df = pd.DataFrame({"Producto": ["A", "B", "C", "D"], "Ciudad": ["Quito", "Guayaquil", "Quito", "Cuenca"], "Ventas": [120, 300, 80, 150]})
print("Filtro Ciudad = Quito:\n", df[df.Ciudad == "Quito"].to_string(index=False))
print("\nOrdenado por Ventas (mayor a menor):\n", df.sort_values("Ventas", ascending=False).to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Filtro Ciudad = Quito:
#  Producto Ciudad  Ventas
#        A  Quito     120
#        C  Quito      80
# 
# Ordenado por Ventas (mayor a menor):
#  Producto    Ciudad  Ventas
#        B Guayaquil     300
#        D    Cuenca     150
#        A     Quito     120
#        C     Quito      80
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve inmovilizar paneles?
# 2. ¿Qué ventaja da Ctrl+T?
# 3. ¿Se recomienda combinar celdas en datos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para mantener visibles los encabezados
# 2. Tabla con filtros y expansión automática
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# Una buena base de datos en Excel tiene…
# - A) Colores como datos
# - B) Celdas combinadas
# - C) Un encabezado por columna y un registro por fila
# - D) Filas vacías de separación
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Estructura limpia = análisis fácil.
# 
# </details>

# ## XL1.5 · Gráficos en Excel
# 
# ### Explicado fácil
# Un buen gráfico responde una pregunta de un vistazo: ¿quién vende más? ¿sube o baja?
# 
# ### Desarrollo
# | Quiero… | Gráfico |
# |---|---|
# | Comparar categorías | Columnas/barras |
# | Tendencia en el tiempo | Líneas |
# | Partes de un todo (pocas) | Circular |
# | Relación entre dos números | Dispersión |
# | Distribución | Histograma |
# | Variación acumulada | Cascada |
# 
# Pasos: seleccionar los datos → *Insertar* → elegir tipo → título claro, ejes con unidades, sin adornos innecesarios. Un gráfico combinado (columnas + línea con eje secundario) sirve para comparar magnitudes distintas.
# 
# #### 💬 Conversación de estudio: «Primeros pasos en Excel»
# 
# **Instructora Lorena:** Un libro de Excel tiene hojas, y cada hoja, celdas. ¿Cómo se nombra una celda?
# 
# **Alumno Mateo:** Por columna y fila, como B3.
# 
# **Lorena:** Escribe en D2 =B2*C2 y arrástrala hacia abajo. ¿Qué pasa?
# 
# **Mateo:** Se copia ajustando las filas: D3 = B3*C3. Es una referencia relativa. Con $B$2 queda fija; es absoluta.
# 
# **Lorena:** ¿Qué funciones usarías para totales y promedios?
# 
# **Mateo:** =SUMA(D2:D10), =PROMEDIO(D2:D10), =MAX y =MIN. Y con =CONTAR cuento celdas con números.
# 
# **Lorena:** Y para comparar las ventas por mes, ¿qué gráfico?
# 
# **Mateo:** Uno de columnas.
# 
# ### Sintaxis clave
# 
# ```
# columnas = comparar
# líneas = tiempo
# circular = partes
# dispersión = relación
# ```
# 


datos = {"Ene": 100, "Feb": 120, "Mar": 90, "Abr": 150}
mx = max(datos.values())
for k, v in datos.items(): print(f"{k} {'█' * int(v / mx * 30)} {v}")
print("→ un gráfico de columnas permite comparar de un vistazo.")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Ene ████████████████████ 100
# Feb ████████████████████████ 120
# Mar ██████████████████ 90
# Abr ██████████████████████████████ 150
# → un gráfico de columnas permite comparar de un vistazo.
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cuándo usar circular?
# 2. ¿Qué es un minigráfico?
# 3. ¿Qué evitar en un gráfico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para pocas partes de un todo
# 2. Un gráfico pequeño dentro de una celda
# 3. Efectos 3D y exceso de colores
# 
# </details>
# 
# ### Pregunta de práctica
# Para mostrar una tendencia en el tiempo conviene…
# - A) Uno 3D
# - B) Un gráfico de líneas
# - C) Una tabla
# - D) Uno circular
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La línea une los puntos en secuencia.
# 
# </details>

# # Bloque XL2

# ## XL2.1 · Funciones lógicas: SI, Y, O y SI.ERROR
# 
# ### Explicado fácil
# SI es la pregunta de Excel: «si pasa esto, haz aquello, y si no, lo otro».
# 
# ### Desarrollo
# `=SI(condición; si_verdadero; si_falso)`. Comparadores: `= <> > < >= <=`. Combina con `Y` (todas verdaderas) y `O` (al menos una). Para varios casos: `SI.CONJUNTO` o `CAMBIAR`. `SI.ERROR` oculta errores.
# 
# ```
# =SI(B2>=14; "Aprobado"; "No aprobado")
# =SI(Y(B2>=10; C2>=75); "Pasa"; "Repite")
# =SI.ERROR(B2/C2; "")
# ```
# 
# ### Sintaxis clave
# 
# ```
# =SI(B2>=14;"Aprobado";"No")
# =SI(Y(a;b);…)
# =SI.ERROR(x;"")
# =SI.CONJUNTO()
# ```
# 


notas = [18, 12, 9, 14]
for i, n in enumerate(notas, 2):
    r = "Aprobado" if n >= 14 else ("Supletorio" if n >= 10 else "Reprobado")
    print(f'=SI(B{i}>=14;"Aprobado";SI(B{i}>=10;"Supletorio";"Reprobado"))  →', r)
print("=SI.ERROR(10/0;\"sin dato\") → sin dato")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =SI(B2>=14;"Aprobado";SI(B2>=10;"Supletorio";"Reprobado"))  → Aprobado
# =SI(B3>=14;"Aprobado";SI(B3>=10;"Supletorio";"Reprobado"))  → Supletorio
# =SI(B4>=14;"Aprobado";SI(B4>=10;"Supletorio";"Reprobado"))  → Reprobado
# =SI(B5>=14;"Aprobado";SI(B5>=10;"Supletorio";"Reprobado"))  → Aprobado
# =SI.ERROR(10/0;"sin dato") → sin dato
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace Y(a;b)?
# 2. ¿Qué argumentos tiene SI?
# 3. ¿Cómo escribir texto en una fórmula?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Es verdadero solo si ambas lo son
# 2. Condición, valor si verdadero, valor si falso
# 3. Entre comillas
# 
# </details>
# 
# ### Pregunta de práctica
# SI.ERROR sirve para…
# - A) Sumar
# - B) Reemplazar un error por un valor amable
# - C) Ordenar
# - D) Crear un error
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Oculta el #N/A o #¡DIV/0!.
# 
# </details>

# ## XL2.2 · SUMAR.SI.CONJUNTO, CONTAR.SI y PROMEDIO.SI
# 
# ### Explicado fácil
# Sumar solo lo que cumple una condición: las ventas de Quito, las de enero, las mayores a \$100…
# 
# ### Desarrollo
# ```
# =SUMAR.SI(B:B; "Quito"; C:C)
# =SUMAR.SI.CONJUNTO(Ventas; Ciudad; "Quito"; Mes; "Ene")
# =CONTAR.SI(rango; ">100")
# =PROMEDIO.SI.CONJUNTO(Nota; Curso; "A")
# ```
# 
# Criterios con operadores entre comillas (`">100"`), comodines (`"A*"`) y referencias a celdas (`">"&F1`). Estas funciones reemplazan muchos filtros manuales y son la base de los resúmenes.
# 
# ### Sintaxis clave
# 
# ```
# =SUMAR.SI.CONJUNTO(ventas;ciudad;"Quito";mes;"Ene")
# =CONTAR.SI(rango;">100")
# ```
# 


import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito", "Quito", "Cuenca", "Quito", "Cuenca"], "Mes": ["Ene", "Feb", "Ene", "Ene", "Feb"], "Ventas": [100, 150, 80, 120, 90]})
print('=SUMAR.SI.CONJUNTO(Ventas;Ciudad;"Quito";Mes;"Ene") →', df[(df.Ciudad == "Quito") & (df.Mes == "Ene")].Ventas.sum())
print('=CONTAR.SI(Ventas;">100")                           →', (df.Ventas > 100).sum())
print('=PROMEDIO.SI.CONJUNTO(Ventas;Ciudad;"Cuenca")      →', df[df.Ciudad == "Cuenca"].Ventas.mean())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =SUMAR.SI.CONJUNTO(Ventas;Ciudad;"Quito";Mes;"Ene") → 220
# =CONTAR.SI(Ventas;">100")                           → 2
# =PROMEDIO.SI.CONJUNTO(Ventas;Ciudad;"Cuenca")      → 85.0
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace CONTAR.SI?
# 2. ¿Cómo se escribe «mayor que 100» como criterio?
# 3. ¿Qué deben cumplir los rangos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuenta celdas que cumplen un criterio
# 2. ">100"
# 3. Tener el mismo tamaño
# 
# </details>
# 
# ### Pregunta de práctica
# SUMAR.SI.CONJUNTO permite…
# - A) Solo una condición
# - B) Contar textos
# - C) Ordenar
# - D) Sumar con varias condiciones
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Admite varios pares rango–criterio.
# 
# </details>

# ## XL2.3 · BUSCARV, BUSCARX e INDICE + COINCIDIR
# 
# ### Explicado fácil
# Buscar el precio de un producto por su código, como buscar un nombre en una agenda.
# 
# ### Desarrollo
# `=BUSCARV(valor; tabla; columna; 0)` busca en la primera columna y devuelve la de la derecha; `0` = coincidencia exacta. **Limitaciones:** no mira a la izquierda y se rompe si insertas columnas.
# 
# `=BUSCARX(valor; matriz_búsqueda; matriz_retorno; [si_no_encontrado])` lo corrige: busca en cualquier dirección y maneja los no encontrados. Alternativa clásica: `=INDICE(rango; COINCIDIR(x; rango_busqueda; 0))`.
# 
# **Error común:** olvidar el `0` final en BUSCARV (usa coincidencia aproximada y devuelve datos equivocados).
# 
# ### Sintaxis clave
# 
# ```
# =BUSCARV(x;tabla;col;0)
# =BUSCARX(x;buscar;retornar)
# =INDICE(rango;COINCIDIR(x;rango;0))
# ```
# 


catalogo = {"P01": ("Lápiz", 0.5), "P02": ("Cuaderno", 2.25), "P03": ("Regla", 1.1)}
for cod in ("P02", "P09"):
    r = catalogo.get(cod)
    print(f"=BUSCARX(\"{cod}\";códigos;precios;\"No existe\") →", r[1] if r else "No existe")
print("COINCIDIR(\"P03\";códigos;0) →", list(catalogo).index("P03") + 1, "(posición)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =BUSCARX("P02";códigos;precios;"No existe") → 2.25
# =BUSCARX("P09";códigos;precios;"No existe") → No existe
# COINCIDIR("P03";códigos;0) → 3 (posición)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué significa el 0 final en BUSCARV?
# 2. ¿Qué devuelve COINCIDIR?
# 3. ¿Qué hace INDICE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Coincidencia exacta
# 2. La posición de un valor
# 3. Devuelve el valor en una posición dada
# 
# </details>
# 
# ### Pregunta de práctica
# La principal ventaja de BUSCARX sobre BUSCARV es…
# - A) Busca en cualquier dirección y no depende del número de columna
# - B) Es más corta
# - C) Solo busca números
# - D) Es más antigua
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Más flexible y robusta.
# 
# </details>

# ## XL2.4 · Funciones de texto y fecha
# 
# ### Explicado fácil
# Datos sucios son lo normal: nombres con espacios sobrantes, fechas como texto, códigos pegados. Estas funciones los arreglan.
# 
# ### Desarrollo
# Texto: `IZQUIERDA`, `DERECHA`, `EXTRAE`, `LARGO`, `HALLAR`, `ESPACIOS` (quita sobrantes), `MAYUSC`, `NOMPROPIO`, `SUSTITUIR`, `UNIRCADENAS`, `TEXTO(valor; formato)`. Fechas: `HOY`, `AHORA`, `FECHA(año;mes;día)`, `AÑO`, `MES`, `DIAS`, `SIFECHA`, `DIAS.LAB`, `FIN.MES`. Las fechas son **números** (días desde 1900), por eso se pueden restar.
# 
# ```
# =DIAS(B2; A2)                 → duración
# =IZQUIERDA(A2; HALLAR(" ";A2)-1)   → primer nombre
# ```
# 
# ### Sintaxis clave
# 
# ```
# =ESPACIOS()
# =IZQUIERDA()
# =UNIRCADENAS()
# =DIAS(fin;inicio)
# =SIFECHA()
# ```
# 


from datetime import date
nombre = "  maria  lópez "
print("=NOMPROPIO(ESPACIOS(A2)) →", " ".join(nombre.split()).title())
codigo = "EC-2026-0457"
print("=EXTRAE(A3;4;4) →", codigo[3:7], "   =DERECHA(A3;4) →", codigo[-4:])
print("=DIAS(B2;A2) →", (date(2026, 12, 25) - date(2026, 10, 19)).days, "días hasta Navidad")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =NOMPROPIO(ESPACIOS(A2)) → Maria López
# =EXTRAE(A3;4;4) → 2026    =DERECHA(A3;4) → 0457
# =DIAS(B2;A2) → 67 días hasta Navidad
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace ESPACIOS?
# 2. ¿Para qué sirve SUSTITUIR?
# 3. ¿Cómo se calculan días entre fechas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Quita espacios sobrantes
# 2. Reemplazar un texto por otro
# 3. Restando o con DIAS
# 
# </details>
# 
# ### Pregunta de práctica
# Las fechas en Excel son internamente…
# - A) Números de serie
# - B) Texto
# - C) Colores
# - D) Imágenes
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Por eso se pueden sumar y restar.
# 
# </details>

# ## XL2.5 · Tablas dinámicas
# 
# ### Explicado fácil
# La herramienta estrella: resume miles de filas arrastrando campos, sin escribir fórmulas.
# 
# ### Desarrollo
# Una **tabla dinámica** resume datos por categorías. Áreas: **Filas, Columnas, Valores** (suma, cuenta, promedio, % del total) y **Filtros**. Pasos: dar formato de tabla a los datos → *Insertar → Tabla dinámica* → arrastrar campos. Extras: agrupar fechas por mes/trimestre/año, campos calculados, **segmentaciones** y gráficos dinámicos. Para actualizar: `Alt+F5`. Verifica siempre un total contra un cálculo manual.
# 
# ### Sintaxis clave
# 
# ```
# Filas
# Columnas
# Valores
# Filtros
# segmentación
# Alt+F5
# ```
# 


import pandas as pd
df = pd.DataFrame({"Ciudad": ["Quito", "Quito", "Cuenca", "Guayaquil", "Cuenca", "Guayaquil"], "Producto": ["A", "B", "A", "A", "B", "B"], "Ventas": [100, 150, 80, 200, 90, 120]})
print(pd.pivot_table(df, index="Ciudad", columns="Producto", values="Ventas", aggfunc="sum", margins=True, margins_name="Total"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Producto     A    B  Total
# Ciudad                    
# Cuenca      80   90    170
# Guayaquil  200  120    320
# Quito      100  150    250
# Total      380  360    740
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve una segmentación?
# 2. ¿Cómo se actualiza?
# 3. ¿Qué es un campo calculado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para filtrar visualmente la tabla dinámica
# 2. Con Alt+F5 o Actualizar
# 3. Un campo creado con una fórmula sobre otros campos
# 
# </details>
# 
# ### Pregunta de práctica
# En una tabla dinámica, lo que se calcula va en…
# - A) Títulos
# - B) Filtros
# - C) Valores
# - D) Columnas
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Allí se elige suma, cuenta, promedio…
# 
# </details>

# ## XL2.6 · Validación de datos y formato condicional
# 
# ### Explicado fácil
# Evita errores desde el origen (que no escriban «mil» en vez de 1000) y resalta lo importante con colores.
# 
# ### Desarrollo
# **Validación de datos:** restringe la entrada a una lista desplegable, números enteros o decimales, fechas, largo de texto o fórmula personalizada, con mensajes de entrada y de error.
# 
# **Formato condicional:** resalta celdas (mayor que, duplicados, top 10), barras de datos, escalas de color, íconos, o con fórmula propia:
# 
# ```
# =$C2<10      → pinta toda la fila si la nota es menor que 10
# ```
# 
# Ambas herramientas previenen y detectan errores en hojas compartidas.
# 
# #### 💬 Conversación de estudio: «Excel intermedio»
# 
# **Analista Brenda:** Quiero que la hoja diga «Aprobado» si la nota es al menos 7.
# 
# **Practicante Iván:** =SI(B2>=7;"Aprobado";"Reprobado"). Si necesito dos condiciones, uso Y u O dentro del SI.
# 
# **Brenda:** ¿Y si quiero sumar las ventas de un vendedor en un mes?
# 
# **Iván:** =SUMAR.SI.CONJUNTO. Y para buscar el precio de un código, BUSCARX o BUSCARV; o INDICE con COINCIDIR, que es más flexible.
# 
# **Brenda:** ¿Cómo resumo 5 000 filas?
# 
# **Iván:** Con una tabla dinámica. Y con formato condicional resalto lo que pasa de cierto valor, y con validación de datos evito errores de captura.
# 
# ### Sintaxis clave
# 
# ```
# Datos > Validación
# Inicio > Formato condicional
# lista desplegable
# fórmula personalizada
# ```
# 


ventas = [120, 80, 200, 95]
meta = 100
for v in ventas: print(v, "→", "VERDE: cumple" if v >= meta else "ROJO: bajo meta")
print("Regla de formato condicional: =B2<$F$1 (rojo si está bajo la meta)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 120 → VERDE: cumple
# 80 → ROJO: bajo meta
# 200 → VERDE: cumple
# 95 → ROJO: bajo meta
# Regla de formato condicional: =B2<$F$1 (rojo si está bajo la meta)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve el formato condicional?
# 2. ¿Qué es una barra de datos?
# 3. ¿Cómo evitar que modifiquen las fórmulas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para resaltar celdas según reglas
# 2. Una barra dentro de la celda proporcional al valor
# 3. Bloqueando celdas y protegiendo la hoja
# 
# </details>
# 
# ### Pregunta de práctica
# Una lista desplegable se crea con…
# - A) Validación de datos
# - B) Formato condicional
# - C) Tabla dinámica
# - D) BUSCARV
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Datos > Validación de datos > Lista.
# 
# </details>

# # Bloque XL3

# ## XL3.1 · Funciones dinámicas: FILTRAR, ORDENAR, UNICOS, SECUENCIA, LET y LAMBDA
# 
# ### Explicado fácil
# Con las funciones nuevas, una sola fórmula devuelve toda una lista que se «derrama» hacia abajo.
# 
# ### Desarrollo
# Matrices dinámicas (Excel 365/2021): el resultado se «derrama» en celdas vecinas.
# 
# ```
# =FILTRAR(A2:C100; C2:C100>100; "sin datos")
# =ORDENAR(UNICOS(B2:B100))
# =SECUENCIA(5)
# =LET(x; B2*1,15; REDONDEAR(x; 2))
# =LAMBDA(a; b; a*b)
# ```
# 
# `LET` da nombres a cálculos intermedios (más legible y rápido). `LAMBDA` crea funciones propias reutilizables. Reemplazan muchos trucos antiguos con `BUSCARV` y filtros.
# 
# ### Sintaxis clave
# 
# ```
# =FILTRAR(A2:C100;C2:C100>100)
# =UNICOS()
# =ORDENAR()
# =LET(x;…;x*2)
# =LAMBDA()
# ```
# 


import pandas as pd
df = pd.DataFrame({"Cliente": ["Ana", "Luis", "Eva", "Ana", "Raúl"], "Monto": [80, 150, 200, 120, 90]})
print("=FILTRAR(A:B;B:B>100) →\n", df[df.Monto > 100].to_string(index=False))
print("\n=UNICOS(A:A) →", list(df.Cliente.unique()))
print("=ORDENAR(B:B;;-1) →", sorted(df.Monto, reverse=True))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# =FILTRAR(A:B;B:B>100) →
#  Cliente  Monto
#    Luis    150
#     Eva    200
#     Ana    120
# 
# =UNICOS(A:A) → ['Ana', 'Luis', 'Eva', 'Raúl']
# =ORDENAR(B:B;;-1) → [200, 150, 120, 90, 80]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace UNICOS?
# 2. ¿Para qué sirve LET?
# 3. ¿Qué es LAMBDA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Devuelve los valores sin repetir
# 2. Para dar nombre a cálculos intermedios
# 3. Una forma de crear funciones propias
# 
# </details>
# 
# ### Pregunta de práctica
# FILTRAR devuelve…
# - A) Un error
# - B) Un solo valor
# - C) Varias filas que se derraman
# - D) Un gráfico
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Matrices dinámicas.
# 
# </details>

# ## XL3.2 · Power Query: limpiar y transformar datos
# 
# ### Explicado fácil
# Power Query es una aspiradora de datos: importa, limpia y transforma una vez, y repite el proceso con un clic cuando llegan datos nuevos.
# 
# ### Desarrollo
# *Datos → Obtener datos* conecta libros, CSV, carpetas, web y bases de datos. El editor registra **pasos aplicados**: promover encabezados, cambiar tipos, quitar duplicados y errores, dividir columnas, rellenar hacia abajo, anular dinamización (*unpivot*), agrupar, anexar y combinar consultas, columnas personalizadas (lenguaje **M**). Al llegar datos nuevos basta *Actualizar todo*: se repite el proceso sin trabajo manual.
# 
# ### Sintaxis clave
# 
# ```
# Obtener datos
# Pasos aplicados
# unpivot
# anexar
# combinar
# lenguaje M
# ```
# 


import pandas as pd
ancho = pd.DataFrame({"Producto": ["A", "B"], "Ene": [10, 20], "Feb": [15, 25]})
largo = ancho.melt(id_vars="Producto", var_name="Mes", value_name="Ventas")   # = Anular dinamización de columnas
print("Antes (ancho):\n", ancho.to_string(index=False), "\n\nDespués (largo, listo para tabla dinámica):\n", largo.to_string(index=False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Antes (ancho):
#  Producto  Ene  Feb
#        A   10   15
#        B   20   25 
# 
# Después (largo, listo para tabla dinámica):
#  Producto Mes  Ventas
#        A Ene      10
#        B Ene      20
#        A Feb      15
#        B Feb      25
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es anular dinamización?
# 2. ¿Qué hace combinar consultas?
# 3. ¿Qué lenguaje usa por dentro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Convertir columnas en filas (formato largo)
# 2. Unir tablas por una clave (como un JOIN)
# 3. M
# 
# </details>
# 
# ### Pregunta de práctica
# Power Query registra…
# - A) Las fórmulas
# - B) Cada paso de transformación para repetirlos
# - C) Contraseñas
# - D) Solo gráficos
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Pasos aplicados.
# 
# </details>

# ## XL3.3 · Power Pivot, modelo de datos y DAX
# 
# ### Explicado fácil
# Cuando tienes varias tablas (ventas, clientes, productos) las relacionas en vez de pegarlas con BUSCARV.
# 
# ### Desarrollo
# El **modelo de datos** (Power Pivot) relaciona tablas en esquema estrella (hechos + dimensiones), maneja millones de filas y permite medidas **DAX**:
# 
# ```dax
# Ingresos := SUM(Ventas[Monto])
# Ticket := DIVIDE([Ingresos], DISTINCTCOUNT(Ventas[IdPedido]))
# Ingresos AA := CALCULATE([Ingresos], SAMEPERIODLASTYEAR(Calendario[Date]))
# ```
# 
# Con una tabla de fechas se habilita la inteligencia de tiempo. Las tablas dinámicas se construyen sobre este modelo.
# 
# ### Sintaxis clave
# 
# ```
# relaciones
# tabla de hechos
# medida = SUM(Ventas[Monto])
# CALCULATE
# tabla de fechas
# ```
# 


import pandas as pd
ventas = pd.DataFrame({"idc": [1, 1, 2, 3], "monto": [100, 50, 80, 120]})
clientes = pd.DataFrame({"idc": [1, 2, 3], "ciudad": ["Quito", "Cuenca", "Quito"]})
m = ventas.merge(clientes, on="idc")
print("Medida Total = SUM(Ventas[monto]) por ciudad:\n", m.groupby("ciudad").monto.sum().to_string())
print("\nCALCULATE(SUM(Ventas[monto]); Clientes[ciudad]=\"Quito\") →", m[m.ciudad == "Quito"].monto.sum())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Medida Total = SUM(Ventas[monto]) por ciudad:
#  ciudad
# Cuenca     80
# Quito     270
# 
# CALCULATE(SUM(Ventas[monto]); Clientes[ciudad]="Quito") → 270
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es una medida DAX?
# 2. ¿Qué es un esquema en estrella?
# 3. ¿Qué hace CALCULATE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un cálculo agregado que responde al contexto de filtro
# 2. Una tabla de hechos rodeada de dimensiones
# 3. Evalúa una expresión modificando el contexto de filtro
# 
# </details>
# 
# ### Pregunta de práctica
# En el modelo de datos, las tablas se conectan mediante…
# - A) Macros
# - B) BUSCARV
# - C) Relaciones
# - D) Imágenes
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Relaciones uno a muchos.
# 
# </details>

# ## XL3.4 · Macros, VBA y Office Scripts
# 
# ### Explicado fácil
# Si haces la misma tarea todos los días, grábala una vez y que Excel la repita por ti.
# 
# ### Desarrollo
# Una **macro** es una secuencia de acciones grabadas (*Vista → Macros → Grabar*) que se guarda como código **VBA** en un `.xlsm`. Editor: `Alt+F11`.
# 
# ```vba
# Sub Limpiar()
#     Application.ScreenUpdating = False
#     Dim c As Range
#     For Each c In Range("A2:A100")
#         c.Value = Trim(c.Value)
#     Next c
#     Application.ScreenUpdating = True
# End Sub
# ```
# 
# **Office Scripts** (TypeScript) hace lo mismo en Excel web. Usa macros solo de fuentes confiables.
# 
# ### Sintaxis clave
# 
# ```
# Alt+F11
# Sub
# Range("A1")
# .xlsm
# Office Scripts
# ScreenUpdating
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```vbnet
# Ejemplo VBA (conceptual):
# Sub ResaltarBajos()
#     Dim c As Range
#     For Each c In Range("B2:B100")
#         If c.Value < 100 Then c.Interior.Color = vbRed
#     Next c
# End Sub
# → Recorre B2:B100 y pinta de rojo las celdas menores a 100.
# ```

# ### Ejercicios
# 1. ¿Qué es VBA?
# 2. ¿Qué es Alt+F11?
# 3. ¿Qué precaución con macros?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El lenguaje de programación de las macros de Office
# 2. Abrir el editor de VBA
# 3. Habilitar solo de fuentes confiables
# 
# </details>
# 
# ### Pregunta de práctica
# Un archivo con macros se guarda como…
# - A) .csv
# - B) .xlsm
# - C) .pdf
# - D) .xlsx
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El formato .xlsx no guarda macros.
# 
# </details>

# ## XL3.5 · Análisis, modelado financiero y buenas prácticas de nivel senior
# 
# ### Explicado fácil
# Un analista senior no solo hace cálculos: construye modelos claros, auditables y a prueba de errores.
# 
# ### Desarrollo
# **Análisis:** *Buscar objetivo*, *Tabla de datos* (sensibilidad), *Administrador de escenarios*, **Solver** (optimización), regresión y hoja de previsión. **Financieras:** `VNA`, `TIR`, `PAGO`, `VF`, `VA`.
# 
# $$\text{VAN}=\sum_{t=0}^{n}\frac{F_t}{(1+r)^t}$$
# 
# **Buenas prácticas de modelado:** separar entradas, cálculos y resultados; no incrustar números en fórmulas («hardcodear»); nombrar rangos; documentar supuestos; auditar con *Rastrear precedentes* y revisar que los totales cuadren.
# 
# #### 💬 Conversación de estudio: «Excel avanzado»
# 
# **Analista Ricardo:** Con FILTRAR extraigo las filas que cumplen una condición y con UNICOS obtengo una lista sin repetidos. Se desbordan solas en las celdas vecinas.
# 
# **Jefa Lucía:** ¿Y cuando recibo datos desordenados cada semana?
# 
# **Ricardo:** Power Query: limpia, transforma y lo repites con un clic. Y para modelos grandes uso Power Pivot y medidas DAX.
# 
# **Lucía:** ¿Y los macros?
# 
# **Ricardo:** VBA o Office Scripts automatizan tareas repetitivas, pero hay que documentarlos y probarlos. Un buen modelo financiero separa supuestos, cálculos y resultados.
# 
# ### Fórmulas y reglas
# 
# ```
# Solver
# Buscar objetivo
# tabla de datos
# VNA/TIR/PAGO
# auditoría de fórmulas
# ```
# 

# ### Otro ejemplo
# 
# ```
# Modelo bien hecho:
# • Hoja «Supuestos»: tasa, inflación, volumen (celdas azules)
# • Hoja «Cálculos»: fórmulas coherentes, sin números pegados
# • Hoja «Resultados»: tablero y gráficos
# • Comprobación: balance cuadra = 0 (con SI para alertar)
# • Sensibilidad: tabla de datos con ±10 % de la tasa
# ```

# ### Ejercicios
# 1. ¿Para qué sirve Buscar objetivo?
# 2. ¿Qué es Solver?
# 3. ¿Qué evita el uso de INDIRECTO?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para hallar el valor de entrada que da un resultado deseado
# 2. Un complemento de optimización con restricciones
# 3. Recalcular de forma volátil y lenta
# 
# </details>
# 
# ### Pregunta de práctica
# Buena práctica de modelado es…
# - A) Ocultar errores
# - B) Escribir números dentro de fórmulas
# - C) Separar supuestos, cálculos y resultados
# - D) Combinar celdas
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Claridad y auditabilidad.
# 
# </details>
