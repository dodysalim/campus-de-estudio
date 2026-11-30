#!/usr/bin/env python
# coding: utf-8

# # Física
# 
# Movimiento, fuerzas, energía, calor, ondas, electricidad y física moderna.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **F1**: 1. El método científico y la física; 2. Magnitudes, Sistema Internacional y conversiones; 3. Notación científica, cifras significativas y errores; 4. Escalares y vectores
# - **F2**: 1. Posición, trayectoria, distancia y desplazamiento; 2. Rapidez, velocidad media e instantánea; 3. Movimiento rectilíneo uniforme (MRU); 4. Movimiento rectilíneo uniformemente variado (MRUV); 5. Caída libre y tiro vertical; 6. Tiro horizontal y tiro parabólico; 7. Movimiento circular uniforme y uniformemente variado
# - **F3**: 1. Fuerza y tipos de fuerzas; 2. Leyes de Newton; 3. Aplicaciones: planos inclinados, poleas y ascensores; 4. Rozamiento; 5. Dinámica circular; 6. Estática: equilibrio, momento de fuerza y palancas; 7. Ley de Hooke y elasticidad; 8. Gravitación universal, satélites y Kepler
# - **F4**: 1. Trabajo mecánico; 2. Energía cinética, potencial y mecánica; 3. Conservación de la energía; 4. Potencia y eficiencia; 5. Cantidad de movimiento e impulso; 6. Conservación del momento y choques
# - **F5**: 1. Densidad y presión; 2. Principios de Pascal y Arquímedes; 3. Fluidos en movimiento: continuidad y Bernoulli; 4. Temperatura, escalas y dilatación; 5. Calor, calor específico y cambios de estado; 6. Gases ideales; 7. Primera y segunda ley de la termodinámica
# - **F6**: 1. Movimiento armónico simple y péndulo; 2. Ondas: tipos y características; 3. Fenómenos ondulatorios; 4. Sonido y efecto Doppler; 5. Luz: naturaleza, reflexión y espejos; 6. Refracción, lentes y el ojo; 7. Espectro electromagnético y color
# - **F7**: 1. Carga eléctrica y ley de Coulomb; 2. Campo eléctrico y potencial; 3. Corriente, resistencia y ley de Ohm; 4. Circuitos en serie y en paralelo; 5. Potencia eléctrica, efecto Joule y consumo; 6. Magnetismo y campo magnético; 7. Inducción electromagnética: Faraday y Lenz; 8. Ondas electromagnéticas y ecuaciones de Maxwell
# - **F8**: 1. Relatividad especial; 2. Física cuántica y efecto fotoeléctrico; 3. El átomo y sus modelos; 4. Radiactividad, fisión y fusión; 5. Energía, sostenibilidad y matriz energética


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


# # Bloque F1

# ## F1.1 · El método científico y la física
# 
# ### Idea intuitiva
# La física es la ciencia de por qué las cosas se mueven, se calientan, brillan o suenan. El método científico es ser un detective curioso: notas algo raro (la manzana cae), te preguntas por qué, propones una explicación, la pruebas con experimentos y concluyes.
# 
# ### Desarrollo
# **Definición.** La **física** estudia la materia, la energía y sus interacciones. El **método científico** sigue estos pasos: observar, plantear una pregunta, formular una hipótesis, experimentar, analizar los datos y concluir. Una **ley** describe un comportamiento que se repite; una **teoría** lo explica.
# 
# **Ejemplo.** Galileo dejó rodar esferas por planos inclinados y midió tiempos: encontró que la distancia es proporcional al cuadrado del tiempo, $d\propto t^2$, señal de aceleración constante.
# 
# **Observación.** Una hipótesis solo es científica si puede ser refutada por un experimento.
# 

# ### Otro ejemplo
# 
# Galileo dejó rodar esferas por planos inclinados y midió tiempos para comprobar que la distancia recorrida es proporcional al cuadrado del tiempo.

# ### Ejercicios propuestos
# 1. Ordena: experimento, hipótesis, observación, conclusión.
# 2. ¿Una teoría científica puede cambiar?
# 3. Da un ejemplo de variable que se puede medir.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Observación → hipótesis → experimento → conclusión
# 2. Sí, si nuevas evidencias la contradicen
# 3. Tiempo, masa, temperatura, longitud…
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué paso del método científico consiste en proponer una posible explicación que se pondrá a prueba?
# - A) Observación
# - B) Hipótesis
# - C) Conclusión
# - D) Análisis
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La hipótesis es una explicación tentativa que se comprueba con experimentos.
# 
# </details>

# ## F1.2 · Magnitudes, Sistema Internacional y conversiones
# 
# ### Idea intuitiva
# Medir es comparar con algo fijo: el metro, el kilogramo, el segundo. Todos en el mundo usan las mismas unidades (el SI) para entenderse, como hablar el mismo idioma. Convertir unidades es como cambiar dólares a centavos: la cantidad es la misma, solo cambia cómo la cuentas.
# 
# ### Desarrollo
# **Definición.** Una **magnitud** es todo lo que se puede medir. Las fundamentales del SI son longitud (m), masa (kg), tiempo (s), corriente (A), temperatura (K), cantidad de sustancia (mol) e intensidad luminosa (cd); las demás son **derivadas**:
# 
# $$\begin{gathered}\mathrm N=\mathrm{kg\cdot m/s^2},\qquad \mathrm J=\mathrm{N\cdot m} \\ \mathrm W=\mathrm{J/s},\qquad \mathrm{Pa}=\mathrm{N/m^2}.\end{gathered}$$
# 
# **Conversión.** Se multiplica por factores de conversión que valen $1$ (por ejemplo $\frac{1000\ \mathrm m}{1\ \mathrm{km}}$).
# 
# **Ejemplo resuelto.**
# 
# $$90\ \frac{\mathrm{km}}{\mathrm h}\cdot\frac{1000\ \mathrm m}{1\ \mathrm{km}}\cdot\frac{1\ \mathrm h}{3600\ \mathrm s}=25\ \frac{\mathrm m}{\mathrm s}.$$
# 
# **Regla práctica.** $\mathrm{km/h}\div3{,}6=\mathrm{m/s}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle 1 \mathrm{km/h} = \frac{1}{3{,}6} \mathrm{m/s}$$
# 
# $$\displaystyle 1 h = 3600 s$$
# 
# $$\displaystyle 1 kg = 1000 g$$
# 
# $$\displaystyle N = kg \cdot \mathrm{m/s^2}$$
# 
# $$\displaystyle J = N \cdot m$$
# 
# $$\displaystyle W = \frac{J}{s}$$
# 
# $$\displaystyle Pa = \mathrm{N/m^2}$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 90 \mathrm{km/h} \cdot (1000 \frac{m}{1} km) \cdot (1 \frac{h}{3600} s) = 25 \mathrm{m/s}$$

# ### Ejercicios propuestos
# 1. Convierte 54 km/h a m/s.
# 2. Convierte 2,5 $\mathrm{g/cm^3}$ a $\mathrm{kg/m^3}$.
# 3. ¿Cuántos segundos tiene un día?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 15 m/s
# 2. $2500 \mathrm{kg/m^3}$
# 3. 86 400 s
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál de estas es una magnitud fundamental del SI?
# - A) Velocidad
# - B) Fuerza
# - C) Masa
# - D) Energía
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La masa es fundamental; las demás son derivadas.
# 
# </details>

# ## F1.3 · Notación científica, cifras significativas y errores
# 
# ### Idea intuitiva
# Ninguna medida es perfecta: si tres personas miden la misma mesa con una cinta, quizá obtengan 1,20 m, 1,21 m y 1,19 m. El error dice qué tan lejos estás del valor real. Por eso se mide varias veces y se saca el promedio.
# 
# ### Desarrollo
# **Definiciones.** La **notación científica** $a\times10^n$ maneja números muy grandes o pequeños. Las **cifras significativas** indican la precisión de una medida. Errores:
# 
# $$E_a=|x-x_{\text{real}}|,\qquad E_r=\frac{E_a}{x_{\text{real}}}\cdot100\%,\qquad \bar x=\frac{\sum x_i}{n}.$$
# 
# Los errores **sistemáticos** vienen del instrumento o del método; los **aleatorios** varían al azar y se reducen promediando.
# 
# **Ejemplo resuelto.** Medidas del período de un péndulo: $2{,}01$ s, $1{,}98$ s y $2{,}04$ s; media $=\frac{6{,}03}{3}=2{,}01$ s. La masa del electrón es $9{,}11\times10^{-31}$ kg.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle E_{a} = |x - x_{\mathrm{real}}|$$
# 
# $$\displaystyle Eᵣ = \frac{E_{a}}{x_{\mathrm{real}}} \cdot 100\%$$
# 
# $$\displaystyle \text{Valor medio } = \frac{\sum x_{i}}{n}$$
# 

# ### Otro ejemplo
# 
# Tres medidas de un péndulo: 2,01 s, 1,98 s y 2,04 s.
# 
# Media = 2,01 s.
# 
# La masa de un electrón es 9,11 × 10⁻³¹ kg.

# ### Ejercicios propuestos
# 1. Escribe 0,000 72 en notación científica.
# 2. ¿Cuántas cifras significativas tiene 3,050?
# 3. Se mide $g = 9{,}6 \mathrm{m/s^2}$ (real 9,8). Error relativo.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 7,2 $\times 10^{-4}$
# 2. 4
# 3. ≈ 2,04%
# 
# </details>
# 
# ### Problema de autoevaluación
# Un objeto mide realmente 50 cm y se obtiene 49 cm. ¿Cuál es el error relativo?
# - A) 1%
# - B) 2%
# - C) 1 cm
# - D) 0,5%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1/50 = 0,02 = 2%.
# 
# </details>

# ## F1.4 · Escalares y vectores
# 
# ### Idea intuitiva
# Algunas cosas se describen solo con un número: «la sandía pesa 3 kg». Eso es un escalar. Otras necesitan además una dirección: «camina 3 cuadras hacia el norte». Eso es un vector, y se dibuja con una flecha.
# 
# ### Desarrollo
# **Definición.** Una magnitud **escalar** queda definida con un número y su unidad (masa, tiempo, energía). Una **vectorial** necesita además dirección y sentido (desplazamiento, velocidad, fuerza). Los vectores se suman con el método del paralelogramo o del polígono, o por componentes:
# 
# $$v_x=v\cos\theta,\qquad v_y=v\operatorname{sen}\theta,\qquad |\vec v|=\sqrt{v_x^2+v_y^2},\qquad \theta=\arctan\frac{v_y}{v_x}.$$
# 
# **Ejemplo resuelto.** Una fuerza de $10$ N a $30^\circ$: $F_x=10\cos30^\circ\approx8{,}66$ N y $F_y=10\operatorname{sen}30^\circ=5$ N. Comprobación: $\sqrt{8{,}66^2+5^2}=10$ ✓.
# 
# #### 💬 Conversación de estudio: «Medir bien»
# 
# **Profesor Andrés:** Mides una mesa y obtienes 1,52 m. ¿Cuántas cifras significativas tiene?
# 
# **Alumna Vanessa:** Tres.
# 
# **Andrés:** ¿Y por qué usamos el Sistema Internacional?
# 
# **Vanessa:** Para que todos hablemos con las mismas unidades: metro, kilogramo y segundo. Si me dan 90 km/h, lo convierto: 90 / 3,6 = 25 m/s.
# 
# **Andrés:** ¿Y qué diferencia hay entre una masa y una fuerza?
# 
# **Vanessa:** La masa es escalar: solo un valor; la fuerza es vectorial: tiene magnitud y dirección.
# 
# **Andrés:** Y toda medida tiene error: por eso se da con su incertidumbre.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle |v| = \sqrt{vx^{2} + vy^{2}}$$
# 
# $$\displaystyle vx = v \cdot \cos \theta$$
# 
# $$\displaystyle vy = v \cdot \operatorname{sen} \theta$$
# 
# $$\displaystyle \theta = \arctan\left(\frac{vy}{vx}\right)$$
# 

# ### Otro ejemplo
# 
# Una fuerza de 10 N a 30°: Fx = 10·cos 30° ≈ 8,66 N;
# 
# $$\displaystyle Fy = 10 \cdot \operatorname{sen} 30^\circ = 5 N$$

# ### Ejercicios propuestos
# 1. ¿La temperatura es escalar o vectorial?
# 2. Componentes de un vector de 20 m a $60^\circ$.
# 3. Resultante de 6 N al este y 2 N al oeste.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Escalar
# 2. $x = 10 m$, y $\approx 17{,}3 m$
# 3. 4 N al este
# 
# </details>
# 
# ### Problema de autoevaluación
# Dos fuerzas de 3 N y 4 N actúan perpendicularmente. ¿Cuál es la resultante?
# - A) 7 N
# - B) 1 N
# - C) 5 N
# - D) 12 N
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $\sqrt{9 + 16} = 5 N$.
# 
# </details>

# # Bloque F2

# ## F2.1 · Posición, trayectoria, distancia y desplazamiento
# 
# ### Idea intuitiva
# Si caminas de tu casa a la tienda y regresas a la mitad del camino, recorriste más distancia de la que te alejaste. La distancia es todo lo que caminaste; el desplazamiento es solo la flecha desde donde empezaste hasta donde terminaste.
# 
# ### Desarrollo
# **Definiciones.** El movimiento es **relativo** a un sistema de referencia. La **trayectoria** es la línea que describe el móvil; la **distancia** es la longitud recorrida (escalar) y el **desplazamiento** es el vector que une la posición inicial con la final:
# 
# $$\Delta x=x_f-x_i .$$
# 
# **Ejemplo resuelto.** Un corredor sale de $x=2$ m, llega a $x=10$ m y regresa a $x=6$ m: distancia $=8+4=12$ m; desplazamiento $=6-2=4$ m.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \Delta x = x_{\mathrm{final}} - x_{\mathrm{inicial}}$$
# 

# ### Otro ejemplo
# 
# Un corredor sale de x = 2 m, va hasta $x = 10 m$ y regresa a x = 6 m: distancia = 8 + 4 = 12 m;
# 
# desplazamiento = 6 − 2 = 4 m.

# ### Ejercicios propuestos
# 1. Un auto va de $x = - 5 m$ a $x = 15 m$. Desplazamiento.
# 2. Das una vuelta a una pista de 400 m. Distancia y desplazamiento.
# 3. ¿Puede la distancia ser menor que el desplazamiento?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 20 m
# 2. 400 m y 0 m
# 3. No, siempre es mayor o igual
# 
# </details>
# 
# ### Problema de autoevaluación
# Una persona camina 40 m al norte y 30 m al este. ¿Cuál es el módulo de su desplazamiento?
# - A) 70 m
# - B) 50 m
# - C) 10 m
# - D) 35 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\sqrt{40^{2} + 30^{2}} = 50 m$.
# 
# </details>

# ## F2.2 · Rapidez, velocidad media e instantánea
# 
# ### Idea intuitiva
# La rapidez es qué tan rápido vas: kilómetros por hora. La velocidad además dice hacia dónde. La velocidad media es el promedio del viaje; la instantánea es lo que marca el velocímetro justo ahora.
# 
# ### Desarrollo
# **Definiciones.** La **rapidez media** es $\dfrac{d}{t}$ (escalar); la **velocidad media** es $\dfrac{\Delta x}{\Delta t}$ (vector). La **velocidad instantánea** es el límite $v=\lim_{\Delta t\to0}\frac{\Delta x}{\Delta t}=\frac{dx}{dt}$ (lo que marca el velocímetro). En un gráfico $x$–$t$, la pendiente es la velocidad.
# 
# **Ejemplo resuelto.** Un bus recorre $120$ km en $1{,}5$ h: rapidez media $=\frac{120}{1{,}5}=80$ km/h.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v_{\mathrm{media}} = \frac{\Delta x}{\Delta t}$$
# 
# $$\displaystyle \text{rapidez media } = \frac{d}{t}$$
# 

