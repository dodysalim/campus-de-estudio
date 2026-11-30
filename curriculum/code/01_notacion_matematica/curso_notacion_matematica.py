#!/usr/bin/env python
# coding: utf-8

# # Notación Matemática
# 
# Qué significa cada símbolo: operaciones, potencias, letras griegas, conjuntos, lógica, funciones, sumatorias, límites, integrales, vectores, probabilidad, estadística, unidades y cómo pasar una fórmula a código.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **NM1**: 1. Operaciones y signos de comparación; 2. Potencias, raíces y notación científica; 3. Fracciones, razones, proporciones y porcentajes; 4. Letras: variables, constantes y alfabeto griego; 5. Geometría y trigonometría
# - **NM2**: 1. Conjuntos y conjuntos numéricos; 2. Lógica y razonamiento; 3. Funciones, valor absoluto y partes enteras; 4. Sumatorias, productorias, factorial y combinaciones; 5. Límites y derivadas; 6. Integrales
# - **NM3**: 1. Vectores y matrices; 2. Probabilidad; 3. Estadística; 4. Ciencias e ingeniería: unidades, prefijos y símbolos; 5. De la fórmula al código: cómo leer y programar notación matemática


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


# # Bloque NM1

# ## NM1.1 · Operaciones y signos de comparación
# 
# ### Idea intuitiva
# Los signos son como las señales de tránsito: un dibujito corto que te dice qué hacer. «+» dice junta, «−» dice quita y «=» dice que a los dos lados vale lo mismo, como una balanza equilibrada.
# 
# ### Desarrollo
# **Símbolos básicos.**
# 
# | Símbolo | Se lee | Ejemplo |
# |---|---|---|
# | $+,\ -$ | más, menos | $2+3=5$ |
# | $\times,\ \cdot$ | por | $4\times3=12$ |
# | $\div,\ /$ | entre | $12\div4=3$ |
# | $=,\ \ne,\ \approx$ | igual, distinto, aproximadamente igual | $\pi\approx3{,}14$ |
# | $<,\ >,\ \le,\ \ge$ | menor, mayor, menor o igual, mayor o igual | $x\le10$ |
# | $\pm$ | más o menos (dos resultados) | $3\pm2\to1\text{ o }5$ |
# | $|x|$ | valor absoluto (distancia al cero) | $|-7|=7$ |
# | $\%$ | por ciento | $25\%=\frac{25}{100}$ |
# 
# **Agrupación.** Paréntesis $(\ )$, corchetes $[\ ]$ y llaves $\{\ \}$: primero se resuelve lo de adentro.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a \ne b$$
# 
# $$\displaystyle a \le b$$
# 
# $$\displaystyle 3 \pm 2$$
# 
# $$\displaystyle | - 5| = 5$$
# 

# ### Otro ejemplo
# 
# SÍMBOLO   SE LEE                    EJEMPLO
# +         más                       2 + 3 = 5
# −         menos                     5 − 3 = 2
# × o ·     por                       4 × 3 = 12
# ÷ o /     entre / dividido         12 ÷ 4 = 3
# =         igual a                   2 + 2 = 4
# ≠         distinto de               2 ≠ 3
# ≈         aproximadamente igual     π ≈ 3,14
# < y >     menor que / mayor que     2 < 5 ;
# 
# 9 > 1
# ≤ y ≥     menor o igual / mayor o igual   x ≤ 10
# ±         más o menos               x = 3 ± 2  → 1 o 5
# |x|       valor absoluto de x       |−7| $= 7$
# %         por ciento                25 % = 25/100

# ### Ejercicios propuestos
# 1. ¿Cómo se lee 7 ≥ 7?
# 2. ¿Cuánto vale |−12|?
# 3. ¿Qué valores da x = 10 ± 3?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Siete es mayor o igual que siete (es verdadero)
# 2. 12
# 3. 7 y 13
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa el símbolo ≠?
# - A) Mayor o igual
# - B) Igual a
# - C) Distinto de
# - D) Aproximadamente
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La raya cruza al signo igual: no es igual.
# 
# </details>

# ## NM1.2 · Potencias, raíces y notación científica
# 
# ### Idea intuitiva
# Una potencia es una multiplicación repetida con abreviatura: en vez de escribir $2 \times 2 \times 2$ escribes 2³. La raíz es la operación contraria: pregunta qué número, multiplicado por sí mismo, da el resultado.
# 
# ### Desarrollo
# **Potencias.** En $a^n$, $a$ es la **base** y $n$ el **exponente**: $a$ se multiplica por sí misma $n$ veces.
# 
# $$a^0=1,\qquad a^{-n}=\frac1{a^n},\qquad a^{1/2}=\sqrt a,\qquad a^{m/n}=\sqrt[n]{a^m}.$$
# 
# **Raíces.** $\sqrt9=3$ porque $3^2=9$; $\sqrt[3]8=2$ porque $2^3=8$ (el número pequeño es el *índice*). **Notación científica:** $a\times10^n$ con $1\le a<10$: $300\,000=3\times10^5$ y $0{,}00042=4{,}2\times10^{-4}$. En calculadoras y programas: `3E5`, y la potencia se escribe `^` o `**` (Python).
# 
# **Ojo.** $-3^2=-9$ (se eleva primero), pero $(-3)^2=9$.
# 
# **Ejemplos.** $2^3=8$; $5^2=25$; $10^{-2}=0{,}01$; $\sqrt{49}=7$; $\sqrt[3]{27}=3$; $3{,}2\times10^4=32\,000$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle a^{n} = a \cdot a \cdot \ldots \cdot a$$
# 
# $$\displaystyle a^{-n} = \frac{1}{a^{n}}$$
# 
# $$\displaystyle a^{\frac{1}{2}} = \sqrt{a}$$
# 
# $$\displaystyle 5 \times 10^{3} = 5000$$
# 

