#!/usr/bin/env python
# coding: utf-8

# # Contabilidad
# 
# Ecuación contable, partida doble, diario y mayor, IVA y retenciones en Ecuador, ajustes, inventarios, estados financieros, razones, costos, presupuestos y auditoría.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **CT1**: 1. Para qué sirve la contabilidad y la ecuación contable; 2. Cuentas, partida doble y catálogo de cuentas; 3. Libro diario, libro mayor y balance de comprobación; 4. IVA, retenciones y documentos tributarios en Ecuador
# - **CT2**: 1. Ajustes: devengados, diferidos y depreciación; 2. Inventarios y costo de ventas: PEPS, promedio; 3. Estado de resultados; 4. Balance general y flujo de efectivo
# - **CT3**: 1. Razones financieras; 2. Contabilidad de costos y punto de equilibrio; 3. Presupuestos y control de gestión; 4. Auditoría, ética y contabilidad profesional (visión senior)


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


# # Bloque CT1

# ## CT1.1 · Para qué sirve la contabilidad y la ecuación contable
# 
# ### Idea intuitiva
# La contabilidad es el diario de un negocio: anota qué tiene, qué debe y qué ganó, para tomar decisiones y rendir cuentas.
# 
# ### Desarrollo
# **Para qué sirve.** La contabilidad registra, clasifica y resume las operaciones económicas para producir información financiera útil a dueños, gerentes, bancos, al fisco (SRI) y a la sociedad.
# 
# **Ecuación contable.**
# 
# $$\text{Activo}=\text{Pasivo}+\text{Patrimonio}.$$
# 
# - **Activo:** recursos que posee la empresa (caja, bancos, inventario, equipos).
# - **Pasivo:** obligaciones con terceros (proveedores, préstamos, impuestos por pagar).
# - **Patrimonio:** aportes de los dueños más utilidades acumuladas. Los ingresos lo aumentan y los gastos lo disminuyen: $\text{Utilidad}=\text{Ingresos}-\text{Gastos}$.
# 
# Normas: NIIF/NIC (en Ecuador, NIIF completas y NIIF para PYMES).
# 
# **Ejemplo resuelto.** Caja $500$, bancos $4500$, inventario $3000$, equipos $2000$: activo $=10\,000$. Pasivo: proveedores $2500$ + préstamo $2000$ $=4500$. Patrimonio $=10\,000-4500=5500$, y la ecuación cuadra.
# 
# ### Conceptos clave
# 
# - Activo = Pasivo + Patrimonio
# - Patrimonio = Capital + Utilidades
# - Utilidad = Ingresos − Gastos
# - NIIF
# 


activo = {"Caja":500,"Bancos":4500,"Inventario":3000,"Equipos":2000}
pasivo = {"Proveedores":2500,"Préstamo":2000}
A, P = sum(activo.values()), sum(pasivo.values())
print("Activo =", A, " Pasivo =", P, " Patrimonio =", A-P)
print("¿cuadra Activo = Pasivo + Patrimonio?", A == P + (A-P))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Activo = 10000  Pasivo = 4500  Patrimonio = 5500
# ¿cuadra Activo = Pasivo + Patrimonio? True
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un pasivo?
# 2. ¿Qué normas rigen en Ecuador?
# 3. ¿Qué es el principio del devengado?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una obligación con terceros
# 2. NIIF
# 3. Registrar ingresos y gastos cuando ocurren, no cuando se cobran o pagan
# 
# </details>
# 
# ### Problema de autoevaluación
# La ecuación contable es…
# - A) Activo = Patrimonio − Pasivo
# - B) Pasivo = Activo + Patrimonio
# - C) Ingreso = Activo
# - D) Activo = Pasivo + Patrimonio
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Lo que tiene = lo que debe + lo propio.
# 
# </details>