# ### Otro ejemplo
# 
# Un bus recorre 120 km en 1,5 h: rapidez media 80 km/h.

# ### Ejercicios propuestos
# 1. Rapidez media de 300 m en 25 s.
# 2. Velocidad media de un auto que avanza 50 m y retrocede 20 m en 10 s.
# 3. ¿Qué representa la pendiente de un gráfico x–t?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 12 m/s
# 2. 3 m/s
# 3. La velocidad
# 
# </details>
# 
# ### Problema de autoevaluación
# Un ciclista recorre 30 km en 1 h y otros 30 km en 2 h. ¿Cuál es su rapidez media total?
# - A) 15 km/h
# - B) 20 km/h
# - C) 22,5 km/h
# - D) 25 km/h
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 60 km en $3 h = 20$ km/h (no es el promedio de 30 y 15).
# 
# </details>

# ## F2.3 · Movimiento rectilíneo uniforme (MRU)
# 
# ### Idea intuitiva
# En el MRU vas siempre a la misma velocidad, como un auto con control de crucero en una carretera recta: cada hora recorres los mismos kilómetros. Distancia = velocidad × tiempo.
# 
# ### Desarrollo
# **Definición.** En el **MRU** la velocidad es constante: se recorren distancias iguales en tiempos iguales y $a=0$.
# 
# $$x=x_0+vt,\qquad d=vt,\qquad t_{\text{encuentro}}=\frac d{v_1+v_2},\qquad t_{\text{alcance}}=\frac d{v_1-v_2}.$$
# 
# En el gráfico $x$–$t$ es una recta; en $v$–$t$, una horizontal, y el área bajo $v$–$t$ es el desplazamiento.
# 
# **Ejemplo resuelto.** Dos autos separados $180$ km van al encuentro a $50$ y $40$ km/h: $t=\frac{180}{90}=2$ h.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x = x_{0} + v \cdot t$$
# 
# $$\displaystyle d = v \cdot t$$
# 
# $$\displaystyle \text{Encuentro:}\ t = \frac{d}{v_{1} + v_{2}}$$
# 
# $$\displaystyle \text{Alcance:}\ t = \frac{d}{v_{1} - v_{2}}$$
# 

# ### Otro ejemplo
# 
# Dos autos separados 180 km van al encuentro a 50 y 40 km/h: t = 180/90 = 2 h.

# ### Ejercicios propuestos
# 1. Un móvil a 15 m/s, ¿cuánto recorre en 2 min?
# 2. Un auto parte de $x = 10 m$ a 5 m/s. Posición en $t = 8 s$.
# 3. Un ladrón huye a 10 m/s y un policía, 100 m detrás, lo persigue a 15 m/s. ¿Cuándo lo alcanza?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1800 m
# 2. 50 m
# 3. 20 s
# 
# </details>
# 
# ### Problema de autoevaluación
# Un tren a 72 km/h (20 m/s) cruza un túnel de 300 m y mide 100 m. ¿Cuánto tarda en cruzarlo completamente?
# - A) 15 s
# - B) 20 s
# - C) 5 s
# - D) 400 s
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Debe recorrer $300 + 100 = 400 m$: 400/20 $= 20 s$.
# 
# </details>

# ## F2.4 · Movimiento rectilíneo uniformemente variado (MRUV)
# 
# ### Idea intuitiva
# En el MRUV la velocidad cambia de forma pareja: cada segundo aumenta (o disminuye) lo mismo, como un auto que acelera al cambiar el semáforo a verde o frena al acercarse a un pare.
# 
# ### Desarrollo
# **Definición.** En el **MRUV** la aceleración $a$ es constante. Las ecuaciones del movimiento son
# 
# $$v=v_0+at,\qquad x=x_0+v_0t+\tfrac12at^2,\qquad v^2=v_0^2+2a\,\Delta x,\qquad \Delta x=\frac{(v_0+v)\,t}{2}.$$
# 
# **Origen.** $a=\frac{dv}{dt}$ constante integra a $v=v_0+at$, y de nuevo a la posición. En $v$–$t$, la pendiente es $a$ y el área es el desplazamiento.
# 
# **Ejemplo resuelto.** Un auto a $20$ m/s frena con $a=-4$ m/s$^2$: $0=20-4t\Rightarrow t=5$ s; recorre $\frac{(20+0)\cdot5}{2}=50$ m. Con la otra ecuación: $0=400+2(-4)\Delta x\Rightarrow\Delta x=50$ m ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v = v_{0} + a \cdot t$$
# 
# $$\displaystyle x = x_{0} + v_{0} \cdot t + \tfrac{1}{2} \cdot a \cdot t^{2}$$
# 
# $$\displaystyle v^{2} = v_{0}^{2} + 2a \cdot \Delta x$$
# 
# $$\displaystyle \Delta x = (v_{0} + v) \cdot \frac{t}{2}$$
# 

# ### Otro ejemplo
# 
# Un auto a 20 m/s frena con a = −4 m/s²: se detiene en t = 5 s y recorre (20 + 0)·5/2 = 50 m.

# ### Ejercicios propuestos
# 1. Velocidad final si $v_{0} = 5$ m/s, a $= 2 \mathrm{m/s^2}, t = 10 s$.
# 2. Aceleración para pasar de 0 a 30 m/s en 6 s.
# 3. Distancia de frenado de 30 m/s a 0 con a $= - 5 \mathrm{m/s^2}$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 25 m/s
# 2. $5 \mathrm{m/s^2}$
# 3. 90 m
# 
# </details>
# 
# ### Problema de autoevaluación
# Un móvil parte del reposo con a $= 3 \mathrm{m/s^2}$. ¿Qué distancia recorre en 4 s?
# - A) 12 m
# - B) 24 m
# - C) 48 m
# - D) 6 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\tfrac{1}{2} \cdot 3 \cdot 16 = 24 m$.
# 
# </details>

# ## F2.5 · Caída libre y tiro vertical
# 
# ### Idea intuitiva
# Si sueltas una manzana y una pera desde la misma altura, sin aire caen juntas: la Tierra las acelera igual a las dos, unos 10 m/s cada segundo. Si lanzas algo hacia arriba, va perdiendo velocidad hasta frenar en lo más alto y luego cae.
# 
# ### Desarrollo
# **Definición.** Sin resistencia del aire, todos los cuerpos caen con la misma aceleración $g\approx9{,}8\ \mathrm{m/s^2}$ (a menudo se usa $10$). Es un MRUV con $a=-g$ (eje hacia arriba):
# 
# $$\begin{gathered}v=v_0-gt,\qquad h=v_0t-\tfrac12gt^2,\qquad h_{\max}=\frac{v_0^2}{2g} \\ t_{\text{subida}}=\frac{v_0}g \\ \text{caída desde reposo: }h=\tfrac12gt^2,\ v=\sqrt{2gh}.\end{gathered}$$
# 
# **Ejemplo resuelto.** Una pelota se lanza hacia arriba a $20$ m/s ($g=10$): sube $t=2$ s hasta $h=\frac{400}{20}=20$ m y vuelve a la mano a los $4$ s (el tiempo de subida es igual al de bajada).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v = v_{0} - g \cdot t$$
# 
# $$\displaystyle h = v_{0} \cdot t - \tfrac{1}{2}g \cdot t^{2}$$
# 
# $$\displaystyle h_{\mathrm{máx}} = \frac{v_{0}^{2}}{2g}$$
# 
# $$\displaystyle t_{\mathrm{subida}} = \frac{v_{0}}{g}$$
# 
# $$\displaystyle \text{Caída desde reposo:}\ h = \tfrac{1}{2}g \cdot t^{2}, v = \sqrt{2gh}$$
# 

# ### Otro ejemplo
# 
# Se lanza una pelota hacia arriba a 20 m/s (g $= 10$): sube 2 s, alcanza 20 m y vuelve a la mano a los 4 s.

# ### Ejercicios propuestos
# 1. Velocidad con que llega al suelo un objeto soltado desde $20 m (g = 10)$.
# 2. Altura máxima de un objeto lanzado hacia arriba a 30 m/s (g $= 10$).
# 3. ¿Cae más rápido una piedra pesada que una liviana en el vacío?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 20 m/s
# 2. 45 m
# 3. No, caen igual
# 
# </details>
# 
# ### Problema de autoevaluación
# Se deja caer una piedra desde $45 m (g = 10 \mathrm{m/s^2})$. ¿Cuánto tarda en llegar al suelo?
# - A) 2 s
# - B) 3 s
# - C) 4,5 s
# - D) 9 s
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $45 = 5t^{2}$ ⇒ $t^{2} = 9$ ⇒ $t = 3 s$.
# 
# </details>

# ## F2.6 · Tiro horizontal y tiro parabólico
# 
# ### Idea intuitiva
# Cuando pateas un balón hacia adelante y hacia arriba, hace dos cosas a la vez: avanza siempre a la misma velocidad horizontal y sube y baja por la gravedad. Juntas, esas dos cosas dibujan una curva llamada parábola.
# 
# ### Desarrollo
# **Idea.** El **tiro parabólico** es la composición de dos movimientos independientes: horizontal con $v_x$ constante (MRU) y vertical con aceleración $-g$ (MRUV).
# 
# $$\begin{gathered}v_x=v_0\cos\theta,\qquad v_y=v_0\operatorname{sen}\theta-gt \\ R=\frac{v_0^2\operatorname{sen}2\theta}{g} \\ H=\frac{(v_0\operatorname{sen}\theta)^2}{2g} \\ t_{\text{vuelo}}=\frac{2v_0\operatorname{sen}\theta}{g}.\end{gathered}$$
# 
# El alcance máximo se logra a $45^\circ$; ángulos complementarios ($30^\circ$ y $60^\circ$) dan el mismo alcance.
# 
# **Ejemplo resuelto.** Una pelota sale horizontalmente a $10$ m/s desde una mesa de $1{,}25$ m ($g=10$): $1{,}25=5t^2\Rightarrow t=0{,}5$ s y $x=10\cdot0{,}5=5$ m.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v_{x} = v_{0} \cdot \cos \theta$$
# 
# $$\displaystyle v_{y} = v_{0} \cdot \operatorname{sen} \theta - g \cdot t$$
# 
# $$\displaystyle x = v_{x} \cdot t$$
# 
# $$\displaystyle R = v_{0}^{2} \cdot \frac{\operatorname{sen} 2\theta }{g}$$
# 
# $$\displaystyle H = \frac{\left(v_{0} \operatorname{sen} \theta\right)^{2}}{2g}$$
# 
# $$\displaystyle t_{\mathrm{vuelo}} = 2v_{0} \frac{\operatorname{sen} \theta }{g}$$
# 

# ### Otro ejemplo
# 
# Una pelota sale horizontal a 10 m/s desde una mesa de 1,25 m (g = 10): cae en t = 0,5 s y llega a x = 5 m.

# ### Ejercicios propuestos
# 1. Tiempo de vuelo para $v_{0} = 30$ m/s a $30^\circ (g = 10)$.
# 2. Altura máxima para $v_{0} = 20$ m/s a $90^\circ (g = 10)$.
# 3. ¿Qué ángulo da el mismo alcance que $25^\circ$?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3 s
# 2. 20 m
# 3. $65^\circ$
# 
# </details>
# 
# ### Problema de autoevaluación
# Un proyectil se lanza a 20 m/s con $45^\circ (g = 10 \mathrm{m/s^2})$. ¿Cuál es su alcance?
# - A) 20 m
# - B) 40 m
# - C) 80 m
# - D) 28 m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $R = 400 \cdot \frac{\operatorname{sen} 90^\circ }{10} = 40 m$.
# 
# </details>

# ## F2.7 · Movimiento circular uniforme y uniformemente variado
# 
# ### Idea intuitiva
# En una rueda de la fortuna que gira parejo vas siempre igual de rápido, pero tu dirección cambia todo el tiempo. Para que eso pase, algo te jala hacia el centro (la estructura de la rueda). El período es lo que tarda en dar una vuelta.
# 
# ### Desarrollo
# **Definiciones.** En el **MCU** la rapidez es constante pero la dirección cambia, así que hay **aceleración centrípeta** hacia el centro. Período $T$ (tiempo de una vuelta), frecuencia $f=\frac1T$ (Hz), velocidad angular $\omega$:
# 
# $$\omega=\frac{2\pi}T=2\pi f,\qquad v=\omega r,\qquad a_c=\frac{v^2}r=\omega^2r .$$
# 
# En el **MCUV**: $\omega=\omega_0+\alpha t$ y $\theta=\omega_0t+\tfrac12\alpha t^2$.
# 
# **Ejemplo resuelto.** Un ventilador gira a $300$ rpm: $f=\frac{300}{60}=5$ Hz, $T=0{,}2$ s, $\omega=2\pi\cdot5=10\pi$ rad/s.
# 
# #### 💬 Conversación de estudio: «Moverse»
# 
# **Entrenador Joel:** Un auto va a 20 m/s constantes. ¿Cuánto recorre en 5 s?
# 
# **Alumno Kevin:** En MRU, d = v·t = 100 m.
# 
# **Joel:** Y si acelera 2 m/s² desde el reposo durante 5 s?
# 
# **Kevin:** MRUV: d = ½ a t² = 25 m, y la velocidad final es 10 m/s.
# 
# **Joel:** ¿Y una piedra soltada?
# 
# **Kevin:** Caída libre con g ≈ 9,8 m/s²; en el tiro parabólico los movimientos horizontal y vertical son independientes.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \omega = \frac{2\pi }{T} = 2\pi f$$
# 
# $$\displaystyle v = \omega \cdot r$$
# 
# $$\displaystyle a_{c} = \frac{v^{2}}{r} = \omega ^{2}r$$
# 
# $$\displaystyle \text{MCUV:}\ \omega = \omega _{0} + \alpha t$$
# 
# $$\displaystyle \theta = \omega _{0}t + \tfrac{1}{2}\alpha t^{2}$$
# 

# ### Otro ejemplo
# 
# Un ventilador gira a 300 rpm: f = 5 Hz, T = 0,2 s, ω = 10π rad/s.

# ### Ejercicios propuestos
# 1. Período de un disco que da 45 vueltas por minuto.
# 2. Aceleración centrípeta de un auto a 20 m/s en una curva de 100 m de radio.
# 3. Convierte 120 rpm a rad/s.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\approx 1{,}33 s$
# 2. $4 \mathrm{m/s^2}$
# 3. 4π ≈ 12,57 rad/s
# 
# </details>
# 
# ### Problema de autoevaluación
# Una rueda de 0,4 m de radio gira con $\omega = 5$ rad/s. ¿Cuál es la velocidad de un punto del borde?
# - A) 2 m/s
# - B) 12,5 m/s
# - C) 0,08 m/s
# - D) 20 m/s
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $v = \omega r = 5 \cdot 0{,}4 = 2$ m/s.
# 
# </details>

# # Bloque F3

# ## F3.1 · Fuerza y tipos de fuerzas
# 
# ### Idea intuitiva
# Una fuerza es un empujón o un jalón. Empujar un carrito, jalar una cuerda o la Tierra atrayendo una manzana son fuerzas. Se miden en newtons; un newton es más o menos lo que pesa una manzana pequeña.
# 
# ### Desarrollo
# **Definición.** Una **fuerza** es una interacción que puede cambiar el movimiento o deformar un cuerpo; se mide en newtons ($1\ \mathrm N=1\ \mathrm{kg\cdot m/s^2}$). Fuerzas comunes: **peso** $P=mg$, **normal** (perpendicular al apoyo), **tensión** (cuerdas), **rozamiento** y **elástica**. El **diagrama de cuerpo libre** dibuja todas las fuerzas que actúan sobre un objeto.
# 
# **Ejemplo resuelto.** Un libro de $2$ kg sobre una mesa ($g=10$): peso $20$ N hacia abajo y normal $20$ N hacia arriba; la fuerza neta es cero.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P = m \cdot g$$
# 
# $$\displaystyle 1 N = 1 kg \cdot \mathrm{m/s^2}$$
# 