# ### Otro ejemplo
# 
# EXPRESIÓN   SE LEE                         VALOR
# 2³          dos a la tres / dos al cubo   8
# 5²          cinco al cuadrado             25
# 10⁻²        diez a la menos dos           0,01
# √49         raíz cuadrada de 49           7
# ∛27         raíz cúbica de 27             3
# ⁿ√a         raíz n-ésima de a             a^(1/n)
# 3,2 × 10⁴   tres coma dos por diez a la 4 32 000

# ### Ejercicios propuestos
# 1. ¿Qué es $7^{0}$?
# 2. ¿Cómo se escribe 45 000 en notación científica?
# 3. ¿Cuánto vale $16^{\frac{1}{2}}$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1
# 2. 4,5 $\times 10^{4}$
# 3. 4 (la raíz cuadrada de 16)
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto vale $2^{-3}$?
# - A) −8
# - B) −6
# - C) 8
# - D) 1/8
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Un exponente negativo invierte: 1/2³ = 1/8.
# 
# </details>

# ## NM1.3 · Fracciones, razones, proporciones y porcentajes
# 
# ### Idea intuitiva
# Una fracción es repartir una pizza: la raya separa cuántas porciones tomas (arriba) de cuántas hay en total (abajo).
# 
# ### Desarrollo
# **Fracción.** En $\dfrac ab$, $a$ es el **numerador** (partes que tomas) y $b$ el **denominador** (en cuántas partes se divide el todo; $b\ne0$).
# 
# **Razón y proporción.** Una razón compara dos cantidades: $a:b$. Una proporción iguala dos razones:
# 
# $$\frac ab=\frac cd\iff a\,d=b\,c .$$
# 
# **Proporcionalidad.** $y\propto x$ significa $y=kx$ para una constante $k$. **Porcentaje:** $p\%=\dfrac p{100}$; el símbolo $‰$ es «por mil». Equivalencias: $\frac34=0{,}75=75\%$. Fracción mixta: $2\tfrac34=2+\frac34=2{,}75$.
# 
# **Ejemplo resuelto.** El $20\%$ de $50$ es $\frac{20}{100}\cdot50=10$. Si $\frac3x=\frac64$, entonces $6x=12$ y $x=2$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{a}{b}$$
# $$\displaystyle a : b = c : d \Rightarrow ad = bc$$
# - y ∝ x
# $$\displaystyle p \% = \frac{p}{100}$$
# 

# ### Otro ejemplo
# 
# a/b        numerador / denominador (b distinto de 0)
# a : b      razón: «a es a b»
# a/b = c/d  proporción: se cumple $a \cdot d = b \cdot c$
# y $\propto x$      y es proporcional a x  (y = k·x)
# p %        p/100        ejemplo: 20 % de 50 = 10
# 2¾         fracción mixta = 2 + 3/4 = 2,75

# ### Ejercicios propuestos
# 1. ¿Cuánto es 15 % de 200?
# 2. ¿Cuál es el denominador de 5/8?
# 3. ¿Si 2 : $3 = 4$ : x, cuánto vale x?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 30
# 2. 8
# 3. 6
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa y $\propto$ x?
# - A) y es mayor que x
# - B) y es proporcional a x
# - C) y es distinto de x
# - D) y es igual a x
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\propto$ indica proporcionalidad: y $= k \cdot x$.
# 
# </details>

# ## NM1.4 · Letras: variables, constantes y alfabeto griego
# 
# ### Idea intuitiva
# En matemática las letras son cajitas con nombre: a veces guardan un número que no conocemos (x) y a veces un número famoso que siempre es el mismo $(\pi)$.
# 
# ### Desarrollo
# **Letras.** Las del final del abecedario ($x,y,z$) suelen ser variables o incógnitas; las del principio ($a,b,c$), coeficientes o constantes; $n,m,k$ enteros; $t$ tiempo. Los **subíndices** distinguen valores de una misma magnitud ($x_1,x_2,x_i$). La **prima** indica variante o derivada: $x'$ («x prima»), $f''$.
# 
# **Constantes famosas.** $\pi\approx3{,}14159$ (perímetro entre diámetro), $e\approx2{,}71828$ (base de los logaritmos naturales), $i=\sqrt{-1}$ (unidad imaginaria), $\varphi\approx1{,}618$ (razón áurea).
# 
# | Letra | Nombre | Uso frecuente |
# |---|---|---|
# | $\alpha,\beta,\theta$ | alfa, beta, theta | ángulos |
# | $\Delta$ | delta | cambio: $\Delta x=x_2-x_1$ |
# | $\lambda$ | lambda | longitud de onda, valor propio |
# | $\mu$ | mu | media, fricción, micro ($10^{-6}$) |
# | $\sigma$ | sigma | desviación estándar |
# | $\Sigma$ | sigma mayúscula | suma de muchos términos |
# | $\rho$ | rho | densidad, correlación |
# | $\omega$ | omega | velocidad angular |
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \pi \approx 3{,}14159$$
# $$\displaystyle e \approx 2{,}71828$$
# - xᵢ
# $$\displaystyle \Delta x = x_{2} - x_{1}$$
# 

# ### Otro ejemplo
# 
# LETRA  NOMBRE   USO FRECUENTE
# α β θ  alfa, beta, theta   ángulos
# $\Delta$      delta mayúscula    cambio o diferencia (Δx = x₂ − x₁)
# λ      lambda             longitud de onda, valor propio
# μ      mu                 media, coeficiente de fricción, micro (10⁻⁶)
# σ      sigma              desviación estándar
# Σ      sigma mayúscula    suma de muchos términos
# $\rho$      rho                densidad, correlación
# $\omega$      omega              velocidad angular
# π      pi                 3,14159… (círculo)
# e      número de Euler    2,71828… (logaritmo natural)