# ## CT1.2 · Cuentas, partida doble y catálogo de cuentas
# 
# ### Idea intuitiva
# Cada hecho tiene dos caras: si compras un escritorio con efectivo, ganas un escritorio y pierdes efectivo. La partida doble registra ambas caras.
# 
# ### Desarrollo
# **Partida doble.** Cada transacción afecta al menos dos cuentas y $\text{Debe}=\text{Haber}$.
# 
# | Tipo de cuenta | Aumenta con | Disminuye con |
# |---|---|---|
# | Activo y gasto | Debe | Haber |
# | Pasivo, patrimonio e ingreso | Haber | Debe |
# 
# **Catálogo (Ecuador):** 1 Activo, 2 Pasivo, 3 Patrimonio, 4 Ingresos, 5 Costos y gastos. Una **cuenta T** muestra el saldo $=$ aumentos $-$ disminuciones. Documentos fuente: facturas, retenciones, recibos, extractos.
# 
# **Ejemplos resueltos.** Compra de un escritorio por $\$300$ en efectivo: Debe *Muebles* $300$ / Haber *Caja* $300$. Venta al contado de $\$200$ más IVA $15\%$: Debe *Caja* $230$ / Haber *Ventas* $200$ y *IVA por pagar* $30$. Ambos asientos cuadran.
# 
# ### Conceptos clave
# 
# - Debe = Haber
# - Activo/Gasto: + Debe
# - Pasivo/Patrimonio/Ingreso: + Haber
# - cuenta T
# 


def asiento(movs):
    d = sum(v for c,v,l in movs if l=="D"); h = sum(v for c,v,l in movs if l=="H")
    return "cuadra" if round(d-h,2)==0 else f"descuadre {d-h}"
# Compra de un escritorio por $300 pagado en efectivo
print(asiento([("Muebles",300,"D"),("Caja",300,"H")]))
# Venta de contado $200 + IVA 15 %
print(asiento([("Caja",230,"D"),("Ventas",200,"H"),("IVA por pagar",30,"H")]))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# cuadra
# cuadra
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué cuentas aumentan al Haber?
# 2. ¿Qué exige la partida doble?
# 3. ¿Qué es una cuenta T?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pasivo, patrimonio e ingresos
# 2. Que Debe sea igual a Haber
# 3. Un esquema para ver los movimientos de una cuenta
# 
# </details>
# 
# ### Problema de autoevaluación
# Un aumento de un activo se registra en…
# - A) Ambos
# - B) El Haber
# - C) El Debe
# - D) Ninguno
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Activos aumentan al Debe.
# 
# </details>

# ## CT1.3 · Libro diario, libro mayor y balance de comprobación
# 
# ### Idea intuitiva
# El diario anota todo en orden cronológico; el mayor agrupa por cuenta; el balance de comprobación verifica que todo cuadre antes de preparar los estados.
# 
# ### Desarrollo
# **Ciclo contable.** (1) Analizar el documento; (2) registrar en el **diario**; (3) pasar al **mayor**; (4) **balance de comprobación**; (5) ajustes (depreciación, devengados); (6) balance ajustado; (7) estados financieros; (8) cierre de las cuentas de resultados. Un asiento tiene fecha, cuentas, valores y una *glosa* (explicación).
# 
# El balance de comprobación exige que la suma de saldos deudores sea igual a la de acreedores. Detecta descuadres, pero **no** errores que se compensan ni omisiones de registro.
# 
# **Ejemplo resuelto.** Cinco asientos (capital $5000$, equipos $1200$, inventario a crédito $1800$, venta $900$, costo $500$) dejan: Caja $4700$, Equipos $1200$, Inventario $1300$, Costo de ventas $500$ (deudores, suma $7700$); Capital $5000$, Proveedores $1800$, Ventas $900$ (acreedores, suma $7700$). Cuadra.
# 
# ### Conceptos clave
# 
# - diario → mayor → balance de comprobación → ajustes → estados financieros → cierre
# 


from collections import defaultdict
diario = [("Caja","Capital",5000),("Equipos","Caja",1200),("Inventario","Proveedores",1800),("Caja","Ventas",900),("Costo de ventas","Inventario",500)]
mayor = defaultdict(float)
for d,h,v in diario: mayor[d]+=v; mayor[h]-=v
deudor = sum(v for v in mayor.values() if v>0); acreedor = -sum(v for v in mayor.values() if v<0)
for c,v in mayor.items(): print(f"{c:16s} {v:8.0f}")
print("Σ deudores =", deudor, " Σ acreedores =", acreedor, "→ cuadra" if deudor==acreedor else "→ error")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Caja                 4700
# Capital             -5000
# Equipos              1200
# Inventario           1300
# Proveedores         -1800
# Ventas               -900
# Costo de ventas       500
# Σ deudores = 7700.0  Σ acreedores = 7700.0 → cuadra
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la glosa?
# 2. ¿Qué errores no detecta?
# 3. ¿Qué sigue tras el balance de comprobación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La explicación del asiento
# 2. Omisiones o errores que se compensan
# 3. Los ajustes
# 
# </details>
# 
# ### Problema de autoevaluación
# El balance de comprobación verifica que…
# - A) Hay utilidad
# - B) Los impuestos están pagados
# - C) Todo está documentado
# - D) Σ saldos deudores = Σ saldos acreedores
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Cuadre aritmético, no garantía total.
# 
# </details>