# ### Otro ejemplo
# 
# Un libro de 2 kg sobre una mesa: peso 20 N hacia abajo y normal 20 N hacia arriba (g $= 10$).

# ### Ejercicios propuestos
# 1. Peso de 5 kg en la Luna (g $= 1{,}6 \mathrm{m/s^2}$).
# 2. ¿Cambia la masa de un astronauta en la Luna?
# 3. Dibuja (describe) las fuerzas sobre una lámpara colgada.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 8 N
# 2. No, solo cambia su peso
# 3. Peso hacia abajo y tensión hacia arriba
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto pesa en la Tierra una persona de $70 kg? (g = 9{,}8 \mathrm{m/s^2})$
# - A) 70 N
# - B) 686 N
# - C) 7,14 N
# - D) 700 kg
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $P = 70 \cdot 9{,}8 = 686 N$. La masa (kg) no es lo mismo que el peso (N).
# 
# </details>

# ## F3.2 · Leyes de Newton
# 
# ### Idea intuitiva
# 1.ª ley: las cosas son «perezosas»; si nada las empuja, siguen como estaban. 2.ª ley: cuanto más fuerte empujas, más acelera; cuanto más pesado es, menos acelera (empujar un carrito vacío vs. uno lleno). 3.ª ley: si empujas la pared, la pared te empuja a ti.
# 
# ### Desarrollo
# **Leyes de Newton.**
# 
# 1. *Inercia:* si $\Sigma\vec F=0$, el cuerpo sigue en reposo o con velocidad constante.
# 2. *Fundamental:* $\ \Sigma\vec F=m\vec a$.
# 3. *Acción y reacción:* las fuerzas aparecen en pares iguales y opuestos que actúan sobre **cuerpos distintos**.
# 
# **Ejemplo resuelto.** Un carrito de $10$ kg es empujado con $50$ N sin rozamiento: $a=\frac{50}{10}=5\ \mathrm{m/s^2}$. Al saltar desde un bote, este retrocede (3.ª ley).
# 
# **Error frecuente.** Creer que acción y reacción se cancelan: no lo hacen porque actúan sobre cuerpos diferentes.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \sum F = m \cdot a$$
# 

# ### Otro ejemplo
# 
# Se empuja un carrito de 10 kg con 50 N sin rozamiento: a = 5 m/s².
# 
# Al saltar desde un bote, el bote retrocede (3.ª ley).

# ### Ejercicios propuestos
# 1. Fuerza para acelerar 1500 kg a $2 \mathrm{m/s^2}$.
# 2. Una fuerza de 60 N acelera un cuerpo a $4 \mathrm{m/s^2}$. Masa.
# 3. Si la fuerza neta sobre un auto es cero, ¿puede moverse?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3000 N
# 2. 15 kg
# 3. Sí, con velocidad constante
# 
# </details>
# 
# ### Problema de autoevaluación
# Al frenar bruscamente un bus, los pasajeros se van hacia adelante. ¿Qué ley lo explica?
# - A) Primera (inercia)
# - B) Segunda
# - C) Tercera
# - D) Ley de Hooke
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Los pasajeros tienden a seguir moviéndose.
# 
# </details>

# ## F3.3 · Aplicaciones: planos inclinados, poleas y ascensores
# 
# ### Idea intuitiva
# En una rampa, el peso se divide en dos: una parte empuja el objeto hacia abajo de la rampa y otra lo aprieta contra ella. En un ascensor que arranca hacia arriba te sientes más pesado porque el piso te empuja más fuerte para subirte.
# 
# ### Desarrollo
# **Plano inclinado.** El peso se descompone en $P\operatorname{sen}\theta$ (paralelo, hace deslizar) y $P\cos\theta$ (perpendicular, equilibrada por la normal $N$):
# 
# $$a=g\operatorname{sen}\theta\ (\text{sin roce}),\qquad N=mg\cos\theta .$$
# 
# **Máquina de Atwood.** $a=\dfrac{(m_1-m_2)g}{m_1+m_2}$. **Ascensor** que acelera hacia arriba: $N=m(g+a)$ (peso aparente mayor).
# 
# **Ejemplo resuelto.** Un bloque baja por un plano de $30^\circ$ sin roce: $a=10\cdot\operatorname{sen}30^\circ=5\ \mathrm{m/s^2}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Plano sin roce:}\ a = g \cdot \operatorname{sen} \theta$$
# 
# $$\displaystyle N = mg \cdot \cos \theta$$
# 
# $$\displaystyle \text{Atwood:}\ a = \frac{(m_{1} - m_{2})g}{m_{1} + m_{2}}$$
# 
# $$\displaystyle \text{Ascensor:}\ N = m(g \pm a)$$
# 

# ### Otro ejemplo
# 
# Un bloque baja por un plano de $30^\circ$ sin roce: a = 10·0,5 = 5 m/s².

# ### Ejercicios propuestos
# 1. Atwood con 3 kg y $2 kg (g = 10)$. Aceleración.
# 2. Normal sobre un bloque de 10 kg en un plano de $60^\circ (g = 10)$.
# 3. Ascensor bajando con a $= 2 \mathrm{m/s^2}$, persona de $50 kg (g = 10)$. Peso aparente.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $2 \mathrm{m/s^2}$
# 2. 50 N
# 3. 400 N
# 
# </details>
# 
# ### Problema de autoevaluación
# Una persona de 60 kg está en un ascensor que sube acelerando a $2 \mathrm{m/s^2} (g = 10)$. ¿Cuánto marca la balanza?
# - A) 480 N
# - B) 600 N
# - C) 720 N
# - D) 120 N
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. N = 60(10 + 2) = 720 N.
# 
# </details>

# ## F3.4 · Rozamiento
# 
# ### Idea intuitiva
# El rozamiento es la «pega» entre superficies que frena el deslizamiento. Sin él no podrías caminar (tus zapatos resbalarían) ni frenar el auto. Cuesta más empezar a mover un mueble que mantenerlo moviéndose.
# 
# ### Desarrollo
# **Definición.** El **rozamiento** se opone al deslizamiento. *Estático:* impide que empiece el movimiento, $f_s\le\mu_sN$. *Cinético:* actúa mientras desliza, $f_k=\mu_kN$ (normalmente $\mu_k<\mu_s$). Depende de las superficies y de la normal, no del área de contacto.
# 
# **Ejemplo resuelto.** Caja de $20$ kg con $\mu_k=0{,}25$ ($g=10$): $N=200$ N y $f_k=0{,}25\cdot200=50$ N. Si se empuja con $80$ N: $a=\frac{80-50}{20}=1{,}5\ \mathrm{m/s^2}$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle f_{s} \le µ_{s} \cdot N$$
# 
# $$\displaystyle f_{k} = µ_{k} \cdot N$$
# 

# ### Otro ejemplo
# 
# Una caja de 20 kg con µₖ = 0,25 (g = 10): fₖ = 0,25·200 = 50 N.
# 
# Si se empuja con 80 N, a = (80 − 50)/20 = 1,5 m/s².

# ### Ejercicios propuestos
# 1. Fuerza mínima para mover 40 kg con µₛ $= 0{,}5 (g = 10)$.
# 2. Un disco desliza a 6 m/s y se detiene por roce µ $= 0{,}3 (g = 10)$. Distancia.
# 3. ¿El rozamiento depende del área de contacto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 200 N
# 2. 6 m
# 3. No (en el modelo básico)
# 
# </details>
# 
# ### Problema de autoevaluación
# Un bloque de 5 kg desliza sobre el piso con µ = 0,2 y lo empujan con $30 N (g = 10)$. ¿Cuál es su aceleración?
# - A) $6 \mathrm{m/s^2}$
# - B) $4 \mathrm{m/s^2}$
# - C) $2 \mathrm{m/s^2}$
# - D) $10 \mathrm{m/s^2}$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $f = 0{,}2 \cdot 50 = 10 N$; a = (30 − 10)/5 $= 4 \mathrm{m/s^2}$.
# 
# </details>

# ## F3.5 · Dinámica circular
# 
# ### Idea intuitiva
# Si das vueltas a una piedra atada a una cuerda, la cuerda la jala hacia tu mano todo el tiempo. Si la cuerda se rompe, la piedra sale disparada en línea recta. Esa fuerza hacia el centro es la fuerza centrípeta.
# 
# ### Desarrollo
# **Definición.** Para describir un círculo se necesita una fuerza neta hacia el centro, la **fuerza centrípeta**:
# 
# $$F_c=\frac{mv^2}{r}=m\omega^2r .$$
# 
# No es una fuerza nueva: la aportan la tensión, el rozamiento, la normal o la gravedad según el caso. En una curva plana, $v_{\max}=\sqrt{\mu gr}$.
# 
# **Ejemplo resuelto.** Un auto de $1000$ kg toma una curva de $50$ m a $10$ m/s: $F_c=\frac{1000\cdot100}{50}=2000$ N, aportados por el rozamiento.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle F_{c} = m \cdot \frac{v^{2}}{r} = m \cdot \omega ^{2} \cdot r$$
# 
# $$\displaystyle \text{Curva plana:}\ v_{\mathrm{máx}} = \sqrt{µ \cdot g \cdot r}$$
# 

# ### Otro ejemplo
# 
# Un auto de 1000 kg toma una curva de 50 m a 10 m/s: F_c = 1000·100/50 = 2000 N, que aporta el rozamiento.

# ### Ejercicios propuestos
# 1. Velocidad máxima en una curva de 40 m con µ $= 0{,}4 (g = 10)$.
# 2. ¿Quién aporta la fuerza centrípeta a la Luna?
# 3. Fuerza centrípeta sobre 2 kg con $\omega = 3$ rad/s y $r = 0{,}5 m$.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 4√10 ≈ 12,6 m/s
# 2. La gravedad de la Tierra
# 3. 9 N
# 
# </details>
# 
# ### Problema de autoevaluación
# Una piedra de 0,5 kg gira atada a una cuerda de 1 m a 4 m/s (horizontal). ¿Cuál es la tensión?
# - A) 2 N
# - B) 4 N
# - C) 8 N
# - D) 16 N
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $T = 0{,}5 \cdot \frac{16}{1} = 8 N$.
# 
# </details>

# ## F3.6 · Estática: equilibrio, momento de fuerza y palancas
# 
# ### Idea intuitiva
# Un sube y baja se equilibra cuando el peso por la distancia al centro es igual en ambos lados: un niño pesado cerca del centro equilibra a uno liviano lejos. Por eso con una palanca larga puedes levantar algo muy pesado.
# 
# ### Desarrollo
# **Definición.** Un cuerpo está en **equilibrio** de traslación si $\Sigma\vec F=0$ y de rotación si $\Sigma\tau=0$. El **momento** (torque) de una fuerza respecto a un eje es
# 
# $$\tau=F\cdot d\qquad(d=\text{brazo, distancia perpendicular al eje}).$$
# 
# Palanca en equilibrio: $F_1d_1=F_2d_2$.
# 
# **Ejemplo resuelto.** En un sube y baja, un niño de $30$ kg a $2$ m del centro se equilibra con otro de $40$ kg a $1{,}5$ m: $30\cdot2=60=40\cdot1{,}5$ ✓.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \tau = F \cdot d$$
# 
# $$\displaystyle \text{Equilibrio:}\ \sum F = 0 \text{y } \sum \tau = 0$$
# 
# $$\displaystyle \text{Palanca:}\ F_{1} \cdot d_{1} = F_{2} \cdot d_{2}$$
# 

# ### Otro ejemplo
# 
# Un niño de 30 kg a 2 m del centro de un sube y baja se equilibra con otro de 40 kg a 1,5 m: 30·2 = 40·1,5 = 60.

# ### Ejercicios propuestos
# 1. Momento de 20 N aplicada a 0,3 m del eje.
# 2. ¿Dónde debe sentarse una niña de 25 kg para equilibrar a un niño de 50 kg sentado a 1 m?
# 3. Dos cuerdas sostienen 100 N simétricamente y verticales. Tensión de cada una.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $6 N \cdot m$
# 2. A 2 m
# 3. 50 N
# 
# </details>
# 
# ### Problema de autoevaluación
# Con una palanca, una fuerza de 100 N a 2 m del apoyo equilibra un peso a 0,5 m. ¿Cuánto vale el peso?
# - A) 25 N
# - B) 200 N
# - C) 400 N
# - D) 50 N
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $100 \cdot 2 = P \cdot 0{,}5$ ⇒ $P = 400 N$.
# 
# </details>

# ## F3.7 · Ley de Hooke y elasticidad
# 
# ### Idea intuitiva
# Un resorte se estira más cuanto más lo jalas: el doble de fuerza, el doble de estiramiento. Así funcionan las balanzas de colgar en el mercado. Si lo estiras demasiado se daña y ya no vuelve a su forma.
# 
# ### Desarrollo
# **Ley de Hooke.** Mientras no se supere el límite elástico, la fuerza de un resorte es proporcional a su deformación:
# 
# $$F=kx,\qquad E_{\text{elást}}=\tfrac12kx^2,\qquad \text{serie: }\frac1k=\frac1{k_1}+\frac1{k_2},\qquad \text{paralelo: }k=k_1+k_2 .$$
# 
# $k$ (N/m) mide la rigidez; el dinamómetro usa este principio.
# 
# **Ejemplo resuelto.** Un resorte con $k=400$ N/m se estira $5$ cm: $F=400\cdot0{,}05=20$ N y $E=\frac12\cdot400\cdot0{,}05^2=0{,}5$ J.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle F = k \cdot x$$
# 
# $$\displaystyle \text{Energía elástica:}\ E = \tfrac{1}{2}k \cdot x^{2}$$
# 
# $$\displaystyle \text{Serie:}\ \frac{1}{k} = \frac{1}{k_{1}} + \frac{1}{k_{2}}$$
# 
# $$\displaystyle \text{Paralelo:}\ k = k_{1} + k_{2}$$
# 

# ### Otro ejemplo
# 
# Un resorte de k = 400 N/m se estira 5 cm con F = 400·0,05 = 20 N.

# ### Ejercicios propuestos
# 1. Estiramiento de un resorte de 500 N/m con 25 N.
# 2. Energía guardada en un resorte de 200 N/m estirado 0,1 m.
# 3. Dos resortes de 100 N/m en paralelo. k equivalente.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 5 cm
# 2. 1 J
# 3. 200 N/m
# 
# </details>
# 
# ### Problema de autoevaluación
# Un resorte se estira 10 cm al colgarle $2 kg (g = 10)$. ¿Cuál es su constante?
# - A) 20 N/m
# - B) 200 N/m
# - C) 0,2 N/m
# - D) 2 N/m
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. k = 20/0,1 $= 200$ N/m.
# 
# </details>