# ### Ejercicios propuestos
# 1. ¿Qué representa $\sigma$ en estadística?
# 2. ¿Cómo se lee $x_{3}$?
# 3. ¿Cuánto vale aproximadamente e?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La desviación estándar
# 2. x sub tres (el tercer valor de x)
# 3. 2,718
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa $\Delta x$?
# - A) El cambio de x
# - B) La derivada de x
# - C) x al cuadrado
# - D) La suma de x
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Delta mayúscula indica diferencia: valor final menos inicial.
# 
# </details>

# ## NM1.5 · Geometría y trigonometría
# 
# ### Idea intuitiva
# Estos signos son abreviaturas de dibujo: en vez de escribir «el segmento que va de A a B» escribes una rayita sobre AB.
# 
# ### Desarrollo
# **Geometría.** $\overline{AB}$ es el segmento de $A$ a $B$; $\angle ABC$ es el ángulo con vértice $B$; $\triangle ABC$ es un triángulo.
# 
# | Símbolo | Se lee |
# |---|---|
# | $\perp$ | perpendicular (forma $90^\circ$) |
# | $\parallel$ | paralelo |
# | $\cong$ | congruente (misma forma y tamaño) |
# | $\sim$ | semejante (misma forma, distinto tamaño) |
# | $^\circ,\ ',\ ''$ | grados, minutos, segundos |
# 
# **Ángulos.** Una vuelta son $360^\circ$; en radianes, $\pi\ \mathrm{rad}=180^\circ$.
# 
# **Trigonometría** (triángulo rectángulo):
# 
# $$\sin\theta=\frac{\text{opuesto}}{\text{hipotenusa}},\qquad \cos\theta=\frac{\text{adyacente}}{\text{hipotenusa}},\qquad \tan\theta=\frac{\text{opuesto}}{\text{adyacente}}.$$
# 
# Ejemplo: $\sin30^\circ=0{,}5$.
# 
# #### 💬 Conversación de estudio: «Leer símbolos»
# 
# **Alumna Daniela:** ¿Qué significan ≠ y ≤?
# 
# **Profesor Carlos:** Distinto y menor o igual. 10³ = 1 000 y 3,2 × 10⁴ = 32 000.
# 
# **Daniela:** ¿Y π, α, β?
# 
# **Carlos:** Letras griegas: π ≈ 3,14 es la razón entre la circunferencia y el diámetro; α y β suelen ser ángulos o parámetros.
# 
# **Daniela:** ¿Y %?
# 
# **Carlos:** «Por cien»: 25 % = 25/100 = 1/4.
# 
# ### Resultados y fórmulas
# 
# - AB ⊥ CD
# - △ABC ≅ △DEF
# $$\displaystyle \pi \text{rad } = 180^\circ$$
# $$\displaystyle \operatorname{sen} \theta = \frac{\text{opuesto}}{\text{hipotenusa}}$$
# 

# ### Otro ejemplo
# 
# SÍMBOLO   SE LEE                  EJEMPLO
# ∠ABC      ángulo ABC               ∠ABC = 40°
# △ABC      triángulo ABC            △ABC ≅ △DEF
# $\perp$         perpendicular a          $AB \perp CD$ (forman 90°)
# ∥         paralelo a               r ∥ s
# ≅         congruente con           mismas medidas
# ∼         semejante a              misma forma
# °  ′  ″   grados, minutos, segundos  30° 15′ 10″
# rad       radianes                 $\pi$ rad $= 180^\circ$
# sen cos tan  seno, coseno, tangente  sen 30° = 0,5

# ### Ejercicios propuestos
# 1. ¿Cuántos grados son $\pi$ radianes?
# 2. ¿Qué significa ≅ entre dos triángulos?
# 3. ¿Cuánto vale sen $30^\circ$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $180^\circ$
# 2. Que son congruentes: iguales en forma y tamaño
# 3. 0,5
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa $AB \perp$ CD?
# - A) AB es paralelo a CD
# - B) AB es igual a CD
# - C) AB es semejante a CD
# - D) AB es perpendicular a CD
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El signo $\perp$ indica que forman un ángulo recto.
# 
# </details>

# # Bloque NM2

# ## NM2.1 · Conjuntos y conjuntos numéricos
# 
# ### Idea intuitiva
# Un conjunto es una canasta; estos símbolos dicen qué hay dentro, cómo se juntan canastas y de qué tipo son los números.
# 
# ### Desarrollo
# **Pertenencia y operaciones.** $x\in A$ («$x$ pertenece a $A$»), $x\notin A$; $A\subseteq B$ (contenido), $A\cup B$ (unión), $A\cap B$ (intersección), $A-B$ (diferencia), $A'$ o $A^c$ (complemento), $\varnothing$ (vacío), $|A|$ (número de elementos), $U$ (universo).
# 
# **Por comprensión.** $\{x\mid x>0\}$ se lee «el conjunto de los $x$ tales que $x>0$» (la barra significa «tal que»).
# 
# **Conjuntos numéricos.** $\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R\subset\mathbb C$. **Intervalos:** $[a,b]$ cerrado, $(a,b)$ abierto.
# 
# **Ejemplo resuelto.** $A=\{1,2,3,4\}$, $B=\{3,4,5\}$: $3\in A$; $A\cup B=\{1,2,3,4,5\}$; $A\cap B=\{3,4\}$; $A-B=\{1,2\}$; $|A|=4$; $\{3,4\}\subseteq A$.
# 
# ### Conceptos clave
# 
# - $x \in A$
# - $A \subseteq B$
# - $A \cup B$
# - $A \cap B$
# - {x | x > 0}
# - [a, b]
# 