# ## CT1.4 · IVA, retenciones y documentos tributarios en Ecuador
# 
# ### Idea intuitiva
# Cuando vendes, cobras IVA que no es tuyo: lo guardas para entregarlo al SRI. Cuando compras, el IVA pagado puede restarse del que debes entregar.
# 
# ### Desarrollo
# **IVA.** Tarifa general del $15\%$ (algunos bienes $0\%$).
# 
# $$\text{IVA por pagar}=\text{IVA en ventas}-\text{IVA en compras (crédito tributario)}.$$
# 
# **Documentos:** facturas electrónicas, notas de crédito y débito, comprobantes de retención, guías de remisión, liquidaciones de compra. **Retenciones en la fuente** de renta y de IVA (porcentajes según el tipo de pago). **Declaraciones:** IVA (mensual o semestral), retenciones (mensual), renta (anual), anexos. Se requiere RUC; existe el RIMPE. Las tarifas y plazos cambian: verificar siempre en el SRI.
# 
# **Ejemplo resuelto.** Ventas $\$10\,000$, compras $\$6000$, tarifa $15\%$: IVA en ventas $1500$, crédito $900$, IVA por pagar $\$600$.
# 
# #### 💬 Conversación de estudio: «La partida doble»
# 
# **Contadora Verónica:** Compras mercadería por 1 000 USD al contado. ¿Cómo lo registras?
# 
# **Asistente Julio:** Debito Inventarios y acredito Caja: cada movimiento tiene dos lados.
# 
# **Verónica:** ¿Y la ecuación contable?
# 
# **Julio:** Activo = Pasivo + Patrimonio. Siempre cuadra.
# 
# **Verónica:** En Ecuador, ¿qué más hay?
# 
# **Julio:** El IVA y las retenciones, con facturas y comprobantes válidos del SRI. Todo pasa por el diario, el mayor y el balance de comprobación.
# 
# ### Conceptos clave
# 
# - IVA por pagar = IVA ventas − IVA compras
# - retención en la fuente
# - factura electrónica
# - RUC
# - declaración mensual
# 


ventas, compras, tarifa = 10000, 6000, 0.15
iva_v, iva_c = ventas*tarifa, compras*tarifa
print("IVA en ventas:", iva_v, " IVA en compras (crédito):", iva_c)
print("IVA por pagar al SRI:", iva_v - iva_c)
print("margen bruto antes de impuestos:", ventas - compras)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# IVA en ventas: 1500.0  IVA en compras (crédito): 900.0
# IVA por pagar al SRI: 600.0
# margen bruto antes de impuestos: 4000
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es el crédito tributario?
# 2. ¿Qué documento acredita una retención?
# 3. ¿Dónde verificar tarifas vigentes?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El IVA pagado en compras que se descuenta del IVA cobrado
# 2. El comprobante de retención
# 3. En el SRI
# 
# </details>
# 
# ### Problema de autoevaluación
# El IVA por pagar es…
# - A) IVA de ventas menos IVA de compras
# - B) IVA de compras
# - C) Un gasto
# - D) El total de ventas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Se compensa el crédito tributario.
# 
# </details>

# # Bloque CT2

# ## CT2.1 · Ajustes: devengados, diferidos y depreciación
# 
# ### Idea intuitiva
# Pagar un seguro anual en enero no significa que sea gasto de enero: se reparte mes a mes. Los ajustes ponen cada ingreso y gasto en el periodo que le corresponde.
# 
# ### Desarrollo
# **Principio del devengado.** Los ajustes de fin de periodo reconocen ingresos y gastos cuando ocurren, no cuando se cobran o pagan.
# 
# - *Gasto pagado por anticipado* (diferido): activo que pasa al gasto poco a poco.
# - *Ingreso recibido por anticipado:* pasivo hasta prestar el servicio.
# - *Gasto devengado no pagado* (sueldos, intereses): pasivo. *Ingreso devengado no cobrado:* activo.
# - **Depreciación en línea recta:** $\dfrac{\text{costo}-\text{valor residual}}{\text{vida útil}}$. También la provisión de cuentas incobrables.
# 
# **Ejemplo resuelto.** Equipo de $\$12\,000$, residual $\$2000$, vida $5$ años: depreciación anual $\$2000$ (mensual $\$166{,}67$); valor en libros: $10\,000$, $8000$, $6000$, $4000$, $2000$. Seguro de $\$1200$ anual con $4$ meses usados: gasto $\$400$; activo diferido $\$800$.
# 
# ### Conceptos clave
# 
# - Depreciación = (costo − residual)/vida útil
# - gasto diferido
# - ingreso diferido
# - devengado
# - provisión
# 