# ## F3.8 · Gravitación universal, satélites y Kepler
# 
# ### Idea intuitiva
# Todas las cosas con masa se atraen. La Tierra atrae a la manzana y la manzana a la Tierra, pero la Tierra es tan grande que solo vemos caer la manzana. Esa misma fuerza mantiene a la Luna dando vueltas alrededor nuestro.
# 
# ### Desarrollo
# **Ley de gravitación universal.** Dos masas se atraen con una fuerza
# 
# $$\begin{gathered}F=G\frac{m_1m_2}{r^2},\qquad G=6{,}67\times10^{-11}\ \mathrm{N\,m^2/kg^2} \\ g=\frac{GM}{R^2},\qquad v_{\text{órbita}}=\sqrt{\frac{GM}{r}}.\end{gathered}$$
# 
# **Leyes de Kepler.** Órbitas elípticas; áreas iguales en tiempos iguales; $\dfrac{T^2}{r^3}=\text{constante}$.
# 
# **Ejemplo resuelto.** Un planeta con el doble de masa que la Tierra y el mismo radio tendría $g'=\frac{G(2M)}{R^2}=2g$.
# 
# #### 💬 Conversación de estudio: «Fuerzas»
# 
# **Profesora Marta:** Un bloque de 10 kg es empujado con 50 N sobre una superficie sin fricción. ¿Aceleración?
# 
# **Alumno Esteban:** Segunda ley: a = F/m = 5 m/s².
# 
# **Marta:** ¿Y qué dice la tercera ley?
# 
# **Esteban:** A toda acción corresponde una reacción igual y opuesta, en cuerpos distintos.
# 
# **Marta:** ¿Y el rozamiento?
# 
# **Esteban:** Se opone al movimiento: f = μN.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle F = G \cdot \frac{m_{1}m_{2}}{r^{2}}$$
# 
# $$\displaystyle G = 6{,}67 \times 10^{-11} N \cdot \frac{m^{2}}{kg^{2}}$$
# 
# $$\displaystyle g = \frac{GM}{R^{2}}$$
# 
# $$\displaystyle v_{\mathrm{órbita}} = \sqrt{\frac{GM}{r}}$$
# 
# $$\displaystyle \frac{T^{2}}{r^{3}} = \text{constante}$$
# 

# ### Otro ejemplo
# 
# Si un planeta tuviera el doble de masa que la Tierra y el mismo radio, su gravedad sería 2g.

# ### Ejercicios propuestos
# 1. Gravedad en un planeta con la misma masa que la Tierra y el doble de radio.
# 2. Según Kepler, ¿un planeta va más rápido cerca o lejos del Sol?
# 3. Si r se triplica, ¿cómo cambia F?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. g/4
# 2. Más rápido cerca (ley de las áreas)
# 3. Se divide entre 9
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la distancia entre dos cuerpos se reduce a la mitad, la fuerza gravitatoria:
# - A) Se reduce a la mitad
# - B) Se duplica
# - C) Se cuadruplica
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $F \propto \frac{1}{r^{2}}: \left(\frac{1}{2}\right)^{-2} = 4$.
# 
# </details>

# # Bloque F4

# ## F4.1 · Trabajo mecánico
# 
# ### Idea intuitiva
# En física, trabajo es mover algo con una fuerza. Si empujas una caja y avanza, hiciste trabajo. Si empujas una pared y no se mueve, aunque te canses, el trabajo físico es cero.
# 
# ### Desarrollo
# **Definición.** El **trabajo** de una fuerza constante es
# 
# $$W=F\,d\cos\theta,$$
# 
# con $\theta$ el ángulo entre la fuerza y el desplazamiento. Solo la componente en la dirección del movimiento hace trabajo. Puede ser positivo (a favor), negativo (en contra, como el rozamiento) o nulo (fuerza perpendicular, como la normal). Unidad: joule ($1\ \mathrm J=1\ \mathrm{N\,m}$). **Teorema trabajo–energía:** $W_{\text{neto}}=\Delta E_c$.
# 
# **Ejemplo resuelto.** Se arrastra una caja $10$ m con $50$ N a $60^\circ$: $W=50\cdot10\cdot\cos60^\circ=250$ J.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle W = F \cdot d \cdot \cos \theta$$
# 
# $$\displaystyle W_{\mathrm{neto}} = \Delta Ec$$
# 

# ### Otro ejemplo
# 
# Se arrastra una caja 10 m con 50 N a 60°: W = 50·10·0,5 = 250 J.

# ### Ejercicios propuestos
# 1. Trabajo de 40 N horizontales a lo largo de 5 m.
# 2. Trabajo del peso al subir 2 kg a 3 m de altura (g $= 10$).
# 3. Trabajo del rozamiento de 15 N en 4 m.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 200 J
# 2. −60 J
# 3. −60 J
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánto trabajo hace la normal sobre un bloque que se desliza horizontalmente?
# - A) mgd
# - B) Positivo
# - C) Cero
# - D) Negativo
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La normal es perpendicular al desplazamiento: cos $90^\circ = 0$.
# 
# </details>

# ## F4.2 · Energía cinética, potencial y mecánica
# 
# ### Idea intuitiva
# La energía es la capacidad de hacer algo. Una manzana en la rama tiene energía guardada por estar alta (potencial). Cuando cae, esa energía se convierte en movimiento (cinética). Un resorte apretado también guarda energía.
# 
# ### Desarrollo
# **Definiciones.**
# 
# $$E_c=\tfrac12mv^2,\qquad E_p=mgh,\qquad E_e=\tfrac12kx^2,\qquad E_m=E_c+E_p .$$
# 
# La energía cinética es la del movimiento; la potencial gravitatoria depende de la altura; la elástica es la de un resorte deformado.
# 
# **Ejemplo resuelto.** Un balón de $0{,}5$ kg a $10$ m/s tiene $E_c=\frac12\cdot0{,}5\cdot100=25$ J. A $4$ m de altura ($g=10$): $E_p=0{,}5\cdot10\cdot4=20$ J.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle Ec = \tfrac{1}{2}mv^{2}$$
# 
# $$\displaystyle Ep = \text{mgh}$$
# 
# $$\displaystyle Ee = \tfrac{1}{2}kx^{2}$$
# 
# $$\displaystyle Em = Ec + Ep$$
# 

# ### Otro ejemplo
# 
# Un balón de 0,5 kg a 10 m/s tiene Ec = 25 J.
# 
# A 4 m de altura (g $= 10$) tiene Ep = 20 J.

# ### Ejercicios propuestos
# 1. Ec de 1200 kg a 15 m/s.
# 2. Ep de 3 kg a $8 m (g = 10)$.
# 3. ¿A qué velocidad tiene 2 kg una Ec de 100 J?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 135 000 J
# 2. 240 J
# 3. 10 m/s
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la velocidad de un auto se duplica, su energía cinética:
# - A) Se duplica
# - B) Se triplica
# - C) Se cuadruplica
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $Ec \propto v^{2}: 2^{2} = 4$.
# 
# </details>

# ## F4.3 · Conservación de la energía
# 
# ### Idea intuitiva
# La energía no se crea ni se destruye, solo cambia de forma. En una montaña rusa, la altura del inicio se convierte en velocidad en la bajada y vuelve a convertirse en altura en la siguiente subida. Con rozamiento, parte se convierte en calor.
# 
# ### Desarrollo
# **Principio.** Si solo actúan fuerzas conservativas (peso, resorte), la energía mecánica se conserva:
# 
# $$E_{c1}+E_{p1}=E_{c2}+E_{p2}.$$
# 
# Con rozamiento, $E_{m1}=E_{m2}+|W_{\text{roz}}|$: parte se transforma en calor. La energía **total** del universo siempre se conserva.
# 
# **Ejemplo resuelto.** Un carrito parte del reposo a $20$ m ($g=10$): $mgh=\frac12mv^2\Rightarrow v=\sqrt{2gh}=\sqrt{400}=20$ m/s (no depende de la masa).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle Ec_{1} + Ep_{1} = Ec_{2} + Ep_{2}$$
# 
# $$\displaystyle \text{Con roce:}\ Em_{1} = Em_{2} + |W_{\mathrm{roz}}|$$
# 
# $$\displaystyle \text{Caída:}\ v = \sqrt{2gh}$$
# 

# ### Otro ejemplo
# 
# Un carrito de montaña rusa parte del reposo a $20 m (g = 10)$: abajo llega a v = √400 = 20 m/s.

# ### Ejercicios propuestos
# 1. Un péndulo se suelta a 0,8 m sobre su punto más bajo (g $= 10$). Velocidad abajo.
# 2. Un bloque de 2 kg llega abajo con 8 m/s tras bajar $5 m (g = 10)$. Energía perdida por roce.
# 3. Altura que alcanza una pelota lanzada hacia arriba a 12 m/s (g $= 10$).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 4 m/s
# 2. 36 J
# 3. 7,2 m
# 
# </details>
# 
# ### Problema de autoevaluación
# Un objeto se suelta desde 5 m sin roce (g $= 10 \mathrm{m/s^2}$). ¿Con qué velocidad llega al suelo?
# - A) 5 m/s
# - B) 10 m/s
# - C) 50 m/s
# - D) 25 m/s
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $v = \sqrt{2 \cdot 10 \cdot 5} = 10$ m/s.
# 
# </details>

# ## F4.4 · Potencia y eficiencia
# 
# ### Idea intuitiva
# La potencia es qué tan rápido haces un trabajo. Subir las escaleras caminando o corriendo es el mismo trabajo, pero corriendo usas más potencia. Un foco de 100 W gasta energía más rápido que uno de 10 W.
# 
# ### Desarrollo
# **Definiciones.** La **potencia** es la rapidez con que se realiza trabajo: $P=\dfrac Wt=Fv$ (unidad: watt, $1\ \mathrm W=1\ \mathrm{J/s}$; $1\ \mathrm{hp}\approx746$ W). La **eficiencia** es
# 
# $$\eta=\frac{P_{\text{útil}}}{P_{\text{consumida}}}\cdot100\%,\qquad 1\ \mathrm{kWh}=3{,}6\times10^6\ \mathrm J.$$
# 
# **Ejemplo resuelto.** Un motor sube $100$ kg a $12$ m en $20$ s ($g=10$): $W=1000\cdot12=12\,000$ J, $P=\frac{12\,000}{20}=600$ W.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P = \frac{W}{t} = F \cdot v$$
# 
# $$\displaystyle \eta = \frac{P_{\mathrm{útil}}}{P_{\mathrm{consumida}}} \cdot 100\%$$
# 
# $$\displaystyle 1 \text{kWh } = 3{,}6 \times 10^{6} J$$
# 

# ### Otro ejemplo
# 
# Un motor sube 100 kg a 12 m en 20 s (g = 10): P = 12 000/20 = 600 W.

# ### Ejercicios propuestos
# 1. Potencia para hacer 3000 J en 15 s.
# 2. Energía en kWh de un foco de 100 W encendido 10 h.
# 3. Potencia de un auto que ejerce 2000 N a 25 m/s.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 200 W
# 2. 1 kWh
# 3. 50 000 W
# 
# </details>
# 
# ### Problema de autoevaluación
# Un motor consume 2000 W y entrega 1500 W útiles. ¿Cuál es su eficiencia?
# - A) 25%
# - B) 75%
# - C) 133%
# - D) 50%
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1500/2000 = 0,75 = 75%.
# 
# </details>

# ## F4.5 · Cantidad de movimiento e impulso
# 
# ### Idea intuitiva
# La cantidad de movimiento es masa por velocidad: un camión lento puede ser tan difícil de detener como una bicicleta muy rápida. El impulso explica por qué un airbag protege: alarga el tiempo del golpe y así la fuerza es menor.
# 
# ### Desarrollo
# **Definiciones.** La **cantidad de movimiento** es $\vec p=m\vec v$ (vector). El **impulso** $\vec I=\vec F\,\Delta t$ es igual al cambio de cantidad de movimiento: $\vec I=\Delta\vec p$. Por eso las bolsas de aire alargan el tiempo del choque: el mismo $\Delta p$ con menor fuerza.
# 
# **Ejemplo resuelto.** Una pelota de $0{,}2$ kg llega a $10$ m/s y rebota a $10$ m/s: $\Delta p=0{,}2\,[10-(-10)]=4\ \mathrm{kg\,m/s}$. Si el contacto dura $0{,}02$ s, $F=\frac{4}{0{,}02}=200$ N.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle p = m \cdot v$$
# 
# $$\displaystyle I = F \cdot \Delta t = \Delta p$$
# 

# ### Otro ejemplo
# 
# Una pelota de 0,2 kg llega a 10 m/s y rebota a 10 m/s: Δp = 0,2·(10 − (−10)) = 4 kg·m/s.

# ### Ejercicios propuestos
# 1. Cantidad de movimiento de 1000 kg a 20 m/s.
# 2. Fuerza media si $\Delta p = 12 N \cdot s$ en 0,04 s.
# 3. ¿Por qué se flexionan las rodillas al caer?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $20\,000 kg \cdot \mathrm{m/s}$
# 2. 300 N
# 3. Para aumentar el tiempo y reducir la fuerza
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué impulso recibe un cuerpo de 3 kg que pasa de 2 m/s a 8 m/s?
# - A) $6 N \cdot s$
# - B) $18 N \cdot s$
# - C) $24 N \cdot s$
# - D) $30 N \cdot s$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $\Delta p = 3 \cdot (8 - 2) = 18 N \cdot s$.
# 
# </details>

# ## F4.6 · Conservación del momento y choques
# 
# ### Idea intuitiva
# Si dos patinadores en reposo se empujan, salen en direcciones opuestas: el más liviano sale más rápido. En los choques, el movimiento total antes y después es el mismo si nada externo interviene.
# 
# ### Desarrollo
# **Principio.** Si no hay fuerzas externas, la cantidad de movimiento total se conserva:
# 
# $$m_1v_1+m_2v_2=m_1v_1'+m_2v_2'.$$
# 
# *Choque elástico:* se conservan $p$ y $E_c$. *Inelástico:* solo $p$. *Perfectamente inelástico:* quedan unidos, $v'=\dfrac{m_1v_1+m_2v_2}{m_1+m_2}$.
# 
# **Ejemplo resuelto.** Un vagón de $2000$ kg a $3$ m/s choca con otro de $1000$ kg en reposo y quedan unidos: $v'=\frac{6000}{3000}=2$ m/s. La energía cinética pasa de $9000$ J a $6000$ J: la diferencia se disipa.
# 
# #### 💬 Conversación de estudio: «Energía»
# 
# **Ingeniera Diana:** Levantas una caja de 2 kg a 3 m. ¿Qué energía potencial gana?
# 
# **Alumno Tomás:** m g h = 2 · 9,8 · 3 ≈ 59 J.
# 
# **Diana:** Si cae, ¿con qué velocidad llega abajo, sin fricción?
# 
# **Tomás:** Conservación de la energía: ½ m v² = m g h, así que v = √(2 g h) ≈ 7,7 m/s.
# 
# **Diana:** ¿Y en un choque?
# 
# **Tomás:** Se conserva la cantidad de movimiento.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle m_{1}v_{1} + m_{2}v_{2} = m_{1}v_{1}' + m_{2}v_{2}'$$
# 
# $$\displaystyle \text{Unidos:}\ v' = \frac{m_{1}v_{1} + m_{2}v_{2}}{m_{1} + m_{2}}$$
# 

# ### Otro ejemplo
# 
# Un vagón de 2000 kg a 3 m/s choca con otro de 1000 kg en reposo y quedan unidos: v' = 6000/3000 $= 2$ m/s.

# ### Ejercicios propuestos
# 1. Una bala de 0,01 kg a 400 m/s se incrusta en un bloque de 1,99 kg en reposo. Velocidad final.
# 2. En un choque elástico de masas iguales, una en reposo, ¿qué pasa?
# 3. ¿Se conserva la energía cinética en un choque perfectamente inelástico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2 m/s
# 2. Intercambian velocidades
# 3. No
# 
# </details>
# 
# ### Problema de autoevaluación
# Un cañón de 500 kg dispara una bala de 5 kg a 200 m/s. ¿Con qué velocidad retrocede?
# - A) 2 m/s
# - B) 5 m/s
# - C) 20 m/s
# - D) 0,5 m/s
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. $0 = 5 \cdot 200 - 500 \cdot v$ ⇒ $v = 2$ m/s.
# 
# </details>

