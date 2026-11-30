#!/usr/bin/env python
# coding: utf-8

# # Finanzas
# 
# Valor del dinero en el tiempo, préstamos, bonos, VAN y TIR, riesgo y CAPM, WACC, capital de trabajo, valoración de empresas, derivados y finanzas corporativas.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **FI1**: 1. Valor del dinero en el tiempo; 2. Anualidades y préstamos (amortización); 3. Valoración de bonos y tasas de interés
# - **FI2**: 1. VAN, TIR y periodo de recuperación; 2. Riesgo, rendimiento y CAPM; 3. Costo de capital (WACC) y estructura de financiamiento
# - **FI3**: 1. Capital de trabajo y gestión de la liquidez; 2. Valoración de empresas: flujos descontados; 3. Opciones y derivados (introducción); 4. Finanzas corporativas senior: política financiera y riesgos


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


# # Bloque FI1

# ## FI1.1 · Valor del dinero en el tiempo
# 
# ### Idea intuitiva
# Un dólar hoy vale más que un dólar mañana, porque hoy lo puedes invertir y ganar interés. Por eso comparamos dinero siempre en la misma fecha.
# 
# ### Desarrollo
# **Interés simple y compuesto.**
# 
# $$I=C\,i\,n,\qquad VF=VP\,(1+i)^n,\qquad VP=\frac{VF}{(1+i)^n}.$$
# 
# En el interés compuesto los intereses ganan intereses. **Tasa efectiva** con $m$ capitalizaciones al año: $TEA=\left(1+\dfrac jm\right)^m-1$. **Regla del 72:** años para duplicar $\approx\dfrac{72}{\text{tasa}\,\%}$. **Tasa real:** $\dfrac{1+\text{nominal}}{1+\text{inflación}}-1$.
# 
# **Ejemplo resuelto.** $\$1000$ al $8\%$ por $10$ años: compuesto $1000\cdot1{,}08^{10}=\$2158{,}92$; simple $1000(1+0{,}8)=\$1800$. El VP de $\$5000$ dentro de $5$ años al $6\%$ es $\dfrac{5000}{1{,}06^5}=\$3736{,}29$. Un $12\%$ nominal capitalizado mensualmente equivale a $TEA=\left(1+0{,}01\right)^{12}-1=12{,}683\%$. Duplicar al $8\%$: regla $9$ años; exacto $\dfrac{\ln2}{\ln1{,}08}=9{,}01$.
# 
# ### Conceptos clave
# 
# - $VF = VP\left(1 + i\right)^{n}$
# - $VP = \frac{VF}{\left(1 + i\right)^{n}}$
# - TEA $= \left(1 + \frac{j}{m}\right)^{m} - 1$
# - regla del 72
# 