A = {1, 2, 3, 4}
B = {3, 4, 5}
print("3 ∈ A ->", 3 in A)
print("A ∪ B =", sorted(A | B))
print("A ∩ B =", sorted(A & B))
print("A − B =", sorted(A - B))
print("|A| =", len(A))
print("{3,4} ⊆ A ->", {3, 4} <= A)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 3 ∈ A -> True
# A ∪ B = [1, 2, 3, 4, 5]
# A ∩ B = [3, 4]
# A − B = [1, 2]
# |A| = 4
# {3,4} ⊆ A -> True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué significa la barra en {x | x > 0}?
# 2. ¿Qué intervalo es [2, 5)?
# 3. ¿Qué es ∅?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. «tal que»
# 2. Desde 2 incluido hasta 5 sin incluir
# 3. El conjunto vacío, sin elementos
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cómo se lee x ∈ ℝ?
# - A) x contiene a ℝ
# - B) x es igual a los reales
# - C) x pertenece a los reales
# - D) x es menor que ℝ
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. ∈ significa pertenece a.
# 
# </details>

# ## NM2.2 · Lógica y razonamiento
# 
# ### Idea intuitiva
# La lógica es el idioma de los «si… entonces…» y los «todos» y «algunos»: estos signos son abreviaturas para no escribir tanto.
# 
# ### Desarrollo
# **Conectivos y cuantificadores.**
# 
# | Símbolo | Se lee | Ejemplo |
# |---|---|---|
# | $\neg p$ | no $p$ | $\neg(2>3)$ es V |
# | $p\wedge q$ | $p$ y $q$ | $(2>1)\wedge(3>2)$ |
# | $p\vee q$ | $p$ o $q$ | $(2>5)\vee(3>2)$ |
# | $p\Rightarrow q$ | si $p$ entonces $q$ | llueve $\Rightarrow$ me mojo |
# | $p\Leftrightarrow q$ | $p$ si y solo si $q$ | $n$ par $\Leftrightarrow n=2k$ |
# | $\forall$ | para todo | $\forall x,\ x^2\ge0$ |
# | $\exists,\ \exists!$ | existe, existe uno único | $\exists x:\ x+1=0$ |
# 
# **Otros:** $\therefore$ «por lo tanto», $\because$ «porque», $:=$ «se define como», $\equiv$ «es equivalente a», $\blacksquare$ o c.q.d. «queda demostrado».
# 
# **Lectura.** $\forall x\in\mathbb R,\ x^2\ge0$: «para todo $x$ real, $x^2$ es mayor o igual que cero».
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \neg p$$
# $$\displaystyle p \wedge q$$
# $$\displaystyle p \vee q$$
# $$\displaystyle p \to q$$
# $$\displaystyle \forall x \in \mathbb{R}$$
# - ∃x
# 

# ### Otro ejemplo
# 
# SÍMBOLO  SE LEE                       EJEMPLO
# ¬        no                            ¬(2 > 3) es verdadero
# ∧        y                             (2 > 1) ∧ (3 > 2)
# ∨        o                             (2 > 5) ∨ (3 > 2)
# →  ⇒     si… entonces                  si llueve → me mojo
# ↔  ⇔     si y solo si                  n par ⇔ n = 2k
# ∀        para todo                     ∀x, $x^{2} \ge 0$
# ∃        existe                        ∃x: x + 1 = 0
# ∴        por lo tanto                  ...
# 
# $$\displaystyle \therefore x = 3$$

# ### Ejercicios propuestos
# 1. ¿Qué significa ∀?
# 2. ¿Cuándo es verdadera p ∧ q?
# 3. ¿Cómo se lee p ⇔ q?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para todo
# 2. Solo cuando p y q son verdaderas
# 3. p si y solo si q
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa ∃?
# - A) Por lo tanto
# - B) Para todo
# - C) Existe
# - D) No existe
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. ∃ es una E al revés: «Existe».
# 
# </details>

# ## NM2.3 · Funciones, valor absoluto y partes enteras
# 
# ### Idea intuitiva
# Una función es una máquina: metes un número, hace siempre lo mismo y te devuelve otro. Los símbolos describen la máquina.
# 
# ### Desarrollo
# **Funciones.** $f(x)$ se lee «$f$ de $x$». $f:A\to B$ toma elementos del **dominio** $A$ y devuelve elementos del **codominio** $B$; el conjunto de resultados es el **rango** o imagen. $x\mapsto x^2$ describe la regla. Composición: $(f\circ g)(x)=f(g(x))$. La inversa $f^{-1}$ **no** es $1/f$.
# 
# **Otros símbolos.** $\lfloor x\rfloor$ (parte entera por defecto: $\lfloor3{,}7\rfloor=3$), $\lceil x\rceil$ (por exceso: $\lceil3{,}2\rceil=4$), máx, mín, $\operatorname{sgn}(x)\in\{-1,0,1\}$. Una función por tramos usa una llave.
# 
# **Ejemplo resuelto.** $f(x)=x^2+1$, $g(x)=2x$: $f(3)=10$; $(f\circ g)(3)=f(6)=37$; $|-7|=7$.
# 
# ### Conceptos clave
# 
# - $f: A \to B$
# - $f(x) = x^{2}$
# - (f ∘ g)(x) = f(g(x))
# - $f^{-1}$
# - ⌊x⌋
# - ⌈x⌉
# 