# # Bloque F5

# ## F5.1 · Densidad y presión
# 
# ### Idea intuitiva
# La densidad dice qué tan «apretada» está la materia: un kilo de plumas ocupa mucho más que un kilo de hierro. La presión es la fuerza repartida en un área: una aguja pincha porque toda la fuerza se concentra en una punta diminuta.
# 
# ### Desarrollo
# **Definiciones.** **Densidad** $\rho=\dfrac mV$; **presión** $P=\dfrac FA$ (Pa $=\mathrm{N/m^2}$). En un líquido la presión crece con la profundidad:
# 
# $$\begin{gathered}P_{\text{hidrostática}}=\rho gh,\qquad P_{\text{abs}}=P_{\text{atm}}+\rho gh \\ \rho_{\text{agua}}=1000\ \mathrm{kg/m^3} \\ 1\ \text{atm}\approx101\,300\ \mathrm{Pa}.\end{gathered}$$
# 
# **Ejemplo resuelto.** A $10$ m bajo el agua ($g=10$): $\rho gh=1000\cdot10\cdot10=100\,000$ Pa, aproximadamente $1$ atm adicional.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \rho = \frac{m}{V}$$
# 
# $$\displaystyle P = \frac{F}{A}$$
# 
# $$\displaystyle P_{\mathrm{hidrostática}} = \rho \cdot g \cdot h$$
# 
# $$\displaystyle P_{\mathrm{absoluta}} = P_{\mathrm{atm}} + \rho gh$$
# 
# $$\displaystyle \rho _{\mathrm{agua}} = 1000 \mathrm{kg/m^3}$$
# 

# ### Otro ejemplo
# 
# A 10 m bajo el agua (g = 10): P = 1000·10·10 = 100 000 Pa ≈ 1 atm extra.

# ### Ejercicios propuestos
# 1. Densidad de 600 g que ocupan $200 cm^{3}$.
# 2. Presión de 500 N sobre 0,25 $m^{2}$.
# 3. Presión hidrostática a 5 m de profundidad en agua (g $= 10$).
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $3 \mathrm{g/cm^3}$
# 2. 2000 Pa
# 3. 50 000 Pa
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Por qué un cuchillo afilado corta mejor?
# - A) Tiene más masa
# - B) Reduce el área y aumenta la presión
# - C) Aumenta la fuerza
# - D) Reduce la densidad
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. P = F/A: menor área, mayor presión.
# 
# </details>

# ## F5.2 · Principios de Pascal y Arquímedes
# 
# ### Idea intuitiva
# Pascal: si aprietas una bolsa de agua cerrada, la presión llega igual a todos lados; así funciona el gato hidráulico que levanta un auto. Arquímedes: el agua empuja hacia arriba a lo que se sumerge; si el objeto es más liviano que el agua que desplaza, flota.
# 
# ### Desarrollo
# **Principio de Pascal.** La presión aplicada a un fluido encerrado se transmite sin cambio en todas direcciones: en una prensa hidráulica $\dfrac{F_1}{A_1}=\dfrac{F_2}{A_2}$.
# 
# **Principio de Arquímedes.** Un cuerpo sumergido recibe un empuje hacia arriba igual al peso del fluido desalojado:
# 
# $$E=\rho_{\text{fluido}}\,g\,V_{\text{sumergido}} .$$
# 
# Flota si $\rho_{\text{cuerpo}}<\rho_{\text{fluido}}$.
# 
# **Ejemplo resuelto.** Prensa con pistones de $10\ \mathrm{cm^2}$ y $500\ \mathrm{cm^2}$: con $20$ N se obtienen $20\cdot\frac{500}{10}=1000$ N.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Prensa:}\ \frac{F_{1}}{A_{1}} = \frac{F_{2}}{A_{2}}$$
# 
# $$\displaystyle \text{Empuje } E = \rho _{\mathrm{fluido}} \cdot g \cdot V_{\mathrm{sumergido}}$$
# 
# $$\displaystyle \text{Flota si } \rho _{\mathrm{cuerpo}} < \rho _{\mathrm{fluido}}$$
# 

# ### Otro ejemplo
# 
# Prensa con pistones de 10 cm² y 500 cm²: con 20 N se levantan 20·50 = 1000 N.

# ### Ejercicios propuestos
# 1. En una prensa, $A_{2} = 40 \cdot A_{1}$. ¿Qué fuerza levanta 50 N en el pistón chico?
# 2. ¿Flota la madera de $700 \mathrm{kg/m^3}$ en agua?
# 3. Un cuerpo pesa 50 N en el aire y 30 N sumergido. Empuje.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2000 N
# 2. Sí
# 3. 20 N
# 
# </details>
# 
# ### Problema de autoevaluación
# Un cuerpo de 0,002 $m^{3}$ se sumerge totalmente en agua (g $= 10$). ¿Qué empuje recibe?
# - A) 2 N
# - B) 20 N
# - C) 200 N
# - D) 0,2 N
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $E = 1000 \cdot 10 \cdot 0{,}002 = 20 N$.
# 
# </details>

# ## F5.3 · Fluidos en movimiento: continuidad y Bernoulli
# 
# ### Idea intuitiva
# Cuando tapas parte de la salida de una manguera, el agua sale más rápido: el mismo caudal pasa por un hueco más pequeño. Donde el aire o el agua corren más rápido, la presión baja; eso ayuda a que los aviones vuelen.
# 
# ### Desarrollo
# **Ecuación de continuidad.** El caudal se conserva: $Q=Av$ y $A_1v_1=A_2v_2$; si el tubo se estrecha, el fluido acelera.
# 
# **Ecuación de Bernoulli** (fluido ideal):
# 
# $$P+\tfrac12\rho v^2+\rho gh=\text{constante}.$$
# 
# Donde la velocidad es mayor, la presión es menor (sustentación de un ala, atomizador).
# 
# **Ejemplo resuelto.** Una manguera de $4\ \mathrm{cm^2}$ con boquilla de $1\ \mathrm{cm^2}$: $v_2=\frac{A_1}{A_2}v_1=4v_1$, el agua sale cuatro veces más rápido.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle Q = A \cdot v$$
# 
# $$\displaystyle A_{1}v_{1} = A_{2}v_{2}$$
# 
# $$\displaystyle P + \tfrac{1}{2}\rho v^{2} + \rho gh = \text{constante}$$
# 

# ### Otro ejemplo
# 
# Si una manguera de 4 cm² sale por una boquilla de 1 cm², el agua sale 4 veces más rápido.

# ### Ejercicios propuestos
# 1. Caudal de agua a 2 m/s por un tubo de 0,01 $m^{2}$.
# 2. ¿Por qué el aire sobre el ala del avión tiene menor presión?
# 3. Tubo de $6 cm^{2}$ a 1 m/s pasa a $2 cm^{2}$. Nueva velocidad.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 0,02 $\mathrm{m^3/s}$
# 2. Porque se mueve más rápido (Bernoulli)
# 3. 3 m/s
# 
# </details>
# 
# ### Problema de autoevaluación
# Si el área de un tubo se reduce a la mitad, la velocidad del fluido:
# - A) Se reduce a la mitad
# - B) Se duplica
# - C) No cambia
# - D) Se cuadruplica
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $A_{1}v_{1} = A_{2}v_{2}$: mitad de área, doble velocidad.
# 
# </details>

# ## F5.4 · Temperatura, escalas y dilatación
# 
# ### Idea intuitiva
# La temperatura dice qué tan caliente está algo: qué tan rápido se mueven sus partículas. Al calentarse, casi todo se agranda un poco (se dilata); por eso los puentes tienen juntas y una tapa metálica apretada se afloja con agua caliente.
# 
# ### Desarrollo
# **Definiciones.** La **temperatura** mide la agitación promedio de las partículas. Escalas:
# 
# $$K={}^\circ\mathrm C+273,\qquad {}^\circ\mathrm F=1{,}8\,{}^\circ\mathrm C+32 .$$
# 
# La **dilatación lineal** es $\Delta L=\alpha L_0\Delta T$.
# 
# **Ejemplo resuelto.** $37\,^\circ\mathrm C=310$ K $=98{,}6\,^\circ\mathrm F$. Un riel de acero de $10$ m ($\alpha=1{,}2\times10^{-5}\ ^\circ\mathrm C^{-1}$) calentado $30\,^\circ\mathrm C$ se alarga $1{,}2\times10^{-5}\cdot10\cdot30=3{,}6\times10^{-3}$ m $=3{,}6$ mm.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle K = ^\circ C + 273$$
# 
# $$\displaystyle ^\circ F = 1{,}8 \cdot ^\circ C + 32$$
# 
# $$\displaystyle \text{Dilatación lineal:}\ \Delta L = \alpha \cdot L_{0} \cdot \Delta T$$
# 

# ### Otro ejemplo
# 
# $$\displaystyle 37 ^\circ C = 310 K = 98{,}6 ^\circ F$$
# 
# Un riel de acero de 10 m (α = 1,2×10⁻⁵) calentado $30 ^\circ C$ se alarga 3,6 mm.

# ### Ejercicios propuestos
# 1. Convierte 300 K a $^\circ C$.
# 2. Convierte $212 ^\circ F$ a $^\circ C$.
# 3. ¿Por qué se dejan juntas entre losas y rieles?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $27 ^\circ C$
# 2. $100 ^\circ C$
# 3. Para permitir la dilatación
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿A cuántos $^\circ F$ equivalen $25 ^\circ C$?
# - A) $57 ^\circ F$
# - B) $77 ^\circ F$
# - C) $45 ^\circ F$
# - D) 13,9 $^\circ F$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $1{,}8 \cdot 25 + 32 = 77 ^\circ F$.
# 
# </details>

# ## F5.5 · Calor, calor específico y cambios de estado
# 
# ### Idea intuitiva
# El calor es energía que pasa de lo caliente a lo frío, como cuando el café se enfría en tu mano. El agua necesita mucha energía para calentarse, por eso el mar se mantiene fresco en un día de sol. Mientras el hielo se derrite, su temperatura no sube.
# 
# ### Desarrollo
# **Definiciones.** El **calor** es energía que pasa del cuerpo más caliente al más frío hasta el equilibrio térmico.
# 
# $$Q=mc\,\Delta T,\qquad Q=mL\ (\text{cambio de estado}),\qquad c_{\text{agua}}=4186\ \mathrm{J/kg\,^\circ C}.$$
# 
# En un cambio de estado la temperatura **no cambia**: el calor latente rompe enlaces. Transmisión: conducción, convección y radiación. Equilibrio: $Q_{\text{ganado}}=Q_{\text{perdido}}$.
# 
# **Ejemplo resuelto.** Se mezclan $200$ g de agua a $80\,^\circ$C con $300$ g a $20\,^\circ$C: $200(80-T)=300(T-20)\Rightarrow16\,000-200T=300T-6000\Rightarrow T=44\,^\circ$C.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle Q = m \cdot c \cdot \Delta T$$
# 
# $$\displaystyle Q = m \cdot L$$
# 
# $$\displaystyle c_{\mathrm{agua}} = 4186 \mathrm{J/kg} \cdot ^\circ C = 1 \frac{\text{cal}}{g} \cdot ^\circ C$$
# 
# $$\displaystyle \text{Equilibrio:}\ Q_{\mathrm{ganado}} = Q_{\mathrm{perdido}}$$
# 

# ### Otro ejemplo
# 
# Se mezclan 200 g de agua a 80 °C con 300 g a $20 ^\circ C$: 200(80 − T) = 300(T − 20) ⇒ T = 44 °C.

# ### Ejercicios propuestos
# 1. Calorías para calentar 500 g de agua de 20 a $60 ^\circ C$.
# 2. Temperatura final de 1 kg de agua a $10 ^\circ C$ con 1 kg a $50 ^\circ C$.
# 3. ¿Sube la temperatura mientras el hielo se derrite?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 20 000 cal
# 2. $30 ^\circ C$
# 3. No, se mantiene en $0 ^\circ C$
# 
# </details>
# 
# ### Problema de autoevaluación
# El calor del Sol llega a la Tierra por:
# - A) Conducción
# - B) Convección
# - C) Radiación
# - D) Dilatación
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Viaja por el vacío como ondas electromagnéticas.
# 
# </details>

# ## F5.6 · Gases ideales
# 
# ### Idea intuitiva
# Un globo en el refrigerador se encoge y al sol se infla: el gas ocupa más espacio cuando está caliente. Si aprietas una jeringa tapada, el aire de adentro se comprime y su presión sube. Esas relaciones son las leyes de los gases.
# 
# ### Desarrollo
# **Leyes de los gases** (temperatura en kelvin). Boyle: $PV=$ cte. a $T$ constante. Charles: $V/T=$ cte. a $P$ constante. Gay-Lussac: $P/T=$ cte. a $V$ constante. Combinadas:
# 
# $$\frac{P_1V_1}{T_1}=\frac{P_2V_2}{T_2},\qquad PV=nRT,\quad R=8{,}31\ \mathrm{J/(mol\,K)}.$$
# 
# **Ejemplo resuelto.** Un gas a $2$ atm ocupa $10$ L; a temperatura constante y $5$ atm: $V_2=\frac{2\cdot10}{5}=4$ L.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \frac{P_{1}V_{1}}{T_{1}} = \frac{P_{2}V_{2}}{T_{2}}$$
# 
# $$\displaystyle PV = \text{nRT}, R = 8{,}31 \frac{J}{\text{mol}} \cdot K$$
# 

# ### Otro ejemplo
# 
# Un gas a 2 atm ocupa 10 L;
# 
# a temperatura constante y 5 atm ocupa 4 L (Boyle).

# ### Ejercicios propuestos
# 1. Boyle: 3 L a 1 atm se comprimen a 1,5 L. Nueva presión.
# 2. Gay-Lussac: 2 atm a 300 K se calientan a 600 K (V constante).
# 3. ¿Por qué la temperatura debe ir en kelvin?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 2 atm
# 2. 4 atm
# 3. Porque las leyes son proporcionales a la temperatura absoluta
# 
# </details>
# 
# ### Problema de autoevaluación
# Un gas ocupa 6 L a 300 K. A presión constante, ¿qué volumen ocupa a 450 K?
# - A) 4 L
# - B) 9 L
# - C) 6 L
# - D) 12 L
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $V_{2} = 6 \cdot \frac{450}{300} = 9 L$.
# 
# </details>