costo, residual, vida = 12000, 2000, 5
dep = (costo-residual)/vida
print("depreciación anual:", dep, " mensual:", round(dep/12,2))
for año in range(1,6): print(f"año {año}: depreciación acumulada {dep*año:.0f}  valor en libros {costo-dep*año:.0f}")
seguro, meses_usados = 1200, 4
print("seguro: gasto del periodo =", seguro/12*meses_usados, " pendiente (activo diferido) =", seguro - seguro/12*meses_usados)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# depreciación anual: 2000.0  mensual: 166.67
# año 1: depreciación acumulada 2000  valor en libros 10000
# año 2: depreciación acumulada 4000  valor en libros 8000
# año 3: depreciación acumulada 6000  valor en libros 6000
# año 4: depreciación acumulada 8000  valor en libros 4000
# año 5: depreciación acumulada 10000  valor en libros 2000
# seguro: gasto del periodo = 400.0  pendiente (activo diferido) = 800.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un gasto diferido?
# 2. ¿Qué es el valor residual?
# 3. ¿Qué principio justifica los ajustes?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un gasto pagado por anticipado que se reconoce gradualmente
# 2. El valor estimado al final de la vida útil
# 3. El devengado
# 
# </details>
# 
# ### Problema de autoevaluación
# La depreciación en línea recta es…
# - A) Costo × vida útil
# - B) (costo − valor residual) / vida útil
# - C) Valor residual / costo
# - D) Costo / 2
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Cuota igual cada año.
# 
# </details>

# ## CT2.2 · Inventarios y costo de ventas: PEPS, promedio
# 
# ### Idea intuitiva
# Si compras el mismo producto a precios distintos, ¿con qué costo registras lo que vendes? Depende del método elegido.
# 
# ### Desarrollo
# **Inventarios.** Sistemas *periódico* y *permanente*. Métodos: **PEPS/FIFO** (sale primero lo más antiguo), **promedio ponderado** y costo específico (UEPS/LIFO no se permite por NIIF).
# 
# $$\text{Costo de ventas}=\text{Inv. inicial}+\text{Compras}-\text{Inv. final},\qquad \text{Rotación}=\frac{\text{costo de ventas}}{\text{inventario promedio}}.$$
# 
# Se valora al menor entre costo y valor neto realizable. Con precios en alza, PEPS da menor costo de ventas y mayor utilidad que el promedio.
# 
# **Ejemplo resuelto.** Compras: $100$ u a $\$10$, $100$ a $\$12$, $100$ a $\$14$; se venden $150$. PEPS: $100\cdot10+50\cdot12=\$1600$. Promedio: $\frac{3600}{300}=\$12$ por unidad, costo $150\cdot12=\$1800$.
# 
# ### Conceptos clave
# 
# - CV = Inv. inicial + Compras − Inv. final
# - PEPS
# - promedio ponderado
# - rotación = CV/inv. medio
# 


compras = [(100,10.0),(100,12.0),(100,14.0)]      # (unidades, costo unitario)
vendidas = 150
# PEPS
rest, cv = vendidas, 0
for u,c in compras:
    t = min(u, rest); cv += t*c; rest -= t
print("costo de ventas PEPS:", cv)
# promedio ponderado
prom = sum(u*c for u,c in compras)/sum(u for u,_ in compras)
print("costo unitario promedio:", round(prom,2), " costo de ventas promedio:", round(prom*vendidas,2))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# costo de ventas PEPS: 1600.0
# costo unitario promedio: 12.0  costo de ventas promedio: 1800.0
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué método sale lo más antiguo primero?
# 2. ¿Se admite UEPS en NIIF?
# 3. ¿Qué es la rotación de inventarios?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. PEPS
# 2. No
# 3. Costo de ventas dividido por inventario promedio
# 
# </details>
# 
# ### Problema de autoevaluación
# Con precios al alza, el método PEPS, frente al promedio, da…
# - A) Mayor utilidad
# - B) Menor utilidad
# - C) Igual
# - D) Pérdida
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. El costo de ventas es más bajo.
# 
# </details>