import math
f = lambda x: x**2 + 1
g = lambda x: 2*x
print("f(3) =", f(3))
print("(f∘g)(3) = f(g(3)) =", f(g(3)))
print("|-7| =", abs(-7))
print("⌊3.7⌋ =", math.floor(3.7), "  ⌈3.2⌉ =", math.ceil(3.2))
print("máx(2,9,4) =", max(2, 9, 4))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# f(3) = 10
# (f∘g)(3) = f(g(3)) = 37
# |-7| = 7
# ⌊3.7⌋ = 3   ⌈3.2⌉ = 4
# máx(2,9,4) = 9
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cuánto es ⌊5,9⌋?
# 2. ¿Qué es el dominio?
# 3. ¿Cómo se lee $f(2)$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 5
# 2. El conjunto de valores que se pueden meter a la función
# 3. f de dos
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa $f^{-1}$?
# - A) El negativo de f
# - B) 1 dividido entre f
# - C) La función inversa de f
# - D) f al cuadrado
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El −1 en una función indica inversa, no un exponente.
# 
# </details>

# ## NM2.4 · Sumatorias, productorias, factorial y combinaciones
# 
# ### Idea intuitiva
# Sumar mil números uno por uno es aburrido, así que se inventó una abreviatura: la letra griega sigma grande, que dice «suma todo esto».
# 
# ### Desarrollo
# **Sumatoria y productoria.**
# 
# $$\sum_{i=1}^{n}a_i=a_1+a_2+\cdots+a_n,\qquad \prod_{i=1}^{n}a_i=a_1a_2\cdots a_n .$$
# 
# El índice $i$ cambia; abajo se indica dónde empieza y arriba dónde termina. Propiedades: $\sum(a_i+b_i)=\sum a_i+\sum b_i$ y $\sum c\,a_i=c\sum a_i$.
# 
# **Factorial y conteo.**
# 
# $$n!=n(n-1)\cdots2\cdot1,\ \ 0!=1,\qquad \binom nk=\frac{n!}{k!\,(n-k)!}\ \text{(sin orden)},\qquad P(n,k)=\frac{n!}{(n-k)!}\ \text{(con orden)}.$$
# 
# **Ejemplo resuelto.** $\sum_{i=1}^5i=15$; $\sum_{i=1}^4i^2=30$; $\prod_{i=1}^5i=5!=120$; $\binom52=10$; $P(5,2)=20$.
# 
# ### Conceptos clave
# 
# - $\sum _{i=1}^{n}$ aᵢ = a₁ + … $+ a_{n}$
# - n! $= n \cdot (n - 1) \cdot \ldots \cdot 1$
# - C(n,k) = n!/(k!(n−k)!)
# 