# ## F5.7 · Primera y segunda ley de la termodinámica
# 
# ### Idea intuitiva
# 1.ª ley: la energía que entra a un motor no desaparece; parte se vuelve movimiento y parte se va como calor. 2.ª ley: el calor siempre va de lo caliente a lo frío por sí solo, y ninguna máquina puede convertir todo el calor en trabajo útil.
# 
# ### Desarrollo
# **Primera ley.** La energía se conserva: el calor recibido por un sistema se reparte entre aumentar su energía interna y realizar trabajo,
# 
# $$\Delta U=Q-W .$$
# 
# **Segunda ley.** El calor fluye espontáneamente de lo caliente a lo frío; ninguna máquina térmica convierte todo el calor en trabajo; la entropía del universo aumenta.
# 
# $$\eta=\frac WQ_h=1-\frac{Q_c}{Q_h},\qquad \eta_{\text{Carnot}}=1-\frac{T_c}{T_h}.$$
# 
# **Ejemplo resuelto.** Un motor recibe $1000$ J, hace $300$ J de trabajo y expulsa $700$ J: $\eta=\frac{300}{1000}=30\%$.
# 
# #### 💬 Conversación de estudio: «Fluidos y calor»
# 
# **Profesor Raúl:** ¿Por qué flota un barco de acero?
# 
# **Alumna Paula:** Por el principio de Arquímedes: el empuje es igual al peso del fluido desalojado.
# 
# **Raúl:** ¿Y cuánto calor necesita 1 kg de agua para subir 10 °C?
# 
# **Paula:** Q = m c ΔT = 1 · 4 186 · 10 ≈ 41,9 kJ.
# 
# **Raúl:** ¿Y qué dice la segunda ley de la termodinámica?
# 
# **Paula:** Que el calor fluye espontáneamente del cuerpo caliente al frío y ninguna máquina convierte todo el calor en trabajo.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \Delta U = Q - W$$
# 
# $$\displaystyle \eta = \frac{W}{Q_{\mathrm{caliente}}} = 1 - \frac{Q_{\mathrm{frío}}}{Q_{\mathrm{caliente}}}$$
# 
# $$\displaystyle \text{Carnot:}\ \eta _{\mathrm{máx}} = 1 - \frac{T_{\mathrm{frío}}}{T_{\mathrm{caliente}}}$$
# 

# ### Otro ejemplo
# 
# Un motor recibe 1000 J, hace 300 J de trabajo y expulsa 700 J: η = 30%.

# ### Ejercicios propuestos
# 1. Un gas recibe 500 J y hace 200 J de trabajo. $\Delta U$.
# 2. Una máquina tiene η = 25% y recibe 800 J. Trabajo útil.
# 3. ¿Puede existir una máquina térmica 100% eficiente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 300 J
# 2. 200 J
# 3. No, lo prohíbe la segunda ley
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál es la eficiencia máxima de una máquina que trabaja entre 500 K y 300 K?
# - A) 40%
# - B) 60%
# - C) 100%
# - D) 30%
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 1 − 300/500 = 0,4.
# 
# </details>

# # Bloque F6

# ## F6.1 · Movimiento armónico simple y péndulo
# 
# ### Idea intuitiva
# Un columpio va y viene alrededor del punto más bajo: eso es una oscilación. Curiosamente, un columpio con cadenas más largas tarda más en ir y volver, sin importar quién se siente. Por eso los relojes de péndulo miden bien el tiempo.
# 
# ### Desarrollo
# **Definición.** El **movimiento armónico simple** (MAS) es un vaivén alrededor de la posición de equilibrio con una fuerza restauradora proporcional a la elongación ($F=-kx$):
# 
# $$x=A\cos\omega t,\qquad T=2\pi\sqrt{\frac mk}\ \text{(resorte)},\qquad T=2\pi\sqrt{\frac Lg}\ \text{(péndulo, ángulos pequeños)},\qquad f=\frac1T .$$
# 
# El período del péndulo depende de $L$ y $g$, no de la masa.
# 
# **Ejemplo resuelto.** Péndulo de $1$ m ($g=9{,}8$): $T=2\pi\sqrt{1/9{,}8}\approx2{,}0$ s.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle x = A \cdot \cos\left(\omega t\right)$$
# 
# $$\displaystyle \text{Resorte:}\ T = 2\pi \sqrt{\frac{m}{k}}$$
# 
# $$\displaystyle \text{Péndulo:}\ T = 2\pi \sqrt{\frac{L}{g}}$$
# 
# $$\displaystyle f = \frac{1}{T}$$
# 

# ### Otro ejemplo
# 
# Un péndulo de 1 m (g = 9,8): T = 2π√(1/9,8) ≈ 2 s.

# ### Ejercicios propuestos
# 1. Período de una masa de 0,5 kg en un resorte de 50 N/m.
# 2. Frecuencia de un péndulo con $T = 0{,}5 s$.
# 3. ¿Depende el período del péndulo de su masa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\frac{2\pi }{10} \approx 0{,}63 s$
# 2. 2 Hz
# 3. No
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la longitud de un péndulo se cuadruplica, su período:
# - A) Se cuadruplica
# - B) Se duplica
# - C) Se reduce a la mitad
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $T \propto \sqrt{L}: \sqrt{4} = 2$.
# 
# </details>

# ## F6.2 · Ondas: tipos y características
# 
# ### Idea intuitiva
# Una ola en el estadio viaja alrededor de las gradas, pero cada persona solo se para y se sienta en su lugar. Así son las ondas: llevan energía de un lugar a otro sin llevar la materia. El sonido y la luz son ondas.
# 
# ### Desarrollo
# **Definición.** Una **onda** transporta energía sin transportar materia. *Mecánicas* (necesitan medio: sonido, olas) y *electromagnéticas* (se propagan en el vacío). *Transversales* (vibran perpendicular a la propagación) y *longitudinales* (paralelo, como el sonido). Elementos: amplitud, longitud de onda $\lambda$, período $T$, frecuencia $f$ y velocidad:
# 
# $$v=\lambda f=\frac\lambda T .$$
# 
# **Ejemplo resuelto.** Una onda en una cuerda con $f=5$ Hz y $\lambda=0{,}8$ m viaja a $v=4$ m/s.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle v = \lambda \cdot f = \frac{\lambda }{T}$$
# 

# ### Otro ejemplo
# 
# Una onda en una cuerda tiene f = 5 Hz y λ = 0,8 m: v = 4 m/s.

# ### Ejercicios propuestos
# 1. Longitud de onda de una onda de 340 m/s y 680 Hz.
# 2. Frecuencia de una onda con período 0,02 s.
# 3. ¿Qué transporta una onda?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 0,5 m
# 2. 50 Hz
# 3. Energía, no materia
# 
# </details>
# 
# ### Problema de autoevaluación
# El sonido es una onda:
# - A) Electromagnética y transversal
# - B) Mecánica y longitudinal
# - C) Mecánica y transversal
# - D) Que viaja en el vacío
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Necesita un medio y vibra en la dirección de propagación.
# 
# </details>

# ## F6.3 · Fenómenos ondulatorios
# 
# ### Idea intuitiva
# Las ondas rebotan (eco), se doblan al cambiar de medio (una cuchara parece quebrada en el agua), rodean obstáculos (oyes a alguien detrás de una esquina) y se suman o se anulan cuando se cruzan (los audífonos que cancelan ruido).
# 
# ### Desarrollo
# **Fenómenos.** *Reflexión* (eco), *refracción* (cambio de dirección al cambiar de medio), *difracción* (rodear obstáculos o pasar por rendijas de tamaño parecido a $\lambda$), *interferencia* (constructiva o destructiva) y **ondas estacionarias** (nodos fijos).
# 
# $$\text{Cuerda fija: }\ \lambda_n=\frac{2L}{n},\qquad f_n=\frac{nv}{2L}\quad(n=1,2,3,\ldots).$$
# 
# **Ejemplo resuelto.** Cuerda de guitarra de $0{,}65$ m con ondas a $260$ m/s: $f_1=\frac{260}{2\cdot0{,}65}=200$ Hz (frecuencia fundamental).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Cuerda fija:}\ \lambda _{n} = \frac{2L}{n}$$
# 
# $$\displaystyle f_{n} = n \cdot \frac{v}{2L}$$
# 

# ### Otro ejemplo
# 
# Una cuerda de guitarra de 0,65 m con ondas a 260 m/s: frecuencia fundamental f₁ = 260/1,3 = 200 Hz.

# ### Ejercicios propuestos
# 1. ¿Qué ocurre cuando dos ondas iguales llegan en oposición de fase?
# 2. Frecuencia fundamental de una cuerda de 1 m con $v = 300$ m/s.
# 3. ¿Qué fenómeno explica que una cuchara parezca quebrada en el agua?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Se anulan (interferencia destructiva)
# 2. 150 Hz
# 3. Refracción
# 
# </details>
# 
# ### Problema de autoevaluación
# Que puedas oír a alguien detrás de una pared abierta se explica por:
# - A) Reflexión
# - B) Difracción
# - C) Polarización
# - D) Absorción
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El sonido rodea obstáculos porque su $\lambda$ es grande.
# 
# </details>

# ## F6.4 · Sonido y efecto Doppler
# 
# ### Idea intuitiva
# El sonido son vibraciones del aire que llegan a tu oído. Un sonido agudo vibra rápido; uno grave, lento. Cuando una ambulancia se acerca, su sirena suena más aguda porque las ondas te llegan más juntas; cuando se aleja, más grave.
# 
# ### Desarrollo
# **Definiciones.** El sonido viaja a unos $340$ m/s en el aire (más rápido en líquidos y sólidos). Cualidades: **intensidad** (nivel $\beta=10\log\frac I{I_0}$ dB), **tono** (frecuencia) y **timbre**. Audición humana: $20$–$20\,000$ Hz. **Efecto Doppler:** si la fuente se acerca, la frecuencia percibida aumenta,
# 
# $$f'=f\,\frac{v\pm v_{\text{obs}}}{v\mp v_{\text{fuente}}},\qquad \text{eco: }d=\frac{vt}{2}.$$
# 
# **Ejemplo resuelto.** Gritas frente a un cerro y el eco vuelve en $2$ s: $d=\frac{340\cdot2}{2}=340$ m.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Eco:}\ d = v \cdot \frac{t}{2}$$
# 
# $$\displaystyle \text{Doppler:}\ f' = f \cdot \frac{v \pm v_{\mathrm{obs}}}{v \mp v_{\mathrm{fuente}}}$$
# 
# $$\displaystyle \beta = 10 \cdot \log\left(\frac{I}{I_{0}}\right) dB$$
# 

# ### Otro ejemplo
# 
# Gritas frente a un cerro y el eco vuelve en 2 s: d = 340·2/2 = 340 m.

# ### Ejercicios propuestos
# 1. Ves un rayo y oyes el trueno 3 s después. Distancia.
# 2. ¿Qué cualidad del sonido depende de la frecuencia?
# 3. ¿Oyen las personas un sonido de 30 000 Hz?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. $\approx 1020 m$
# 2. El tono
# 3. No, es ultrasonido
# 
# </details>
# 
# ### Problema de autoevaluación
# La sirena de una ambulancia suena más aguda cuando se acerca por:
# - A) La reflexión
# - B) El efecto Doppler
# - C) La interferencia
# - D) La difracción
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. La frecuencia percibida aumenta al acercarse la fuente.
# 
# </details>

# ## F6.5 · Luz: naturaleza, reflexión y espejos
# 
# ### Idea intuitiva
# La luz viaja rapidísimo: podría dar 7 vueltas a la Tierra en un segundo. En un espejo, la luz rebota con el mismo ángulo con que llega, como una pelota que rebota en la pared.
# 
# ### Desarrollo
# **Definición.** La luz es una onda electromagnética que viaja a $3\times10^8$ m/s en el vacío (y también se comporta como partículas, los fotones). **Reflexión:** $\theta_i=\theta_r$. Espejo plano: imagen virtual, derecha, del mismo tamaño. Espejos esféricos:
# 
# $$\frac1f=\frac1{d_o}+\frac1{d_i},\qquad f=\frac R2,\qquad M=-\frac{d_i}{d_o}.$$
# 
# **Ejemplo resuelto.** Objeto a $30$ cm de un espejo cóncavo con $f=10$ cm: $\frac1{d_i}=\frac1{10}-\frac1{30}=\frac1{15}\Rightarrow d_i=15$ cm; $M=-\frac{15}{30}=-0{,}5$ (imagen real, invertida y reducida).
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \theta _{i} = \theta ᵣ$$
# 
# $$\displaystyle \text{Espejos:}\ \frac{1}{f} = \frac{1}{d_{o}} + \frac{1}{d_{i}}, f = \frac{R}{2}$$
# 
# $$\displaystyle \text{Aumento:}\ M = - \frac{d_{i}}{d_{o}}$$
# 

# ### Otro ejemplo
# 
# Un objeto a 30 cm de un espejo cóncavo de $f = 10 cm$: 1/dᵢ = 1/10 − 1/30 ⇒ dᵢ = 15 cm (imagen real e invertida, M = −0,5).

# ### Ejercicios propuestos
# 1. ¿Cuánto tarda la luz del Sol $(1{,}5 \times 10^{11} m)$ en llegar a la Tierra?
# 2. Distancia focal de un espejo de radio 40 cm.
# 3. ¿Qué espejo se usa en los retrovisores para ver más campo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 500 s ≈ 8,3 min
# 2. 20 cm
# 3. Convexo
# 
# </details>
# 
# ### Problema de autoevaluación
# Un rayo incide sobre un espejo plano con $35^\circ$ respecto a la normal. ¿Con qué ángulo se refleja?
# - A) $55^\circ$
# - B) $35^\circ$
# - C) $70^\circ$
# - D) $145^\circ$
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Ángulo de incidencia = ángulo de reflexión.
# 
# </details>

# ## F6.6 · Refracción, lentes y el ojo
# 
# ### Idea intuitiva
# La luz cambia de dirección al pasar del aire al agua o al vidrio. Las lentes aprovechan eso para juntar los rayos (lupa) o separarlos. Los lentes de las gafas corrigen dónde se enfoca la imagen dentro de tu ojo.
# 
# ### Desarrollo
# **Ley de Snell.** Al pasar de un medio a otro la luz cambia de velocidad y se desvía:
# 
# $$n=\frac cv,\qquad n_1\operatorname{sen}\theta_1=n_2\operatorname{sen}\theta_2 .$$
# 
# Si pasa a un medio menos denso con ángulo mayor que el crítico hay **reflexión total** (fibra óptica). Lentes: $\frac1f=\frac1{d_o}+\frac1{d_i}$; potencia en dioptrías $=\frac1f$ (con $f$ en m). La miopía se corrige con lentes divergentes; la hipermetropía, con convergentes.
# 
# **Ejemplo resuelto.** En el agua ($n=1{,}33$): $v=\frac{3\times10^8}{1{,}33}\approx2{,}26\times10^8$ m/s.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle n = \frac{c}{v}$$
# 
# $$\displaystyle n_{1} \cdot \operatorname{sen} \theta _{1} = n_{2} \cdot \operatorname{sen} \theta _{2}$$
# 
# $$\displaystyle \text{Lentes:}\ \frac{1}{f} = \frac{1}{d_{o}} + \frac{1}{d_{i}}$$
# 
# $$\displaystyle \text{Potencia } (\text{dioptrías}) = \frac{1}{f} (\text{en } m)$$
# 

# ### Otro ejemplo
# 
# En el agua (n = 1,33) la luz viaja a 3×10⁸/1,33 ≈ 2,26×10⁸ m/s.

# ### Ejercicios propuestos
# 1. Índice de un medio donde la luz va a $2 \times 10^{8}$ m/s.
# 2. ¿Qué lente corrige la miopía?
# 3. Objeto a 20 cm de una lente convergente de $f = 10 cm$. Distancia de la imagen.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1,5
# 2. Divergente
# 3. 20 cm
# 
# </details>
# 
# ### Problema de autoevaluación
# Una lente tiene $f = 0{,}5 m$. ¿Cuál es su potencia?
# - A) 0,5 D
# - B) 2 D
# - C) 5 D
# - D) −2 D
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. P = 1/0,5 $= 2$ dioptrías.
# 
# </details>