# ## CT2.3 · Estado de resultados
# 
# ### Idea intuitiva
# Es la película del periodo: cuánto vendiste, cuánto te costó, cuánto gastaste en operar y cuánto quedó de utilidad.
# 
# ### Desarrollo
# **Estructura del estado de resultados.**
# 
# $$\text{Ingresos}-\text{Costo de ventas}=\text{Utilidad bruta}$$
# $$-\text{Gastos operativos}=\text{EBIT}\ \ \xrightarrow{\ \pm\text{otros y financieros}\ }\ \text{Utilidad antes de impuestos}$$
# 
# Luego se restan la participación de trabajadores ($15\%$) y el impuesto a la renta para llegar a la **utilidad neta**. Márgenes: bruto, operativo y neto $=\dfrac{\text{utilidad}}{\text{ingresos}}$. $\text{EBITDA}=\text{EBIT}+\text{depreciación y amortización}$ (aproxima la generación operativa de caja).
# 
# **Ejemplo resuelto.** Ventas $100\,000$, costo $60\,000$, administración $12\,000$, ventas $8000$, depreciación $3000$, financieros $2000$: bruta $40\,000$ ($40\%$); EBIT $=40\,000-23\,000=17\,000$ ($17\%$); EBITDA $20\,000$; antes de impuestos $15\,000$ ($15\%$).
# 
# ### Conceptos clave
# 
# - Utilidad bruta = Ventas − CV
# - EBIT
# - EBITDA = EBIT + D&A
# - margen = utilidad/ingresos
# 