import math
print("Σ i (i=1..5) =", sum(i for i in range(1, 6)))
print("Σ i² (i=1..4) =", sum(i**2 for i in range(1, 5)))
print("Π i (i=1..5) =", math.prod(range(1, 6)), "= 5!")
print("5! =", math.factorial(5), "  0! =", math.factorial(0))
print("C(5,2) =", math.comb(5, 2), "  P(5,2) =", math.perm(5, 2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Σ i (i=1..5) = 15
# Σ i² (i=1..4) = 30
# Π i (i=1..5) = 120 = 5!
# 5! = 120   0! = 1
# C(5,2) = 10   P(5,2) = 20
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué significa Σ?
# 2. ¿Cuánto es 0!?
# 3. ¿Cuánto es $C(4{,}2)$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Suma de varios términos
# 2. 1
# 3. 6
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto vale 4!?
# - A) 4
# - B) 10
# - C) 24
# - D) 16
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $4 \cdot 3 \cdot 2 \cdot 1 = 24$.
# 
# </details>

# ## NM2.5 · Límites y derivadas
# 
# ### Idea intuitiva
# El límite pregunta «¿a qué valor me acerco?» aunque no llegue; la derivada pregunta «¿qué tan rápido cambia esto ahora mismo?».
# 
# ### Desarrollo
# **Límite.** $\displaystyle\lim_{x\to a}f(x)=L$: «cuando $x$ tiende a $a$, $f(x)$ se acerca a $L$». El símbolo $\infty$ no es un número. $\displaystyle\lim_{x\to\infty}$ estudia el comportamiento a la larga.
# 
# **Derivada.** $f'(x)=\dfrac{dy}{dx}$ mide la pendiente o razón de cambio; $f''$ es la segunda derivada. Con varias variables: derivada parcial $\dfrac{\partial f}{\partial x}$ (las demás se tratan como constantes) y gradiente
# 
# $$\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\dots\right).$$
# 
# $\Delta x$ es un cambio finito; $dx$, infinitesimal; $\dfrac{\Delta y}{\Delta x}\to\dfrac{dy}{dx}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \lim x \to a f(x) = L$$
# 
# $$\displaystyle f'(x) = \frac{dy}{dx}$$
# 
# $$\displaystyle \frac{\partial f}{\partial x}$$
# 
# $$\displaystyle \nabla f$$
# 

# ### Otro ejemplo
# 
# SÍMBOLO      SE LEE                          SIGNIFICA
# lim x→a      límite cuando x tiende a a      a qué valor se acerca f
# x → ∞        x tiende a infinito             x crece sin tope
# f′(x)        f prima de x                    derivada (pendiente)
# dy/dx        derivada de y respecto a x      cambio instantáneo
# d²y/dx²      segunda derivada                cambio del cambio
# $\frac{\partial f}{\partial x}$        derivada parcial                solo varía x
# ∇f           gradiente (nabla f)             vector de derivadas parciales
# Δx / dx      cambio finito / infinitesimal   diferencia de x

# ### Ejercicios propuestos
# 1. ¿Qué mide la derivada?
# 2. ¿Qué es $\frac{\partial f}{\partial x}$?
# 3. ¿Qué es $\infty$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La razón de cambio o pendiente
# 2. La derivada parcial de f respecto a x
# 3. Infinito: una idea de crecer sin tope, no un número
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cómo se lee $f'(x)$?
# - A) f al cuadrado
# - B) f inversa
# - C) f por x
# - D) f prima de x
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La prima indica derivada.
# 
# </details>

# ## NM2.6 · Integrales
# 
# ### Idea intuitiva
# La integral es una suma de pedacitos muy finos: sirve para calcular áreas y para deshacer una derivada.
# 
# ### Desarrollo
# **Integral indefinida.** $\int f(x)\,dx=F(x)+C$ es la antiderivada ($F'=f$); la constante $C$ aparece porque desaparece al derivar. La integral es una «S» alargada (suma) y $dx$ indica la variable.
# 
# **Integral definida y teorema fundamental.**
# 
# $$\int_a^b f(x)\,dx=F(b)-F(a)=\big[F(x)\big]_a^b\quad(\text{área con signo bajo la curva}).$$
# 
# Integrales múltiples: $\iint f\,dA$ (región plana), $\iiint f\,dV$ (volumen), $\oint$ (curva cerrada).
# 
# **Ejemplos.** $\int x^2dx=\frac{x^3}3+C$; $\int_0^1x^2dx=\frac13$; $\int_0^\pi\sin x\,dx=2$.
# 
# #### 💬 Conversación de estudio: «Lenguaje de matemáticos»
# 
# **Estudiante Pablo:** ¿Qué quiere decir ∀x ∈ ℝ?
# 
# **Profesora Elena:** Para todo x que pertenece a los reales. ∃ significa «existe».
# 
# **Pablo:** ¿Y Σ?
# 
# **Elena:** Una suma: Σᵢ₌₁⁴ i = 1 + 2 + 3 + 4 = 10. Y n! es el factorial.
# 
# **Pablo:** ¿Y lím y ∫?
# 
# **Elena:** lím es el valor al que se acerca la función; ∫ es la integral: acumulación, área.
# 
# ### Conceptos clave
# 
# - $\int f(x) dx = F(x) + C$
# - $\int _{a}^{b} f(x) dx = F(b) - F(a)$
# - ∬ f dA
# 


from sympy import symbols, integrate, sin, pi
x = symbols("x")
print("∫ x² dx =", str(integrate(x**2, x)).replace("**", "^"), "+ C")
print("∫₀¹ x² dx =", integrate(x**2, (x, 0, 1)))
print("∫₀^π sen x dx =", integrate(sin(x), (x, 0, pi)))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ∫ x² dx = x^3/3 + C
# ∫₀¹ x² dx = 1/3
# ∫₀^π sen x dx = 2
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide $\int _{a}^{b} f(x)$ dx?
# 2. ¿Qué significa dx?
# 3. ¿Qué es ∮?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El área con signo bajo la curva de a hasta b
# 2. La variable respecto a la cual se integra
# 3. Integral sobre una curva cerrada
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué indica la «C» en ∫ f(x) dx = F(x) + C?
# - A) El área
# - B) La curva
# - C) El centro
# - D) Una constante de integración
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Al derivar una constante da cero, por eso hay que sumarla.
# 
# </details>

# # Bloque NM3

# ## NM3.1 · Vectores y matrices
# 
# ### Idea intuitiva
# Un vector es una lista de números con dirección (como «3 pasos al este y 4 al norte»); una matriz es una tabla de números.
# 
# ### Desarrollo
# **Vectores.** Se escriben $\vec v$, $\mathbf v$ o $(3,4)$. Norma: $\|\mathbf v\|=\sqrt{3^2+4^2}=5$. **Producto punto** $\mathbf u\cdot\mathbf v=\sum u_iv_i$ (da un número); **producto cruz** $\mathbf u\times\mathbf v$ (en 3D, otro vector perpendicular a ambos).
# 
# **Matrices.** $A$ de $m\times n$ tiene $m$ filas y $n$ columnas; $a_{ij}$ es el elemento de fila $i$, columna $j$. $A^\top$ traspuesta, $A^{-1}$ inversa ($AA^{-1}=I$), $I$ identidad, $\det A$ determinante, $\operatorname{tr}A$ traza. En general $AB\ne BA$.
# 
# **Ejemplo resuelto.** $\mathbf v=(3,4)$, $\mathbf u=(1,2)$: $\|\mathbf v\|=5$; $\mathbf u\cdot\mathbf v=3+8=11$. Con $A=\begin{pmatrix}2&1\\1&3\end{pmatrix}$: $\det A=6-1=5$ y $AA^{-1}=I$.
# 
# ### Conceptos clave
# 
# - ‖v‖ $= \sqrt{v_{1}^{2} + v_{2}^{2}}$
# - u
# - v = Σ uᵢvᵢ
# - Aᵀ
# - $A^{-1}$
# - det(A)
# 


import numpy as np
v = np.array([3, 4]); u = np.array([1, 2])
A = np.array([[2, 1], [1, 3]])
print("‖v‖ =", float(np.linalg.norm(v)))
print("u · v =", int(u @ v))
print("Aᵀ =", A.T.tolist())
print("det(A) =", round(float(np.linalg.det(A)), 2))
print("A·A⁻¹ =", (np.round(A @ np.linalg.inv(A), 2) + 0.0).tolist())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ‖v‖ = 5.0
# u · v = 11
# Aᵀ = [[2, 1], [1, 3]]
# det(A) = 5.0
# A·A⁻¹ = [[1.0, 0.0], [0.0, 1.0]]
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide ‖v‖?
# 2. ¿Qué es la matriz identidad I?
# 3. ¿Qué es una matriz $3 \times 2$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La longitud o norma del vector
# 2. La que no cambia nada al multiplicar: $A \cdot I = A$
# 3. Una con 3 filas y 2 columnas
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué es Aᵀ?
# - A) La matriz traspuesta
# - B) La matriz inversa
# - C) A al cubo
# - D) La traza
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. La T indica trasposición: filas por columnas.
# 
# </details>

# ## NM3.2 · Probabilidad
# 
# ### Idea intuitiva
# La probabilidad es un número entre 0 y 1 que dice qué tan posible es algo: 0 es imposible y 1 es seguro.
# 
# ### Desarrollo
# **Probabilidad.** $0\le P(A)\le1$; $A\cap B$ es «$A$ y $B$», $A\cup B$ es «$A$ o $B$», $P(A^c)=1-P(A)$.
# 
# $$P(A\mid B)=\frac{P(A\cap B)}{P(B)}\ \ (\text{«}A\text{ dado }B\text{»}),\qquad \text{independientes: }P(A\cap B)=P(A)P(B).$$
# 
# **Variables aleatorias.** $X$ (mayúscula) es la variable y $x$ sus valores. $E[X]=\mu$ esperanza, $\operatorname{Var}(X)=\sigma^2$ varianza, $\sigma$ desviación estándar. $X\sim N(\mu,\sigma^2)$: «$X$ se distribuye normal con media $\mu$ y varianza $\sigma^2$».
# 
# **Ejemplo resuelto (dado).** $P(5)=\frac16\approx0{,}167$; $P(\text{no }5)=\frac56$; $P(5\mid\text{impar})=\dfrac{1/6}{1/2}=\dfrac13$; $E[X]=\dfrac{1+\cdots+6}6=3{,}5$.
# 
# ### Conceptos clave
# 
# - $0 \le P(A) \le 1$
# - P(A | B) = P(A ∩ B)/P(B)
# - P(Aᶜ) $= 1 - P(A)$
# - X ~ $N(\mu , \sigma ^{2})$
# 


from fractions import Fraction
P_A = Fraction(1, 6)   # sacar un 5 en un dado
print("P(5) =", P_A, "≈", round(float(P_A), 3))
print("P(no 5) = 1 − P(5) =", 1 - P_A)
P_A_y_B = Fraction(1, 6)  # {5} ∩ {impar}
P_B = Fraction(1, 2)      # número impar
print("P(5 | impar) =", P_A_y_B / P_B)
vals = [1, 2, 3, 4, 5, 6]
print("E[X] dado =", sum(vals) / 6)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# P(5) = 1/6 ≈ 0.167
# P(no 5) = 1 − P(5) = 5/6
# P(5 | impar) = 1/3
# E[X] dado = 3.5
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué valores puede tomar una probabilidad?
# 2. ¿Qué es P(Aᶜ)?
# 3. ¿Qué significa X ~ $N(0{,}1)$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Entre 0 y 1
# 2. $1 - P(A)$
# 3. X sigue una distribución normal estándar
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cómo se lee P(A | B)?
# - A) A y B a la vez
# - B) Probabilidad de A o B
# - C) Probabilidad de A dado B
# - D) A dividido B
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La barra vertical significa «dado que».
# 
# </details>

# ## NM3.3 · Estadística
# 
# ### Idea intuitiva
# La estadística resume muchos datos en unos pocos números: el promedio dice dónde está el centro y la desviación dice qué tan regados están.
# 
# ### Desarrollo
# **Muestra y población.**
# 
# $$\bar x=\frac{\sum x_i}{n},\qquad s^2=\frac{\sum(x_i-\bar x)^2}{n-1},\qquad s=\sqrt{s^2},\qquad z=\frac{x-\mu}{\sigma}.$$
# 
# La media poblacional es $\mu$; la varianza y desviación poblacionales son $\sigma^2$ y $\sigma$. $\hat y$ («y sombrero») es el valor predicho y $e=y-\hat y$ el residuo. $r$ (o $\rho$) es la correlación en $[-1,1]$; $R^2$ es la proporción de variación explicada. En pruebas de hipótesis: $H_0$ (nula), $H_1$ (alternativa), $\alpha$ (nivel de significancia).
# 
# **Ejemplo resuelto.** Datos $4,8,6,5,7$: $\bar x=6$; $s^2=\frac{4+4+0+1+1}4=2{,}5$; $s=1{,}581$; el valor $8$ tiene $z=\frac{8-6}{1{,}581}=1{,}26$.
# 
# ### Conceptos clave
# 
# - x̄ $= \frac{\sum x_{i}}{n}$
# - $s^{2} = \frac{\sum \left(x_{i} - \bar{x}\right)^{2}}{n - 1}$
# - $z = \frac{x - \mu}{\sigma }$
# - e = y − ŷ
# 


import statistics as st
x = [4, 8, 6, 5, 7]
print("x̄ =", st.mean(x))
print("s² =", round(st.variance(x), 2), "  s =", round(st.stdev(x), 3))
z = (8 - st.mean(x)) / st.stdev(x)
print("z del valor 8 =", round(z, 2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# x̄ = 6
# s² = 2.5   s = 1.581
# z del valor 8 = 1.26
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es $H_{0}$?
# 2. ¿Qué significa ŷ?
# 3. ¿Qué mide $\sigma$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La hipótesis nula: se supone que no hay efecto
# 2. El valor predicho por el modelo
# 3. La desviación estándar de la población
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué representa x̄?
# - A) La mediana
# - B) El mayor dato
# - C) La suma
# - D) La media muestral
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La barra sobre la letra indica promedio.
# 
# </details>

# ## NM3.4 · Ciencias e ingeniería: unidades, prefijos y símbolos
# 
# ### Idea intuitiva
# En ciencias, cada letra suele ser una magnitud (distancia, tiempo, fuerza) y detrás va la unidad; los prefijos (kilo, mili…) son abreviaturas de potencias de 10.
# 
# ### Desarrollo
# **Magnitudes comunes.** $m$ masa, $t$ tiempo, $v$ velocidad, $a$ aceleración, $F$ fuerza, $E$ energía, $P$ potencia o presión, $T$ temperatura, $V$ volumen o voltaje, $I$ corriente, $R$ resistencia, $Q$ calor o caudal. **Unidades SI:** m, kg, s, N, J, W, Pa, K, A, Hz, mol.
# 
# | Prefijo | Símbolo | Factor |
# |---|---|---|
# | tera | T | $10^{12}$ |
# | giga | G | $10^{9}$ |
# | mega | M | $10^{6}$ |
# | kilo | k | $10^{3}$ |
# | centi | c | $10^{-2}$ |
# | mili | m | $10^{-3}$ |
# | micro | $\mu$ | $10^{-6}$ |
# | nano | n | $10^{-9}$ |
# | pico | p | $10^{-12}$ |
# 
# **Más símbolos.** $\Delta$ cambio; $\propto$ proporcional; $\gg$ y $\ll$ «mucho mayor / menor que»; $\dot m$ flujo másico ($\dot m=\rho A v$). **Ejemplos:** $1\ \mathrm{km}=1000$ m; $1\ \mathrm{mA}=0{,}001$ A; $F=ma$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle 1 kW = 10^{3} W$$
# 
# $$\displaystyle 1 mm = 10^{-3} m$$
# 
# $$\displaystyle F = m \cdot a$$
# 
# $$\displaystyle ṁ = \rho \cdot A \cdot v$$
# 

# ### Otro ejemplo
# 
# PREFIJO  SÍMBOLO  FACTOR      EJEMPLO
# tera     T        10¹²         1 THz
# giga     G        10⁹          1 GB = 10⁹ bytes
# mega     M        10⁶          2 MW
# kilo     k        10³          1 km = 1000 m
# centi    c        10⁻²         1 cm = 0,01 m
# mili     m        10⁻³         1 mA = 0,001 A
# micro    μ        10⁻⁶         5 μm
# nano     n        10⁻⁹         7 nm

# ### Ejercicios propuestos
# 1. ¿Cuántos metros son 5 km?
# 2. ¿Qué es ṁ?
# 3. ¿Qué significa ≫?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 5000 m
# 2. Flujo másico: masa por unidad de tiempo
# 3. Mucho mayor que
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué significa el prefijo $\mu$ (micro)?
# - A) $10^{6}$
# - B) $10^{-3}$
# - C) $10^{3}$
# - D) $10^{-6}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Micro es una millonésima.
# 
# </details>

# ## NM3.5 · De la fórmula al código: cómo leer y programar notación matemática
# 
# ### Idea intuitiva
# Programar una fórmula es traducirla palabra por palabra: cada símbolo tiene su equivalente en Python, Excel o LaTeX.
# 
# ### Desarrollo
# **Tres idiomas para una fórmula.** (1) **Código** (Python, Excel): `+ - * /`, `**` potencia, `sqrt()`, `sum()`, `abs()`, `math.pi`. (2) **LaTeX**, estándar de los libros científicos: `\frac{a}{b}`, `x^{2}`, `x_{i}`, `\sqrt{x}`, `\sum_{i=1}^{n}`, `\int_a^b`, `\alpha`, `\leq`, `\neq`, `\infty`. (3) **Unicode**: copiar y pegar $\le\ \ge\ \ne\ \sum\ \sqrt{}\ \pi$.
# 
# **Receta de traducción.** Leer de adentro hacia afuera, respetar los paréntesis y recordar que en matemática la multiplicación se omite ($2x=2*x$).
# 
# **Ejemplo resuelto.** $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ con $a=1$, $b=-5$, $c=6$: discriminante $25-24=1$, así que $x_1=\frac{5+1}2=3$ y $x_2=\frac{5-1}2=2$. Y $\sum_{i=1}^4i^2=30=\dfrac{4\cdot5\cdot9}6$.
# 
# #### 💬 Conversación de estudio: «Vectores, probabilidad y código»
# 
# **Ingeniera Camila:** P(A|B) se lee «probabilidad de A dado B». x̄ es la media muestral y σ la desviación estándar. Un vector v = (3, 4) tiene norma ‖v‖ = 5.
# 
# **Aprendiz Iván:** ¿Y cómo paso una fórmula al código?
# 
# **Camila:** Traduces símbolo por símbolo: Σ es un bucle o sum(), ‖v‖ es np.linalg.norm(v), y xᵢ es x[i].
# 
# **Iván:** ¿Y las unidades, como kilo y mili?
# 
# **Camila:** k = 10³ y m = 10⁻³: 5 km son 5 000 m. Primero entiendes qué significa, después programas.
# 
# ### Conceptos clave
# 
# - \frac{a}{b} → a/b
# - x^{2} → x**2
# - \sqrt{x} → sqrt(x)
# - \sum → sum()
# 


import math
# Fórmula: x = (−b ± √(b² − 4ac)) / (2a)
a, b, c = 1, -5, 6
D = b**2 - 4*a*c
x1 = (-b + math.sqrt(D)) / (2*a)
x2 = (-b - math.sqrt(D)) / (2*a)
print("discriminante =", D)
print("x₁ =", x1, "  x₂ =", x2)
# Σ i² para i=1..4 y su fórmula n(n+1)(2n+1)/6
n = 4
print(sum(i**2 for i in range(1, n+1)), "=", n*(n+1)*(2*n+1)//6)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# discriminante = 1
# x₁ = 3.0   x₂ = 2.0
# 30 = 30
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Cómo se escribe \frac{a}{b}?
# 2. ¿Cómo se programa $\sqrt{x}$?
# 3. ¿Qué significa omitir el signo × en 2x?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Es la fracción a sobre b (a/b)
# 2. math.sqrt(x) o x**0.5
# 3. Que es 2 por x: en código hay que escribir 2*x
# 
# </details>
# 
# ### Problema de autoevaluación
# En Python, ¿cómo se escribe $x^{2}$?
# - A) x2
# - B) x**2
# - C) 2x
# - D) $x^{2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. En Python la potencia es **; ^ es otra operación (XOR).
# 
# </details>