# ## F6.7 · Espectro electromagnético y color
# 
# ### Idea intuitiva
# La luz visible es solo una pequeña parte de una gran familia: ondas de radio, microondas, infrarrojo, luz, ultravioleta, rayos X y gamma. Todas son lo mismo, pero con distinta energía. Una manzana se ve roja porque refleja la luz roja y absorbe los demás colores.
# 
# ### Desarrollo
# **Espectro electromagnético** (de menor a mayor frecuencia): ondas de radio, microondas, infrarrojo, luz visible (rojo a violeta), ultravioleta, rayos X y rayos gamma. Todas viajan a $c$ en el vacío:
# 
# $$c=\lambda f,\qquad E_{\text{fotón}}=hf .$$
# 
# Un prisma descompone la luz blanca (dispersión). Un objeto se ve de un color porque refleja esa luz y absorbe las demás.
# 
# **Ejemplo resuelto.** Una emisora FM de $100$ MHz tiene $\lambda=\frac{3\times10^8}{10^8}=3$ m.
# 
# #### 💬 Conversación de estudio: «Ondas y luz»
# 
# **Estudiante Lucas:** Un péndulo oscila con periodo T. ¿De qué depende?
# 
# **Profesora Elisa:** De la longitud y de g, no de la masa: T = 2π√(L/g).
# 
# **Lucas:** ¿Y el efecto Doppler?
# 
# **Elisa:** Un sonido se oye más agudo si la fuente se acerca y más grave si se aleja. Y la luz, al pasar de un medio a otro, se refracta.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle c = \lambda \cdot f$$
# 
# $$\displaystyle E_{\mathrm{fotón}} = h \cdot f$$
# 

# ### Otro ejemplo
# 
# La radio FM de 100 MHz tiene λ = 3×10⁸/10⁸ = 3 m.

# ### Ejercicios propuestos
# 1. Ordena de menor a mayor energía: UV, radio, visible.
# 2. ¿Por qué una hoja se ve verde?
# 3. Longitud de onda de un microondas de 2,4 GHz.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Radio < visible $< UV$
# 2. Refleja el verde y absorbe los demás colores
# 3. 0,125 m
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál de estas radiaciones tiene mayor frecuencia?
# - A) Radio
# - B) Infrarrojo
# - C) Luz visible
# - D) Rayos X
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Los rayos X están por encima del ultravioleta.
# 
# </details>

# # Bloque F7

# ## F7.1 · Carga eléctrica y ley de Coulomb
# 
# ### Idea intuitiva
# Si frotas un globo en tu cabello, el globo se carga y atrae papelitos o levanta tu pelo. Hay cargas positivas y negativas: las iguales se rechazan y las distintas se atraen, como los imanes. Cuanto más cerca, más fuerte.
# 
# ### Desarrollo
# **Definición.** La **carga eléctrica** puede ser positiva o negativa: cargas iguales se repelen y opuestas se atraen. Se mide en coulombs (C); la carga del electrón es $-e=-1{,}6\times10^{-19}$ C. La carga se conserva. Un cuerpo se carga por frotamiento, contacto o inducción.
# 
# **Ley de Coulomb.**
# 
# $$F=k\frac{|q_1q_2|}{r^2},\qquad k=9\times10^9\ \mathrm{N\,m^2/C^2}.$$
# 
# **Ejemplo resuelto.** $q_1=2\ \mu$C y $q_2=3\ \mu$C a $0{,}3$ m: $F=9\times10^9\cdot\frac{6\times10^{-12}}{0{,}09}=0{,}6$ N.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle F = k \cdot \frac{|q_{1}q_{2}|}{r^{2}}$$
# 
# $$\displaystyle k = 9 \times 10^{9} N \cdot \frac{m^{2}}{C^{2}}$$
# 
# $$\displaystyle e = 1{,}6 \times 10^{-19} C$$
# 

# ### Otro ejemplo
# 
# Dos cargas de 2 µC y 3 µC a 0,3 m: F = 9×10⁹·6×10⁻¹²/0,09 = 0,6 N.

# ### Ejercicios propuestos
# 1. ¿Cuántos electrones forman −1 C?
# 2. Fuerza entre dos cargas de 1 µC a 1 m.
# 3. Una barra frotada atrae papelitos. ¿Por qué?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 6,25 $\times 10^{18}$
# 2. $9 \times 10^{-3} N$
# 3. Por inducción: polariza el papel
# 
# </details>
# 
# ### Problema de autoevaluación
# Si la distancia entre dos cargas se duplica, la fuerza eléctrica:
# - A) Se duplica
# - B) Se reduce a la mitad
# - C) Se reduce a la cuarta parte
# - D) No cambia
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. $F \propto \frac{1}{r^{2}}$.
# 
# </details>

# ## F7.2 · Campo eléctrico y potencial
# 
# ### Idea intuitiva
# El campo eléctrico es como una zona de influencia alrededor de una carga: cualquier otra carga que entre siente la fuerza. El voltaje es como la diferencia de altura en un tobogán: empuja a las cargas a moverse de un lugar a otro.
# 
# ### Desarrollo
# **Definiciones.** El **campo eléctrico** es la fuerza por unidad de carga en cada punto: $\vec E=\dfrac{\vec F}{q}$; sus líneas salen de las cargas positivas y entran en las negativas. El **potencial eléctrico** es la energía por unidad de carga (voltios); la diferencia de potencial impulsa la corriente.
# 
# $$E=\frac{kQ}{r^2},\qquad V=\frac{kQ}{r},\qquad W=q\,\Delta V,\qquad \text{campo uniforme: }\Delta V=Ed .$$
# 
# **Ejemplo resuelto.** Entre dos placas separadas $2$ cm con $100$ V: $E=\frac{100}{0{,}02}=5000$ V/m.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle E = \frac{F}{q} = \frac{kQ}{r^{2}}$$
# 
# $$\displaystyle V = \frac{kQ}{r}$$
# 
# $$\displaystyle W = q \cdot \Delta V$$
# 
# $$\displaystyle \text{Campo uniforme:}\ \Delta V = E \cdot d$$
# 

# ### Otro ejemplo
# 
# Entre dos placas separadas 2 cm con 100 V: E = 100/0,02 = 5000 V/m.

# ### Ejercicios propuestos
# 1. Campo que produce 4 µC a 2 m.
# 2. Fuerza sobre 3 µC en un campo de 2000 N/C.
# 3. ¿Hacia dónde apuntan las líneas de campo de una carga negativa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 9000 N/C
# 2. $6 \times 10^{-3} N$
# 3. Hacia la carga
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuánta energía gana una carga de 2 C al atravesar 12 V?
# - A) 6 J
# - B) 24 J
# - C) 14 J
# - D) 0,17 J
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $W = q\Delta V = 2 \cdot 12 = 24 J$.
# 
# </details>

# ## F7.3 · Corriente, resistencia y ley de Ohm
# 
# ### Idea intuitiva
# La corriente eléctrica es como agua corriendo por una tubería: el voltaje es la presión que la empuja, la corriente es cuánta agua pasa y la resistencia es qué tan estrecha es la tubería. Ley de Ohm: más presión, más agua; tubo más estrecho, menos agua.
# 
# ### Desarrollo
# **Definiciones.** La **corriente** $I=\dfrac qt$ (amperios) es la carga que pasa por segundo. La **resistencia** depende del material, la longitud y el área: $R=\rho\dfrac LA$. **Ley de Ohm:**
# 
# $$V=IR .$$
# 
# **Ejemplo resuelto.** Un foco conectado a $120$ V consume $0{,}5$ A: $R=\frac{120}{0{,}5}=240\ \Omega$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle I = \frac{q}{t}$$
# 
# $$\displaystyle V = I \cdot R$$
# 
# $$\displaystyle R = \rho \cdot \frac{L}{A}$$
# 

# ### Otro ejemplo
# 
# Un foco conectado a 120 V consume 0,5 A: R = 240 Ω.

# ### Ejercicios propuestos
# 1. Corriente en 60 Ω conectada a 12 V.
# 2. Voltaje para que pasen 2 A por 110 Ω.
# 3. Si un cable duplica su longitud, ¿qué pasa con su resistencia?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 0,2 A
# 2. 220 V
# 3. Se duplica
# 
# </details>
# 
# ### Problema de autoevaluación
# Por un cable pasan 30 C en 10 s. ¿Cuál es la corriente?
# - A) 3 A
# - B) 300 A
# - C) 0,33 A
# - D) 40 A
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. I = 30/10 $= 3 A$.
# 
# </details>

# ## F7.4 · Circuitos en serie y en paralelo
# 
# ### Idea intuitiva
# En serie, los focos están en fila: si se quema uno, se apagan todos, como las luces navideñas viejas. En paralelo, cada foco tiene su propio camino: si uno se quema, los demás siguen encendidos, como en tu casa.
# 
# ### Desarrollo
# **Serie.** La corriente es la misma en todos los elementos y los voltajes se suman; si uno se daña, se apaga todo. **Paralelo.** El voltaje es el mismo y las corrientes se suman (instalación de una casa).
# 
# $$R_{\text{serie}}=R_1+R_2+\cdots,\qquad \frac1{R_{\text{par}}}=\frac1{R_1}+\frac1{R_2}+\cdots,\qquad R_{\text{par}}=\frac{R_1R_2}{R_1+R_2}\ (\text{dos}).$$
# 
# **Leyes de Kirchhoff.** La suma de corrientes en un nodo es cero; la suma de voltajes en una malla es cero.
# 
# **Ejemplo resuelto.** $4\ \Omega$ y $12\ \Omega$: en serie $16\ \Omega$; en paralelo $\frac{48}{16}=3\ \Omega$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \text{Serie:}\ R = R_{1} + R_{2} + ...$$
# 
# $$\displaystyle \text{Paralelo:}\ \frac{1}{R} = \frac{1}{R_{1}} + \frac{1}{R_{2}} + ...$$
# 
# $$\displaystyle \text{Dos en paralelo:}\ R = \frac{R_{1}R_{2}}{R_{1} + R_{2}}$$
# 

# ### Otro ejemplo
# 
# Resistencias de 4 Ω y 12 Ω: en serie 16 Ω;
# 
# en paralelo 48/16 $= 3$ Ω.

# ### Ejercicios propuestos
# 1. Resistencia equivalente de 10 Ω y 15 Ω en paralelo.
# 2. Dos resistencias de 5 Ω en serie con 20 V. Corriente.
# 3. ¿Cómo están conectados los aparatos de una casa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 6 Ω
# 2. 2 A
# 3. En paralelo
# 
# </details>
# 
# ### Problema de autoevaluación
# Tres resistencias de 6 Ω en paralelo equivalen a:
# - A) 18 Ω
# - B) 2 Ω
# - C) 6 Ω
# - D) 3 Ω
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. 1/R = 3/6 ⇒ $R = 2$ Ω.
# 
# </details>

# ## F7.5 · Potencia eléctrica, efecto Joule y consumo
# 
# ### Idea intuitiva
# La potencia eléctrica dice qué tan rápido un aparato usa energía. Una ducha eléctrica gasta muchísimo más que un cargador de celular. La planilla de luz cobra por kilovatio-hora: usar 1000 W durante una hora.
# 
# ### Desarrollo
# **Definiciones.** La **potencia eléctrica** es la energía consumida por segundo; el **efecto Joule** es el calentamiento de un conductor por la corriente (planchas, fusibles).
# 
# $$P=VI=I^2R=\frac{V^2}R,\qquad E=Pt,\qquad 1\ \mathrm{kWh}=3{,}6\times10^6\ \mathrm J .$$
# 
# **Ejemplo resuelto.** Una ducha de $4000$ W usada $30$ min al día por $30$ días: $4\cdot0{,}5\cdot30=60$ kWh. A $\$0{,}10$/kWh cuesta $\$6$.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle P = V \cdot I = I^{2}R = \frac{V^{2}}{R}$$
# 
# $$\displaystyle E = P \cdot t$$
# 
# $$\displaystyle 1 \text{kWh } = 3{,}6 \times 10^{6} J$$
# 

# ### Otro ejemplo
# 
# Una ducha de 4000 W usada 30 min al día por 30 días: 4 kW·0,5 h·30 = 60 kWh.
# 
# A \$0,10/kWh cuesta \$6.

# ### Ejercicios propuestos
# 1. Potencia de una resistencia de 10 Ω con 2 A.
# 2. Energía en kWh de un televisor de 150 W encendido 4 h.
# 3. Calor producido por 100 W durante 1 min.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 40 W
# 2. 0,6 kWh
# 3. 6000 J
# 
# </details>
# 
# ### Problema de autoevaluación
# Un foco de 60 W se conecta a 120 V. ¿Qué corriente consume?
# - A) 0,5 A
# - B) 2 A
# - C) 7200 A
# - D) 60 A
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. I = P/V = 60/120 $= 0{,}5 A$.
# 
# </details>

# ## F7.6 · Magnetismo y campo magnético
# 
# ### Idea intuitiva
# Un imán tiene dos polos que no se pueden separar: si partes un imán, obtienes dos imanes pequeños. La Tierra es un imán gigante y por eso la brújula apunta al norte. Una corriente eléctrica también crea un campo magnético.
# 
# ### Desarrollo
# **Definiciones.** Los imanes tienen polos norte y sur (polos iguales se repelen; no existen polos aislados). Oersted descubrió que una corriente produce un campo magnético. Una carga en movimiento dentro de un campo $B$ recibe la **fuerza de Lorentz**, perpendicular a su velocidad; así funcionan los motores.
# 
# $$F=qvB\operatorname{sen}\theta,\qquad F=BIL\operatorname{sen}\theta\ (\text{cable}),\qquad B=\frac{\mu_0I}{2\pi r}\ (\text{cable recto}).$$
# 
# **Ejemplo resuelto.** Cable de $0{,}5$ m con $4$ A en un campo de $0{,}2$ T perpendicular: $F=0{,}2\cdot4\cdot0{,}5=0{,}4$ N.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle F = q \cdot v \cdot B \cdot \operatorname{sen} \theta$$
# 
# $$\displaystyle \text{Sobre un cable:}\ F = B \cdot I \cdot L \cdot \operatorname{sen} \theta$$
# 
# $$\displaystyle \text{Cable recto:}\ B = \frac{µ_{0}I}{2\pi r}$$
# 

# ### Otro ejemplo
# 
# Un cable de 0,5 m con 4 A en un campo de 0,2 T perpendicular: F = 0,2·4·0,5 = 0,4 N.

# ### Ejercicios propuestos
# 1. ¿Qué descubrió Oersted?
# 2. Fuerza sobre 2 m de cable con 3 A en 0,1 T (perpendicular).
# 3. ¿Hacia dónde apunta el norte de una brújula?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que la corriente eléctrica produce un campo magnético
# 2. 0,6 N
# 3. Hacia el polo sur magnético de la Tierra (norte geográfico)
# 
# </details>
# 
# ### Problema de autoevaluación
# Si partes un imán por la mitad obtienes:
# - A) Un polo norte y un polo sur separados
# - B) Dos imanes, cada uno con norte y sur
# - C) Dos trozos sin magnetismo
# - D) Solo polos norte
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. No existen monopolos magnéticos.
# 
# </details>

# ## F7.7 · Inducción electromagnética: Faraday y Lenz
# 
# ### Idea intuitiva
# Si mueves un imán dentro de una bobina de cable, aparece una corriente eléctrica. Así funcionan las centrales hidroeléctricas: el agua hace girar imanes y se genera la luz que llega a tu casa. Los transformadores suben o bajan el voltaje.
# 
# ### Desarrollo
# **Ley de Faraday.** Un flujo magnético variable induce una fem; **Lenz:** la corriente inducida se opone al cambio que la produce:
# 
# $$\varepsilon=-N\frac{\Delta\Phi}{\Delta t},\qquad \Phi=BA\cos\theta,\qquad \frac{V_1}{V_2}=\frac{N_1}{N_2}\ (\text{transformador}).$$
# 
# Aplicaciones: generadores, transformadores, cocinas de inducción, cargadores inalámbricos.
# 
# **Ejemplo resuelto.** Un transformador de $1000$ a $50$ vueltas reduce $220$ V a $220\cdot\frac{50}{1000}=11$ V.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \varepsilon = - N \cdot \frac{\Delta \Phi }{\Delta t}$$
# 
# $$\displaystyle \Phi = B \cdot A \cdot \cos \theta$$
# 
# $$\displaystyle \text{Transformador:}\ \frac{V_{1}}{V_{2}} = \frac{N_{1}}{N_{2}}$$
# 