ventas, cv, g_adm, g_ven, dep, g_fin = 100000, 60000, 12000, 8000, 3000, 2000
bruta = ventas - cv; ebit = bruta - g_adm - g_ven - dep
antes = ebit - g_fin
print(f"utilidad bruta {bruta}  EBIT {ebit}  EBITDA {ebit+dep}  antes de impuestos {antes}")
print(f"margen bruto {bruta/ventas:.1%}  operativo {ebit/ventas:.1%}  antes de impuestos {antes/ventas:.1%}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# utilidad bruta 40000  EBIT 17000  EBITDA 20000  antes de impuestos 15000
# margen bruto 40.0%  operativo 17.0%  antes de impuestos 15.0%
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es la utilidad bruta?
# 2. ¿Qué es EBIT?
# 3. ¿Qué mide el margen neto?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ventas menos costo de ventas
# 2. Utilidad operativa antes de intereses e impuestos
# 3. La utilidad neta como porcentaje de las ventas
# 
# </details>
# 
# ### Problema de autoevaluación
# EBITDA es…
# - A) Utilidad neta
# - B) Ventas menos costos
# - C) Patrimonio
# - D) EBIT más depreciación y amortización
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Aproxima la generación operativa de caja.
# 
# </details>

# ## CT2.4 · Balance general y flujo de efectivo
# 
# ### Idea intuitiva
# El balance es la foto de un día: qué tienes y qué debes. El flujo de efectivo explica de dónde vino y a dónde fue el dinero.
# 
# ### Desarrollo
# **Balance (estado de situación).** Activo corriente (convertible en un año: caja, cuentas por cobrar, inventario) y no corriente (propiedades, equipos, intangibles); pasivo corriente y no corriente; patrimonio (capital, reservas, utilidades retenidas). **Capital de trabajo** $=AC-PC$.
# 
# **Flujo de efectivo:** operación, inversión y financiamiento. Método indirecto: parte de la utilidad neta, suma la depreciación y ajusta por cambios en el capital de trabajo. **Rentable no significa líquido:** una empresa con utilidades puede quebrar por falta de caja.
# 
# **Ejemplo resuelto.** Utilidad $12\,000$, depreciación $3000$, $\Delta$CxC $+5000$, $\Delta$inventario $+2000$, $\Delta$CxP $+1500$: flujo operativo $=12\,000+3000-5000-2000+1500=9500$. Inversión $-8000$, financiamiento $+4000$: la caja aumenta $5500$. Capital de trabajo: $30\,000-18\,000=12\,000$.
# 
# #### 💬 Conversación de estudio: «Del diario a los estados financieros»
# 
# **Contador Esteban:** Al cierre hay que ajustar: un seguro pagado por un año ya consumió tres meses.
# 
# **Asistente Camila:** Es un gasto devengado por 3/12. Y la depreciación reparte el costo de un equipo en su vida útil.
# 
# **Esteban:** ¿Y el inventario?
# 
# **Camila:** Con PEPS salen primero las unidades más antiguas; con promedio, el costo medio.
# 
# **Esteban:** Luego el estado de resultados muestra ingresos menos gastos, y el balance, lo que se tiene, lo que se debe y lo que es de los dueños.
# 
# ### Conceptos clave
# 
# - Activo = Pasivo + Patrimonio
# - flujo = operación + inversión + financiamiento
# - capital de trabajo $= AC - PC$
# 


utilidad, dep = 12000, 3000
d_cxc, d_inv, d_cxp = 5000, 2000, 1500      # aumento de cuentas por cobrar, inventarios, cuentas por pagar
fo = utilidad + dep - d_cxc - d_inv + d_cxp
fi = -8000; ff = 4000
print("flujo operativo:", fo, " inversión:", fi, " financiamiento:", ff, " variación de caja:", fo+fi+ff)
print("capital de trabajo:", 30000-18000)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# flujo operativo: 9500  inversión: -8000  financiamiento: 4000  variación de caja: 5500
# capital de trabajo: 12000
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué actividades agrupa el flujo?
# 2. ¿Qué es capital de trabajo?
# 3. ¿Puede una empresa con utilidades quedarse sin caja?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Operación, inversión y financiamiento
# 2. Activo corriente menos pasivo corriente
# 3. Sí
# 
# </details>
# 
# ### Problema de autoevaluación
# El método indirecto del flujo de efectivo parte de…
# - A) El activo total
# - B) Las ventas
# - C) La utilidad neta
# - D) El patrimonio
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La ajusta por partidas que no son efectivo.
# 
# </details>

# # Bloque CT3

# ## CT3.1 · Razones financieras
# 
# ### Idea intuitiva
# Los estados financieros dicen mucho, pero comparar números con números (razones) revela salud, eficiencia y riesgo, igual que los signos vitales de una persona.
# 
# ### Desarrollo
# **Razones.**
# 
# | Familia | Razón |
# |---|---|
# | Liquidez | corriente $=\dfrac{AC}{PC}$; prueba ácida $=\dfrac{AC-\text{inv.}}{PC}$ |
# | Endeudamiento | $\dfrac{\text{pasivo}}{\text{activo}}$; $\dfrac{\text{deuda}}{\text{patrimonio}}$ |
# | Rentabilidad | $ROA=\dfrac{UN}{\text{activo}}$; $ROE=\dfrac{UN}{\text{patrimonio}}$; margen neto |
# | Eficiencia | rotación y días de cobro, de inventario, de activos |
# 
# **DuPont:** $ROE=\text{margen}\times\text{rotación de activos}\times\text{apalancamiento}$. Se compara con la propia empresa en el tiempo y con el sector.
# 
# **Ejemplo resuelto.** $AC=60\,000$, $PC=30\,000$, inventario $20\,000$, activo $150\,000$, patrimonio $70\,000$, ventas $200\,000$, $UN=18\,000$: corriente $2{,}0$; prueba ácida $1{,}33$; endeudamiento $0{,}533$; $ROA=12\%$; $ROE=25{,}7\%$. DuPont: $0{,}09\times1{,}333\times2{,}143=0{,}257$.
# 
# ### Conceptos clave
# 
# - razón corriente = AC/PC
# - ROE = UN/Patrimonio
# - ROA = UN/Activo
# - DuPont: ROE = margen × rotación × apalancamiento
# 


AC, PC, inv, activo, patrim, ventas, UN = 60000, 30000, 20000, 150000, 70000, 200000, 18000
print("razón corriente:", AC/PC, " prueba ácida:", (AC-inv)/PC)
print("endeudamiento:", round((activo-patrim)/activo,3), " ROA:", UN/activo, " ROE:", round(UN/patrim,3))
m, r, a = UN/ventas, ventas/activo, activo/patrim
print("DuPont:", round(m,3), "×", round(r,3), "×", round(a,3), "=", round(m*r*a,3))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# razón corriente: 2.0  prueba ácida: 1.3333333333333333
# endeudamiento: 0.533  ROA: 0.12  ROE: 0.257
# DuPont: 0.09 × 1.333 × 2.143 = 0.257
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué mide ROE?
# 2. ¿Qué descompone DuPont?
# 3. ¿Con qué se comparan las razones?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La rentabilidad sobre el patrimonio
# 2. El ROE en margen, rotación y apalancamiento
# 3. Con periodos anteriores y el sector
# 
# </details>
# 
# ### Problema de autoevaluación
# La prueba ácida excluye…
# - A) Las deudas
# - B) El efectivo
# - C) El inventario
# - D) Las cuentas por cobrar
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es el activo menos líquido.
# 
# </details>

# ## CT3.2 · Contabilidad de costos y punto de equilibrio
# 
# ### Idea intuitiva
# Para fijar el precio de un producto necesitas saber cuánto cuesta producirlo y cuántas unidades debes vender para empezar a ganar.
# 
# ### Desarrollo
# **Clasificación de costos.** Directos (materia prima, mano de obra directa) e indirectos de fabricación (CIF); fijos (alquiler) y variables (materiales). Sistemas por órdenes y por procesos; costeo por absorción vs variable; ABC asigna CIF según actividades.
# 
# $$\text{margen de contribución}=p-c_v,\qquad PE=\frac{CF}{p-c_v},\qquad \text{margen de seguridad}=\text{ventas}-\text{ventas de equilibrio}.$$
# 
# **Ejemplo resuelto.** $p=\$25$, $c_v=\$15$, $CF=\$8000$: contribución $\$10$; $PE=800$ unidades $=\$20\,000$. Con $600$ u hay pérdida de $\$2000$; con $800$, utilidad $0$; con $1000$, utilidad $\$2000$.
# 
# ### Conceptos clave
# 
# - PE = CF/(p − cv)
# - margen de contribución $= p - cv$
# - margen de seguridad
# - CIF
# - ABC
# 


p, cv, CF = 25.0, 15.0, 8000.0
mc = p - cv
PE = CF/mc
print("margen de contribución:", mc, " punto de equilibrio:", PE, "unidades =", PE*p, "dólares")
for q in (600, 800, 1000): print(f"ventas {q} u → utilidad {q*mc-CF:.0f}")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# margen de contribución: 10.0  punto de equilibrio: 800.0 unidades = 20000.0 dólares
# ventas 600 u → utilidad -2000
# ventas 800 u → utilidad 0
# ventas 1000 u → utilidad 2000
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es un costo fijo?
# 2. ¿Cómo se calcula PE en unidades?
# 3. ¿Qué es CIF?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Uno que no cambia con el volumen
# 2. Costos fijos dividido por margen de contribución unitario
# 3. Costos indirectos de fabricación
# 
# </details>
# 
# ### Problema de autoevaluación
# El punto de equilibrio es cuando…
# - A) Ventas = costos variables
# - B) Ingresos $= 0$
# - C) Utilidad $= 0$
# - D) Costos $= 0$
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ingresos = costos totales.
# 
# </details>

# ## CT3.3 · Presupuestos y control de gestión
# 
# ### Idea intuitiva
# Un presupuesto es el plan en cifras: cuánto venderás y gastarás. Luego comparas lo real con lo planeado y corriges.
# 
# ### Desarrollo
# **Presupuesto maestro.** Ventas → producción → compras → mano de obra → gastos → presupuesto de efectivo → estados proyectados. Tipos: estático, **flexible** (se ajusta al volumen real) y base cero. **Variación** $=$ real $-$ presupuesto, descompuesta en precio y cantidad. Indicadores (KPI) y cuadro de mando integral (financiera, clientes, procesos, aprendizaje). **Control interno:** segregación de funciones, autorizaciones, conciliaciones bancarias, arqueos, respaldos.
# 
# **Ejemplo resuelto.** Ventas presupuestadas $50\,000$ vs reales $46\,000$ ($-4000$, desfavorable); costo $30\,000$ vs $29\,000$ ($-1000$, favorable); gastos $12\,000$ vs $13\,500$ ($+1500$, desfavorable). Utilidad: $8000$ presupuestada, $3500$ real.
# 
# ### Conceptos clave
# 
# - presupuesto maestro
# - variación = real − presupuesto
# - presupuesto flexible
# - cuadro de mando integral
# - control interno
# 


presup = {"ventas":50000,"costo":30000,"gastos":12000}
real   = {"ventas":46000,"costo":29000,"gastos":13500}
for k in presup:
    v = real[k]-presup[k]; f = "favorable" if (v>0 and k=="ventas") or (v<0 and k!="ventas") else "desfavorable"
    print(f"{k:8s} presupuesto {presup[k]:6d}  real {real[k]:6d}  variación {v:+6d}  {f}")
print("utilidad presupuestada:", presup["ventas"]-presup["costo"]-presup["gastos"], " real:", real["ventas"]-real["costo"]-real["gastos"])


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ventas   presupuesto  50000  real  46000  variación  -4000  desfavorable
# costo    presupuesto  30000  real  29000  variación  -1000  favorable
# gastos   presupuesto  12000  real  13500  variación  +1500  desfavorable
# utilidad presupuestada: 8000  real: 3500
# ```
# 
# </details>

# ### Ejercicios propuestos
# 1. ¿Qué es una variación desfavorable?
# 2. ¿Qué es la segregación de funciones?
# 3. ¿Qué incluye el cuadro de mando integral?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una que reduce la utilidad frente al presupuesto
# 2. Separar quien autoriza, registra y custodia
# 3. Perspectivas financiera, de clientes, de procesos y de aprendizaje
# 
# </details>
# 
# ### Problema de autoevaluación
# Un presupuesto flexible…
# - A) Es igual al real
# - B) No cambia nunca
# - C) Se ajusta al volumen real de actividad
# - D) Solo incluye ventas
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Compara con el nivel de actividad alcanzado.
# 
# </details>

# ## CT3.4 · Auditoría, ética y contabilidad profesional (visión senior)
# 
# ### Idea intuitiva
# Un contador senior no solo registra: asegura que la información sea confiable, cumple la ley y ayuda a la gerencia a decidir con riesgo controlado.
# 
# ### Desarrollo
# **Auditoría.** Examen independiente de los estados financieros para opinar si son razonables (NIA). Tipos: financiera, de cumplimiento, operativa, forense. Proceso: planificación (riesgos y materialidad), pruebas de controles y sustantivas, evidencia, conclusiones e informe. **Opinión:** limpia, con salvedades, adversa o abstención. **Ética:** integridad, objetividad, competencia, confidencialidad, independencia. También gobierno corporativo y cumplimiento (lavado de activos, tributario, laboral), ERP y consolidación.
# 
# **Evaluación de riesgo (ejemplo).**
# 
# | Área | Riesgo | Prueba |
# |---|---|---|
# | Ingresos | alto (reconocimiento prematuro) | corte de operaciones |
# | Inventarios | medio | toma física y valoración |
# | Cuentas por cobrar | medio | confirmación con clientes |
# | Efectivo | bajo | conciliaciones bancarias |
# 
# #### 💬 Conversación de estudio: «Leer los números»
# 
# **Gerente Patricia:** Vendo 100 unidades a 10 USD y mi costo variable es 6. ¿Cuánto debo vender para no perder?
# 
# **Analista Joaquín:** Punto de equilibrio = costos fijos / (precio − costo variable). Si los fijos son 200, 200 / 4 = 50 unidades.
# 
# **Patricia:** ¿Y cómo sé si estoy sano financieramente?
# 
# **Joaquín:** Con razones: liquidez, endeudamiento y rentabilidad. Y un presupuesto compara lo planeado con lo real para corregir a tiempo, con ética y transparencia.
# 
# ### Resultados y fórmulas
# 
# - NIA
# - materialidad
# - riesgo de auditoría
# - opinión limpia / con salvedades / adversa
# - ética
# - ERP
# - consolidación
# 

# ### Otro ejemplo
# 
# Evaluación de riesgo (ejemplo):
# • Ingresos: riesgo alto (reconocimiento prematuro) → pruebas de corte de operaciones
# • Inventarios: riesgo medio → toma física + valoración
# • Cuentas por cobrar: riesgo medio → confirmaciones con clientes
# • Efectivo: riesgo bajo → conciliaciones bancarias

# ### Ejercicios propuestos
# 1. ¿Qué es la materialidad?
# 2. ¿Qué es una auditoría forense?
# 3. ¿Qué principios éticos rigen a un contador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El umbral de importancia relativa de un error
# 2. Una investigación de fraudes con fines legales
# 3. Integridad, objetividad, competencia, confidencialidad e independencia
# 
# </details>
# 
# ### Problema de autoevaluación
# ¿Qué tipo de opinión indica que los estados no son confiables?
# - A) Con salvedades menores
# - B) Adversa
# - C) Sin opinión
# - D) Limpia
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los estados contienen errores materiales generalizados.
# 
# </details>