VP, i, n = 1000, 0.08, 10
VF = VP*(1+i)**n
print("VF compuesto:", round(VF,2), " VF simple:", VP*(1+i*n))
print("VP de 5000 dentro de 5 años al 6 %:", round(5000/1.06**5,2))
j, m = 0.12, 12
print("TEA de 12 % nominal mensual:", round((1+j/m)**m-1,5))
print("años para duplicar al 8 %:", round(72/8,1), "(regla) vs", round(__import__("math").log(2)/__import__("math").log(1.08),2), "(exacto)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# VF compuesto: 2158.92  VF simple: 1800.0
# VP de 5000 dentro de 5 años al 6 %: 3736.29
# TEA de 12 % nominal mensual: 0.12683
# años para duplicar al 8 %: 9.0 (regla) vs 9.01 (exacto)
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es interés compuesto?
# 2. ¿Qué es la TEA?
# 3. ¿Para qué sirve la regla del 72?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Intereses que generan nuevos intereses
# 2. Tasa efectiva anual
# 3. Para estimar en cuántos años se duplica una inversión
# 
# </details>
# 
# ### Problema de autoevaluación
# El valor presente se obtiene…
# - A) Descontando el valor futuro
# - B) Sumando intereses
# - C) Multiplicando por n
# - D) Restando inflación
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se divide entre $\left(1 + i\right)^{n}$.
# 
# </details>

# ## FI1.2 · Anualidades y préstamos (amortización)
# 
# ### Idea intuitiva
# Cuando pagas un préstamo en cuotas iguales, al principio pagas más interés y al final más capital.
# 
# ### Desarrollo
# **Anualidades.** Es una serie de pagos iguales y periódicos. Valor presente (vencida): $VP=C\,\dfrac{1-(1+i)^{-n}}{i}$. **Cuota del sistema francés:**
# 
# $$C=P\,\frac{i}{1-(1+i)^{-n}} .$$
# 
# Tabla de amortización: interés $=$ saldo $\times\,i$; capital $=$ cuota $-$ interés; nuevo saldo $=$ saldo $-$ capital. En el **sistema alemán** el capital es constante y las cuotas decrecen. **Perpetuidad:** $VP=\dfrac Ci$. En Ecuador las tasas máximas están reguladas (consultar al BCE).
# 
# **Ejemplo resuelto.** Préstamo de $\$10\,000$ al $12\%$ anual a $12$ meses ($i=1\%$ mensual): cuota $=\$888{,}49$. Mes 1: interés $100{,}00$, capital $788{,}49$, saldo $9211{,}51$. Mes 2: interés $92{,}12$, capital $796{,}37$, saldo $8415{,}14$. Total pagado $10\,661{,}85$; intereses $661{,}85$.
# 
# ### Conceptos clave
# 
# - Cuota $= P \cdot \frac{i}{1 - \left(1 + i\right)^{-n}}$
# - interés = saldo·i
# - perpetuidad = C/i
# 


P, tasa_anual, n = 10000, 0.12, 12
i = tasa_anual/12
cuota = P*i/(1-(1+i)**-n)
print("cuota mensual:", round(cuota,2))
saldo = P
for k in range(1,4):
    inte = saldo*i; cap = cuota-inte; saldo -= cap
    print(f"mes {k}: interés {inte:.2f}  capital {cap:.2f}  saldo {saldo:.2f}")
print("total pagado:", round(cuota*n,2), " intereses:", round(cuota*n-P,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# cuota mensual: 888.49
# mes 1: interés 100.00  capital 788.49  saldo 9211.51
# mes 2: interés 92.12  capital 796.37  saldo 8415.14
# mes 3: interés 84.15  capital 804.34  saldo 7610.80
# total pagado: 10661.85  intereses: 661.85
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una perpetuidad?
# 2. ¿Qué es el sistema alemán?
# 3. ¿Qué muestra una tabla de amortización?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una serie infinita de pagos iguales
# 2. Capital constante y cuotas decrecientes
# 3. Interés, capital y saldo de cada cuota
# 
# </details>
# 
# ### Problema de autoevaluación
# En un préstamo francés, a lo largo del tiempo el interés de cada cuota…
# - A) Es constante
# - B) Disminuye
# - C) Es cero
# - D) Aumenta
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El saldo baja, por eso el interés también.
# 
# </details>

# ## FI1.3 · Valoración de bonos y tasas de interés
# 
# ### Idea intuitiva
# Un bono es un préstamo que tú le haces a una empresa o gobierno: te paga cupones y te devuelve el capital al vencimiento.
# 
# ### Desarrollo
# **Precio de un bono.** Es el VP de los cupones más el VP del valor nominal, descontados al rendimiento requerido $y$ (YTM):
# 
# $$P=\sum_{t=1}^{n}\frac{C}{(1+y)^t}+\frac{N}{(1+y)^n}.$$
# 
# Si $y=$ cupón, el precio es el nominal; si $y$ sube, el precio baja (relación inversa). Rendimiento corriente $=\dfrac{\text{cupón}}{\text{precio}}$. La **duración** mide la sensibilidad del precio a la tasa. También: riesgo de crédito (AAA…D), curva de rendimientos, tasa libre de riesgo y prima de riesgo.
# 
# **Ejemplo resuelto.** Bono de $\$1000$, cupón $6\%$, $5$ años: con YTM $4\%$ vale $\$1089{,}04$; con $6\%$, $\$1000{,}00$; con $8\%$, $\$920{,}15$.
# 
# #### 💬 Conversación de estudio: «El dinero cambia con el tiempo»
# 
# **Asesora Laura:** Si hoy depositas 1 000 USD al 5 % anual, ¿cuánto tendrás en dos años?
# 
# **Cliente Marco:** 1 000 × 1,05² = 1 102,50 USD.
# 
# **Laura:** Ahora al revés: ¿cuánto vale hoy un pago de 1 102,50 dentro de dos años al 5 %?
# 
# **Marco:** Lo descuento: 1 102,50 / 1,05² = 1 000. Es el valor presente.
# 
# **Laura:** Si pides un préstamo con cuotas iguales, ¿qué contiene cada cuota?
# 
# **Marco:** Interés sobre el saldo y amortización de capital. Al principio pago más interés; al final, más capital.
# 
# **Laura:** Y los bonos se valoran descontando sus flujos a la tasa de mercado.
# 
# ### Conceptos clave
# 
# - $P = \sum \frac{C}{\left(1 + y\right)^{t}} + \frac{N}{\left(1 + y\right)^{n}}$
# - precio ↓ cuando y ↑
# - duración
# 


def precio(N, cup, y, n):
    return sum(N*cup/(1+y)**t for t in range(1,n+1)) + N/(1+y)**n
for y in (0.04, 0.06, 0.08):
    print(f"YTM {y:.0%}: precio = {precio(1000,0.06,y,5):.2f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# YTM 4%: precio = 1089.04
# YTM 6%: precio = 1000.00
# YTM 8%: precio = 920.15
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el valor nominal?
# 2. ¿Qué mide la duración?
# 3. ¿Qué es el cupón?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El capital que se devuelve al vencimiento
# 2. La sensibilidad del precio a cambios de tasa
# 3. El interés periódico que paga el bono
# 
# </details>
# 
# ### Problema de autoevaluación
# Si sube la tasa de mercado, el precio de un bono…
# - A) Sube
# - B) No cambia
# - C) Se duplica
# - D) Baja
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Relación inversa.
# 
# </details>

# # Bloque FI2

# ## FI2.1 · VAN, TIR y periodo de recuperación
# 
# ### Idea intuitiva
# Antes de invertir preguntas: lo que voy a recibir en el futuro, traído a hoy, ¿vale más que lo que pongo ahora?
# 
# ### Desarrollo
# **VAN y TIR.**
# 
# $$VAN=-I_0+\sum_{t=1}^{n}\frac{FC_t}{(1+k)^t},\qquad TIR:\ VAN=0 .$$
# 
# Si $VAN>0$ el proyecto crea valor; se acepta por TIR si $TIR>k$. El **payback** no considera el valor del dinero ni flujos posteriores (existe la versión descontada). Índice de rentabilidad $=\dfrac{VP\ \text{flujos}}{\text{inversión}}$. Si VAN y TIR entran en conflicto (proyectos excluyentes, flujos no convencionales), prevalece el VAN. **Flujo libre:** $EBIT(1-t)+\text{depreciación}-CAPEX-\Delta\text{capital de trabajo}$.
# 
# **Ejemplo resuelto.** Flujos $-10\,000;\ 3500;\ 4000;\ 4500;\ 3000$ con $k=10\%$: $VAN=\$1917{,}56$; $TIR=18{,}64\%$. Acumulado: año $2$ aún $-2500$, año $3$ ya $+2000$, así que se recupera en el año $3$ (aprox. $2{,}6$ años).
# 
# ### Conceptos clave
# 
# - VAN $= - I0 + \frac{\sum FC}{\left(1 + k\right)^{t}}$
# - TIR: VAN $= 0$
# - payback
# 


from scipy.optimize import brentq
flujos = [-10000, 3500, 4000, 4500, 3000]
k = 0.10
van = lambda r: sum(f/(1+r)**t for t,f in enumerate(flujos))
print("VAN al 10 %:", round(van(k),2))
print("TIR:", round(brentq(van, 0.0, 1.0),4))
acum = 0
for t,f in enumerate(flujos):
    acum += f
    print(f"año {t}: flujo {f:6d} acumulado {acum:6d}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# VAN al 10 %: 1917.56
# TIR: 0.1864
# año 0: flujo -10000 acumulado -10000
# año 1: flujo   3500 acumulado  -6500
# año 2: flujo   4000 acumulado  -2500
# año 3: flujo   4500 acumulado   2000
# año 4: flujo   3000 acumulado   5000
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la TIR?
# 2. ¿Qué limita al payback?
# 3. ¿Qué regla prevalece si VAN y TIR chocan?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La tasa que hace el VAN igual a cero
# 2. No considera el valor del tiempo ni flujos posteriores
# 3. La del VAN
# 
# </details>
# 
# ### Problema de autoevaluación
# Un proyecto es aceptable si…
# - A) El payback es el mayor
# - B) VAN $< 0$
# - C) VAN $> 0$
# - D) TIR $= 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Crea valor por encima del costo de capital.
# 
# </details>

# ## FI2.2 · Riesgo, rendimiento y CAPM
# 
# ### Idea intuitiva
# Quien arriesga más espera ganar más. La diversificación reduce el riesgo propio de cada activo sin renunciar al rendimiento.
# 
# ### Desarrollo
# **Riesgo y rendimiento.** $E(R)=\sum pR$; riesgo $=$ desviación estándar. Para dos activos:
# 
# $$\sigma_p^2=w_1^2\sigma_1^2+w_2^2\sigma_2^2+2w_1w_2\rho\,\sigma_1\sigma_2 .$$
# 
# Menor correlación $\rho$ implica mayor diversificación. El riesgo *sistemático* (de mercado, medido por $\beta$) no se diversifica; el específico sí.
# 
# $$\text{CAPM: }E(R)=r_f+\beta\,(E(R_m)-r_f),\qquad \text{Sharpe}=\frac{R_p-r_f}{\sigma_p}.$$
# 
# **Ejemplo resuelto.** $r_f=4\%$, $R_m=10\%$, $\beta=1{,}3$: $E(R)=4+1{,}3\cdot6=11{,}8\%$. Con $\sigma_1=20\%$, $\sigma_2=30\%$, $\rho=0{,}2$: $w_1=1$ da riesgo $0{,}200$; $w_1=0{,}7$ da $0{,}181$ (**menor** que cualquiera de los dos activos); $w_1=0{,}5$ da $0{,}196$.
# 
# ### Conceptos clave
# 
# - $E(R) = rf + \beta (Rm - rf)$
# - $\sigma p^{2} = w1^{2}\sigma 1^{2} + w2^{2}\sigma 2^{2} + 2w1w2\rho \sigma 1\sigma 2$
# - Sharpe
# 


import numpy as np
rf, rm, beta = 0.04, 0.10, 1.3
print("CAPM E(R):", round(rf+beta*(rm-rf),4))
s1, s2, rho = 0.20, 0.30, 0.2
for w in (1.0, 0.7, 0.5):
    var = w**2*s1**2 + (1-w)**2*s2**2 + 2*w*(1-w)*rho*s1*s2
    print(f"w1={w:.1f}: riesgo cartera = {np.sqrt(var):.3f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# CAPM E(R): 0.118
# w1=1.0: riesgo cartera = 0.200
# w1=0.7: riesgo cartera = 0.181
# w1=0.5: riesgo cartera = 0.196
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué diversifica la cartera?
# 2. ¿Qué es el ratio de Sharpe?
# 3. ¿Qué es la frontera eficiente?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El riesgo específico
# 2. El exceso de rendimiento por unidad de riesgo
# 3. Las carteras con máximo rendimiento para cada riesgo
# 
# </details>
# 
# ### Problema de autoevaluación
# El beta mide…
# - A) El riesgo sistemático
# - B) El riesgo total
# - C) La inflación
# - D) La liquidez
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Sensibilidad al mercado.
# 
# </details>

# ## FI2.3 · Costo de capital (WACC) y estructura de financiamiento
# 
# ### Idea intuitiva
# Una empresa se financia con deuda y con dinero de sus dueños; cada fuente cuesta distinto. El WACC es el promedio de esos costos.
# 
# ### Desarrollo
# **WACC.**
# 
# $$WACC=\frac EV\,K_e+\frac DV\,K_d\,(1-t),\qquad V=D+E .$$
# 
# $K_e$ sale del CAPM; $K_d$ es la tasa de la deuda; los intereses son deducibles (**escudo fiscal**). El apalancamiento sube el ROE si $ROA>K_d$ pero eleva el riesgo: $ROE=ROA+(ROA-K_d)(1-t)\dfrac DE$. **Modigliani–Miller:** sin impuestos ni quiebra la estructura no importa; con impuestos, la deuda añade valor hasta cierto punto. Fuentes: deuda bancaria, bonos, capital propio, leasing, factoring.
# 
# **Ejemplo resuelto.** $E=600$, $D=400$, $K_e=14\%$, $K_d=9\%$, $t=25\%$: $WACC=0{,}6\cdot14+0{,}4\cdot9\cdot0{,}75=11{,}1\%$. Con $ROA=6\%$ el ROE es $4{,}5\%$; con $ROA=12\%$ sube a $13{,}5\%$.
# 
# #### 💬 Conversación de estudio: «¿Conviene el proyecto?»
# 
# **Gerente Sergio:** Invertimos 10 000 y recibimos 4 000 por año durante 3 años al 10 %. ¿Es buen negocio?
# 
# **Analista Karina:** Calculo el VAN: 4 000 × 2,487 − 10 000 ≈ −53. Es casi cero y ligeramente negativo.
# 
# **Sergio:** ¿Y la TIR?
# 
# **Karina:** Es la tasa que hace el VAN igual a cero: aproximadamente 9,7 %, un poco menor que el 10 % exigido. Además, el costo de capital WACC fija esa tasa mínima.
# 
# ### Conceptos clave
# 
# - WACC $= \frac{E}{V} \cdot Ke + \frac{D}{V} \cdot Kd(1 - t)$
# - escudo fiscal
# - apalancamiento
# 


E, D = 600, 400
Ke, Kd, t = 0.14, 0.09, 0.25
V = E+D
wacc = E/V*Ke + D/V*Kd*(1-t)
print("WACC:", round(wacc,4))
for ROA in (0.06, 0.12):
    roe = ROA + (ROA-Kd)*(1-t)*D/E
    print(f"ROA {ROA:.0%} → ROE {roe:.2%}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# WACC: 0.111
# ROA 6% → ROE 4.50%
# ROA 12% → ROE 13.50%
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide el WACC?
# 2. ¿Qué dice Modigliani–Miller?
# 3. ¿Cuándo el apalancamiento eleva el ROE?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El costo promedio ponderado del capital
# 2. Sin fricciones, la estructura de capital no altera el valor
# 3. Cuando ROA supera el costo de la deuda
# 
# </details>
# 
# ### Problema de autoevaluación
# El escudo fiscal de la deuda existe porque…
# - A) No hay riesgo
# - B) La deuda no se paga
# - C) Los intereses son deducibles
# - D) Los dueños no ganan
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Reducen la base imponible.
# 
# </details>

# # Bloque FI3

# ## FI3.1 · Capital de trabajo y gestión de la liquidez
# 
# ### Idea intuitiva
# Entre que pagas a tus proveedores y cobras a tus clientes pasa tiempo; ese hueco hay que financiarlo.
# 
# ### Desarrollo
# **Ciclo de conversión del efectivo.**
# 
# $$CCE=DI+DC-DP$$
# 
# (días de inventario $+$ días de cobro $-$ días de pago). Mientras más largo, más financiamiento necesita la empresa. Palancas: crédito a clientes, descuentos por pronto pago, inventario óptimo (EOQ), plazos con proveedores. Se usa un presupuesto de caja para anticipar faltantes. Instrumentos de corto plazo: líneas de crédito, factoring, papel comercial. Hay que equilibrar liquidez y rentabilidad.
# 
# **Ejemplo resuelto.** $DI=60$, $DC=45$, $DP=30$: $CCE=75$ días. Con ventas diarias de $\$500$ y costo del $70\%$, el capital inmovilizado es $75\cdot500\cdot0{,}7=\$26\,250$. Si se cobra en $30$ días en vez de $45$, $CCE=60$.
# 
# ### Conceptos clave
# 
# - CCE $= DI + DC - DP$
# - presupuesto de caja
# - factoring
# 


DI, DC, DP = 60, 45, 30
print("ciclo de conversión del efectivo:", DI+DC-DP, "días")
ventas_dia = 500
print("capital inmovilizado ≈", (DI+DC-DP)*ventas_dia*0.7)
for DCx in (45, 30): print(f"si cobramos en {DCx} días: CCE={DI+DCx-DP}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ciclo de conversión del efectivo: 75 días
# capital inmovilizado ≈ 26250.0
# si cobramos en 45 días: CCE=75
# si cobramos en 30 días: CCE=60
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué compone el CCE?
# 2. ¿Qué es el factoring?
# 3. ¿Para qué sirve un presupuesto de caja?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Días de inventario más días de cobro menos días de pago
# 2. Vender cuentas por cobrar para obtener liquidez
# 3. Para anticipar faltantes o excedentes de efectivo
# 
# </details>
# 
# ### Problema de autoevaluación
# Un ciclo de conversión de efectivo más corto indica…
# - A) Menos ventas
# - B) Mayor deuda
# - C) Menor necesidad de financiamiento
# - D) Más inventario
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El efectivo se recupera antes.
# 
# </details>

# ## FI3.2 · Valoración de empresas: flujos descontados
# 
# ### Idea intuitiva
# Una empresa vale lo que genera de dinero hacia el futuro, traído a hoy.
# 
# ### Desarrollo
# **Flujos descontados (DCF).** Se proyectan flujos libres $5$–$10$ años, se estima el **valor terminal** (Gordon) y todo se descuenta al WACC:
# 
# $$VT=\frac{FCL_n\,(1+g)}{WACC-g},\qquad EV=\sum\frac{FCL_t}{(1+w)^t}+\frac{VT}{(1+w)^n},\qquad \text{patrimonio}=EV-\text{deuda neta}.$$
# 
# Se complementa con múltiplos (EV/EBITDA, P/E), comparables y transacciones; se hace análisis de sensibilidad a $WACC$ y $g$. El valor terminal suele ser la mayor parte del valor.
# 
# **Ejemplo resuelto.** Flujos $100,110,121,133,146$; $w=10\%$, $g=3\%$: VP de flujos $454{,}2$; $VT=\dfrac{146\cdot1{,}03}{0{,}07}=2148{,}3$, cuyo VP es $1333{,}9$; $EV=1788{,}1$ (el valor terminal es el $75\%$). Con deuda neta $300$, patrimonio $=1488{,}1$.
# 
# ### Conceptos clave
# 
# - VT = FCL(1+g)/(WACC−g)
# - $EV = \frac{\sum \mathrm{FCL}}{\left(1 + w\right)^{t}} + \frac{VT}{\left(1 + w\right)^{n}}$
# - patrimonio = EV − deuda neta
# 


fcl = [100, 110, 121, 133, 146]
w, g = 0.10, 0.03
vp = sum(f/(1+w)**(t+1) for t,f in enumerate(fcl))
vt = fcl[-1]*(1+g)/(w-g)
vpvt = vt/(1+w)**len(fcl)
ev = vp+vpvt
print(f"VP flujos {vp:.1f}  VP valor terminal {vpvt:.1f}  EV {ev:.1f}  (VT = {vpvt/ev:.0%} del valor)")
print("patrimonio con deuda neta 300:", round(ev-300,1))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# VP flujos 454.2  VP valor terminal 1333.9  EV 1788.1  (VT = 75% del valor)
# patrimonio con deuda neta 300: 1488.1
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el EV?
# 2. ¿Qué es un múltiplo EV/EBITDA?
# 3. ¿Qué sensibilidad se analiza en el DCF?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El valor de la empresa (deuda más patrimonio, menos caja)
# 2. El valor de la empresa relativo a su EBITDA
# 3. La del WACC y el crecimiento g
# 
# </details>
# 
# ### Problema de autoevaluación
# El valor terminal representa…
# - A) La deuda
# - B) El valor de los flujos tras el periodo explícito
# - C) Los impuestos
# - D) El primer flujo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Crecimiento perpetuo.
# 
# </details>

# ## FI3.3 · Opciones y derivados (introducción)
# 
# ### Idea intuitiva
# Una opción es un derecho, no una obligación: pagas una prima para asegurarte un precio.
# 
# ### Desarrollo
# **Derivados.** Contratos cuyo valor depende de un subyacente. *Forward* y futuros (obligación de comprar o vender a precio pactado), **opciones** (call: derecho a comprar; put: derecho a vender) y swaps. Pagos al vencimiento:
# 
# $$\text{call}=\max(S-K,0)-\text{prima},\qquad \text{put}=\max(K-S,0)-\text{prima}.$$
# 
# Usos: cobertura, especulación, arbitraje. Valoración: árbol binomial y Black–Scholes. **Paridad put–call:** $C-P=S-Ke^{-rT}$. Riesgos: apalancamiento, contraparte, volatilidad.
# 
# **Ejemplo resuelto** ($S=100$, $K=105$, $r=3\%$, $\sigma=25\%$, $T=1$). Black–Scholes da call $=9{,}122$ y put $=11{,}019$; $C-P=-1{,}897=100-105e^{-0{,}03}$, tal como exige la paridad.
# 
# ### Conceptos clave
# 
# - payoff call = max(S−K,0) − prima
# - put = max(K−S,0) − prima
# - Black–Scholes
# 


from scipy.stats import norm
import numpy as np
S, K, r, sig, T0 = 100, 105, 0.03, 0.25, 1.0
d1 = (np.log(S/K)+(r+sig**2/2)*T0)/(sig*np.sqrt(T0)); d2 = d1-sig*np.sqrt(T0)
call = S*norm.cdf(d1)-K*np.exp(-r*T0)*norm.cdf(d2)
put = K*np.exp(-r*T0)*norm.cdf(-d2)-S*norm.cdf(-d1)
print("call:", round(float(call),3), " put:", round(float(put),3))
print("paridad put-call:", round(float(call-put),3), "=", round(float(S-K*np.exp(-r*T0)),3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# call: 9.122  put: 11.019
# paridad put-call: -1.897 = -1.897
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el precio de ejercicio?
# 2. ¿Para qué sirve la cobertura?
# 3. ¿Qué es una put?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El precio pactado para comprar o vender
# 2. Para reducir un riesgo existente
# 3. Una opción de venta
# 
# </details>
# 
# ### Problema de autoevaluación
# Una call da derecho a…
# - A) Pedir préstamo
# - B) Vender
# - C) Comprar el subyacente a un precio pactado
# - D) Cobrar dividendos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es una opción de compra.
# 
# </details>

# ## FI3.4 · Finanzas corporativas senior: política financiera y riesgos
# 
# ### Idea intuitiva
# Un director financiero decide cuánto invertir, cómo financiarse, cuánto repartir y cómo protegerse del riesgo.
# 
# ### Desarrollo
# **Decisiones del director financiero.** Inversión (presupuesto de capital), financiamiento (estructura), dividendos y recompras, y gestión de riesgos. **Riesgos:** de mercado (tipo de cambio, tasas, precios), crédito, liquidez y operativo; herramientas: VaR, pruebas de estrés, coberturas, seguros. Fusiones y adquisiciones: sinergias, valoración, financiamiento. Finanzas personales: ahorro, crédito, fondos, bonos, acciones. En Ecuador: bolsas de valores de Quito y Guayaquil y las superintendencias de Bancos y de Compañías.
# 
# **Matriz de decisión.**
# 
# | Pregunta | Herramienta |
# |---|---|
# | ¿Invertir? | VAN, TIR, sensibilidad |
# | ¿Cómo financiar? | WACC, *covenants*, plazos |
# | ¿Repartir? | política de dividendos, recompras |
# | ¿Proteger? | coberturas, seguros, límites de riesgo |
# 
# #### 💬 Conversación de estudio: «Gestionar y valorar»
# 
# **Directora Teresa:** Nuestra empresa es rentable, pero el banco dice que tenemos problemas de liquidez. ¿Cómo es posible?
# 
# **Analista Andrés:** Ganar no es lo mismo que tener efectivo: si cobramos a 90 días y pagamos a 30, el capital de trabajo se agota.
# 
# **Teresa:** ¿Cómo valoramos la empresa?
# 
# **Andrés:** Descontando los flujos de caja futuros a una tasa que refleje el riesgo.
# 
# **Teresa:** ¿Y esas opciones financieras de las que habla el banco?
# 
# **Andrés:** Son contratos que dan el derecho, no la obligación, de comprar o vender a un precio pactado; se usan para cubrir riesgos, no para apostar sin entender.
# 
# ### Resultados y fórmulas
# 
# - presupuesto de capital
# - estructura
# - dividendos
# - VaR
# - coberturas
# - M&A
# 

# ### Otro ejemplo
# 
# Matriz de decisiones del CFO:
# • ¿Invertir? → VAN, TIR, sensibilidad
# • ¿Cómo financiar? → WACC, covenants, plazos
# • ¿Repartir? → política de dividendos, recompras
# • ¿Proteger? → coberturas, seguros, límites de riesgo

# ### Ejercicios propuestos
# 1. ¿Qué mide el VaR?
# 2. ¿Qué son las sinergias en M&A?
# 3. ¿Es esto asesoría de inversión?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La pérdida máxima probable con un nivel de confianza dado
# 2. Beneficios adicionales por unir dos empresas
# 3. No, es material educativo
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Cuál de estas NO es una decisión financiera corporativa clásica?
# - A) Dividendos
# - B) Inversión
# - C) Diseño del logotipo
# - D) Financiamiento
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Las tres clásicas son inversión, financiamiento y dividendos.
# 
# </details>