# ### Otro ejemplo
# 
# Un transformador de 1000 a 50 vueltas reduce 220 V a 11 V.

# ### Ejercicios propuestos
# 1. fem inducida si el flujo de una espira cambia 0,6 Wb en 0,2 s.
# 2. ¿Funciona un transformador con corriente continua?
# 3. ¿Qué transforma un generador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 3 V
# 2. No, necesita corriente variable (alterna)
# 3. Energía mecánica en eléctrica
# 
# </details>
# 
# ### Problema de autoevaluación
# Un transformador tiene 200 vueltas en el primario y 800 en el secundario. Si entran 110 V, salen:
# - A) 27,5 V
# - B) 440 V
# - C) 110 V
# - D) 880 V
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. $V_{2} = 110 \cdot \frac{800}{200} = 440 V$.
# 
# </details>

# ## F7.8 · Ondas electromagnéticas y ecuaciones de Maxwell
# 
# ### Idea intuitiva
# Maxwell descubrió que la electricidad y el magnetismo son dos caras de lo mismo, y que juntos viajan como ondas a la velocidad de la luz. Gracias a eso tenemos radio, televisión, wifi y celulares.
# 
# ### Desarrollo
# **Idea.** Maxwell unificó electricidad y magnetismo en cuatro ecuaciones y predijo que campos eléctrico y magnético variables se generan mutuamente y se propagan como onda a la velocidad
# 
# $$c=\frac1{\sqrt{\mu_0\varepsilon_0}}\approx3\times10^8\ \mathrm{m/s},\qquad c=\lambda f .$$
# 
# Así se entendió que la luz es una onda electromagnética, y surgieron la radio, la televisión, el wifi y la telefonía móvil.
# 
# **Ejemplo resuelto.** Una red wifi de $5$ GHz tiene $\lambda=\frac{3\times10^8}{5\times10^9}=0{,}06$ m $=6$ cm.
# 
# #### 💬 Conversación de estudio: «Electricidad»
# 
# **Técnico Ramiro:** Una resistencia de 10 Ω se conecta a 12 V. ¿Qué corriente circula?
# 
# **Aprendiz Luis:** Ley de Ohm: I = V/R = 1,2 A.
# 
# **Ramiro:** ¿Y la potencia?
# 
# **Luis:** P = V·I = 14,4 W; en una hora son 14,4 Wh.
# 
# **Ramiro:** Si conecto dos resistencias iguales en serie, ¿qué pasa con la corriente?
# 
# **Luis:** Es la misma en ambas y la resistencia total se suma. En paralelo, el voltaje es el mismo y la corriente se reparte.
# 
# **Ramiro:** ¿Y cómo se genera electricidad en una central?
# 
# **Luis:** Por inducción: al mover un imán cerca de una bobina, Faraday, aparece una corriente.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle c = \frac{1}{\sqrt{µ_{0}\varepsilon _{0}}} \approx 3 \times 10^{8} \mathrm{m/s}$$
# 
# $$\displaystyle c = \lambda f$$
# 

# ### Otro ejemplo
# 
# Una red wifi de 5 GHz emite ondas de λ = 3×10⁸/5×10⁹ = 6 cm.

# ### Ejercicios propuestos
# 1. ¿Qué campos forman una onda electromagnética?
# 2. ¿Necesitan medio las ondas electromagnéticas?
# 3. Frecuencia de una onda de 300 m.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un campo eléctrico y uno magnético perpendiculares
# 2. No
# 3. 1 MHz
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Quién predijo teóricamente la existencia de las ondas electromagnéticas?
# - A) Newton
# - B) Maxwell
# - C) Galileo
# - D) Kepler
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Hertz luego las produjo experimentalmente.
# 
# </details>

# # Bloque F8

# ## F8.1 · Relatividad especial
# 
# ### Idea intuitiva
# Einstein descubrió que el tiempo no es igual para todos: para alguien que viaja casi a la velocidad de la luz, el tiempo pasa más lento. También que la masa es energía muy concentrada: un poquito de masa equivale a muchísima energía (E $= mc^{2}$).
# 
# ### Desarrollo
# **Postulados de Einstein.** Las leyes físicas son iguales para todos los observadores en movimiento uniforme, y la velocidad de la luz en el vacío es la misma para todos. Consecuencias: dilatación del tiempo, contracción de longitudes y equivalencia masa–energía:
# 
# $$E=mc^2,\qquad \gamma=\frac1{\sqrt{1-v^2/c^2}},\qquad \Delta t=\gamma\,\Delta t_0 .$$
# 
# **Ejemplo resuelto.** Si $1$ g de masa se convierte totalmente en energía: $E=0{,}001\cdot(3\times10^8)^2=9\times10^{13}$ J.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle E = mc^{2}$$
# 
# $$\displaystyle \gamma = \frac{1}{\sqrt{1 - \frac{v^{2}}{c^{2}}}}$$
# 
# $$\displaystyle \Delta t = \gamma \cdot \Delta t_{0}$$
# 

# ### Otro ejemplo
# 
# 1 g de masa convertido totalmente en energía: E = 0,001·(3×10⁸)² = 9×10¹³ J.

# ### Ejercicios propuestos
# 1. Energía equivalente a 2 kg de masa.
# 2. ¿Puede un objeto con masa alcanzar la velocidad de la luz?
# 3. ¿Qué le pasa al tiempo de un viajero muy rápido según un observador en reposo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 1,8 $\times 10^{17} J$
# 2. No
# 3. Transcurre más lento (dilatación)
# 
# </details>
# 
# ### Problema de autoevaluación
# Según la relatividad especial, ¿qué es igual para todos los observadores?
# - A) El tiempo
# - B) La longitud
# - C) La velocidad de la luz en el vacío
# - D) La masa
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es el segundo postulado de Einstein.
# 
# </details>

# ## F8.2 · Física cuántica y efecto fotoeléctrico
# 
# ### Idea intuitiva
# La luz llega en paquetes diminutos de energía llamados fotones. Para arrancar electrones de un metal no importa cuánta luz haya, sino qué tan energético es cada paquete, como necesitar una moneda de cierto valor para que funcione una máquina: muchas monedas pequeñas no sirven.
# 
# ### Desarrollo
# **Ideas.** Planck propuso que la energía se emite en cuantos. Einstein explicó el **efecto fotoeléctrico**: la luz arranca electrones de un metal solo si su frecuencia supera un mínimo, sin importar la intensidad, porque está formada por fotones. De Broglie: la materia también se comporta como onda.
# 
# $$\begin{gathered}E=hf,\qquad h=6{,}63\times10^{-34}\ \mathrm{J\,s},\qquad E_{c,\max}=hf-\phi \\ \lambda=\frac hp .\end{gathered}$$
# 
# **Ejemplo resuelto.** Un fotón de luz verde ($f\approx5{,}5\times10^{14}$ Hz): $E=6{,}63\times10^{-34}\cdot5{,}5\times10^{14}\approx3{,}6\times10^{-19}$ J.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle E = h \cdot f$$
# 
# $$\displaystyle h = 6{,}63 \times 10^{-34} J \cdot s$$
# 
# $$\displaystyle Ec_{\mathrm{máx}} = h \cdot f - \varphi$$
# 
# $$\displaystyle \lambda = \frac{h}{p}$$
# 

# ### Otro ejemplo
# 
# Un fotón de luz verde (f ≈ 5,5×10¹⁴ Hz) tiene E ≈ 3,6×10⁻¹⁹ J.

# ### Ejercicios propuestos
# 1. Energía de un fotón de $10^{15} Hz$.
# 2. ¿Quién recibió el Nobel por explicar el efecto fotoeléctrico?
# 3. Si un fotón tiene 5 eV y $\varphi = 2 eV$, Ec máxima del electrón.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 6,63 $\times 10^{-19} J$
# 2. Albert Einstein (1921)
# 3. 3 eV
# 
# </details>
# 
# ### Problema de autoevaluación
# En el efecto fotoeléctrico, ¿qué determina si se arrancan electrones?
# - A) La intensidad de la luz
# - B) La frecuencia de la luz
# - C) El tamaño del metal
# - D) La temperatura del aire
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cada fotón necesita energía hf mayor que la función trabajo.
# 
# </details>

# ## F8.3 · El átomo y sus modelos
# 
# ### Idea intuitiva
# El átomo es como un sistema solar en miniatura: un núcleo pequeñísimo con protones y neutrones, y electrones alrededor. Si el átomo fuera un estadio, el núcleo sería una canica en el centro. Los modelos fueron cambiando a medida que se descubrían cosas nuevas.
# 
# ### Desarrollo
# **Modelos del átomo.** Dalton: esfera indivisible. Thomson: «budín con pasas» (descubrió el electrón). Rutherford: núcleo pequeño y denso. Bohr: órbitas de energía definida; al saltar, el electrón emite o absorbe fotones. Modelo cuántico actual: orbitales de probabilidad.
# 
# $$A=Z+N,\qquad E_{\text{fotón}}=E_{\text{inicial}}-E_{\text{final}} .$$
# 
# $Z$ es el número atómico (protones), $A$ el número másico; **isótopos** tienen el mismo $Z$ y distinto $A$.
# 
# **Ejemplo resuelto.** El carbono-14: $Z=6$, $A=14$, así $N=8$ neutrones; $6$ protones y $6$ electrones si es neutro.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle A = Z + N$$
# 
# $$\displaystyle E_{\mathrm{fotón}} = E_{\mathrm{inicial}} - E_{\mathrm{final}}$$
# 

# ### Otro ejemplo
# 
# El carbono-14 tiene Z = 6 y A = 14: 6 protones, 8 neutrones y 6 electrones (neutro).

# ### Ejercicios propuestos
# 1. Neutrones del uranio-238 (Z $= 92$).
# 2. ¿Qué son los isótopos?
# 3. ¿Qué partícula descubrió Thomson?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 146
# 2. Átomos del mismo elemento con distinto número de neutrones
# 3. El electrón
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué experimento demostró que el átomo tiene un núcleo pequeño y denso?
# - A) Thomson con rayos catódicos
# - B) Rutherford con láminas de oro
# - C) Millikan con gotas de aceite
# - D) Dalton con gases
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Las partículas alfa rebotaban en pocos casos.
# 
# </details>

# ## F8.4 · Radiactividad, fisión y fusión
# 
# ### Idea intuitiva
# Algunos núcleos son inestables y sueltan partículas o energía: eso es la radiactividad. La vida media es el tiempo en que se desintegra la mitad, como una barra de chocolate que cada día pierde la mitad de lo que queda. El Sol brilla por la fusión de núcleos pequeños.
# 
# ### Desarrollo
# **Definición.** Los núcleos inestables emiten radiación: **alfa** (núcleos de helio, poco penetrante), **beta** (electrones) y **gamma** (ondas de alta energía, muy penetrante). La **vida media** $T$ es el tiempo en que se desintegra la mitad de la muestra:
# 
# $$N=N_0\left(\tfrac12\right)^{t/T}.$$
# 
# **Fisión:** un núcleo pesado se divide (centrales nucleares, unos $200$ MeV por núcleo de U-235). **Fusión:** núcleos ligeros se unen (el Sol).
# 
# **Ejemplo resuelto.** El carbono-14 tiene $T=5730$ años: tras $11\,460$ años (dos vidas medias) queda $\frac14$ de la muestra; se usa para datar fósiles.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle N = N_{0} \cdot \left(\frac{1}{2}\right)^{\frac{t}{T}}$$
# $$\displaystyle \alpha = ^{4}He$$
# - Fisión del U-235 libera unos 200 MeV
# 

# ### Otro ejemplo
# 
# El carbono-14 tiene vida media de 5730 años: tras 11 460 años queda 1/4 de la muestra (datación de fósiles).

# ### Ejercicios propuestos
# 1. De 64 g con vida media de 2 días, ¿cuánto queda en 6 días?
# 2. ¿Qué proceso ocurre en el Sol?
# 3. ¿Qué es una partícula alfa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 8 g
# 2. Fusión nuclear
# 3. Un núcleo de helio (2 protones y 2 neutrones)
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué radiación es la más penetrante?
# - A) Alfa
# - B) Beta
# - C) Gamma
# - D) Todas igual
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Los rayos gamma requieren plomo o concreto grueso para detenerse.
# 
# </details>

# ## F8.5 · Energía, sostenibilidad y matriz energética
# 
# ### Idea intuitiva
# Energías renovables son las que no se acaban: sol, viento, agua de los ríos. Las no renovables se agotan: petróleo, gas, carbón. Ecuador saca la mayor parte de su luz del agua de los ríos, por eso las sequías provocan apagones. Ahorrar energía también cuida el planeta.
# 
# ### Desarrollo
# **Fuentes.** *Renovables:* solar, eólica, hidroeléctrica, geotérmica, biomasa, mareomotriz. *No renovables:* petróleo, gas natural, carbón y nuclear. Ecuador genera la mayor parte de su electricidad en centrales hidroeléctricas (Coca Codo Sinclair, Paute, Sopladora), lo que lo hace vulnerable a las sequías.
# 
# $$\eta=\frac{E_{\text{útil}}}{E_{\text{total}}},\qquad \text{Ahorro}=\text{potencia}\times\text{horas}\times\text{días}.$$
# 
# **Ejemplo resuelto.** Cambiar $10$ focos de $60$ W por LED de $9$ W, encendidos $5$ h al día: $10\cdot51\cdot5=2550$ Wh $=2{,}55$ kWh diarios.
# 
# #### 💬 Conversación de estudio: «Física moderna»
# 
# **Profesora Verónica:** ¿Qué postula la relatividad especial?
# 
# **Estudiante Marcos:** Que las leyes de la física son iguales para todos los observadores inerciales y que la velocidad de la luz es constante. De ahí sale E = mc².
# 
# **Verónica:** ¿Y el efecto fotoeléctrico?
# 
# **Marcos:** Einstein explicó que la luz llega en paquetes, los fotones, con energía E = hf. Si la energía del fotón supera la función de trabajo, salen electrones.
# 
# **Verónica:** ¿Cómo se obtiene energía de un núcleo?
# 
# **Marcos:** Por fisión, rompiendo uno pesado como el uranio, o por fusión, uniendo núcleos ligeros como los del hidrógeno, que es lo que hace el Sol.
# 
# ### Resultados y fórmulas
# 
# $$\displaystyle \eta = \frac{E_{\mathrm{útil}}}{E_{\mathrm{total}}}$$
# 
# $$\displaystyle \text{Ahorro } = \text{potencia } \times \text{horas } \times \text{días}$$
# 

# ### Otro ejemplo
# 
# Cambiar 10 focos de 60 W por LED de 9 W, encendidos 5 h diarias, ahorra 10·51·5 = 2550 Wh = 2,55 kWh por día.

# ### Ejercicios propuestos
# 1. Clasifica: gas natural, viento, biomasa.
# 2. ¿Por qué una sequía afecta la electricidad en Ecuador?
# 3. Energía ahorrada al apagar un aparato de 200 W 3 h diarias por 30 días.
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No renovable, renovable, renovable
# 2. Porque depende mucho de las hidroeléctricas
# 3. 18 kWh
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué fuente aporta la mayor parte de la electricidad de Ecuador?
# - A) Solar
# - B) Eólica
# - C) Hidroeléctrica
# - D) Nuclear
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Centrales como Coca Codo Sinclair y Paute.
# 
# </details>
