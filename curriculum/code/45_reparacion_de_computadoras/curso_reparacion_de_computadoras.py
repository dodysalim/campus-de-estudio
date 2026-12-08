#!/usr/bin/env python
# coding: utf-8

# # Reparación de Computadoras
# 
# Del manejo seguro y los componentes al método de diagnóstico, fuentes de poder, placa base y BIOS, procesador y enfriamiento, memoria y almacenamiento, recuperación de datos, portátiles, sistema operativo, redes, seguridad y servicio profesional.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **PC1**: 1. Seguridad, ESD y herramientas; 2. Las partes de la computadora y cómo se conectan; 3. Método de diagnóstico: de lo simple a lo complejo
# - **PC2**: 1. La fuente de poder y el cálculo de potencia; 2. Placa base, BIOS/UEFI y pila CMOS; 3. Procesador, enfriamiento y pasta térmica
# - **PC3**: 1. Memoria RAM; 2. Discos HDD y SSD, y su estado de salud; 3. Recuperación de datos y clonado
# - **PC4**: 1. Portátiles: batería, pantalla y teclado; 2. Instalación y recuperación del sistema operativo; 3. Controladores, rendimiento y mantenimiento del sistema
# - **PC5**: 1. Redes básicas: IP, máscara y puerta de enlace; 2. Malware, seguridad y buenas prácticas; 3. El servicio profesional: presupuesto y atención al cliente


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


# # Bloque PC1

# ## PC1.1 · Seguridad, ESD y herramientas
# 
# ### Explicado fácil
# Antes de abrir una computadora: desconéctala, descarga la electricidad estática y ordena los tornillos. Un descuido puede dañar una pieza o a ti.
# 
# ### Desarrollo
# **Abrir con seguridad.** Una descarga estática que ni sientes (menos de 3000 V) puede dañar un chip. Una fuente de poder o una pantalla guardan alta tensión aunque estén apagadas.
# 
# **Antes de abrir**
# 
# 1. Apaga, desconecta de la corriente y retira la batería del portátil.
# 2. Pulsa el botón de encendido unos segundos para descargar.
# 3. Usa pulsera antiestática o toca el chasis metálico.
# 4. Trabaja sobre una mesa limpia y no conductora.
# 5. Respalda o protege los datos del cliente.
# 6. Fotografía los cables y ordena los tornillos.
# 
# **Nunca** abras la fuente de poder, el monitor ni una batería. Si una batería está hinchada, deja de usarla y recíclala en un punto autorizado.
# 
# **Herramientas básicas:** destornilladores de precisión (Phillips, Torx), pinzas, espátulas de plástico, pulsera antiestática, brocha, multímetro, probador de fuentes, alcohol isopropílico, pasta térmica y cajas para tornillos.
# 
# ### Fórmulas y reglas
# 
# ```
# ESD: pulsera antiestática, desconectar, no abrir la fuente
# ```
# 

# ### Otro ejemplo
# 
# ```
# Lista antes de abrir un equipo:
# □ Apagar, desconectar de la corriente y retirar la batería
# □ Descargar la estática (pulsera o tocar el chasis)
# □ Respaldar o proteger los datos del cliente
# □ Fotografiar la conexión de cables y tornillos
# □ Ordenar los tornillos por zona
# □ Nunca abrir la fuente de poder ni la pantalla CRT/LCD si no estás capacitado
# ```

# ### Ejercicios
# 1. ¿Qué se usa para prevenir la ESD?
# 2. ¿Se debe abrir una fuente de poder sin capacitación?
# 3. ¿Qué se hace antes de reparar para cuidar los datos?
# 4. ¿Qué riesgo tiene una batería de litio hinchada?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Pulsera antiestática o tocar el chasis
# 2. No
# 3. Respaldarlos
# 4. Incendio
# 
# </details>
# 
# ### Pregunta de práctica
# La descarga electrostática (ESD) puede…
# - A) Mejorar el rendimiento
# - B) Limpiar el polvo
# - C) Aumentar la memoria
# - D) Dañar componentes sin que se note
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Un chip puede dañarse con una chispa que ni sientes.
# 
# </details>

# ## PC1.2 · Las partes de la computadora y cómo se conectan
# 
# ### Explicado fácil
# Una computadora es un conjunto de piezas con trabajos distintos: pensar, recordar, guardar y mostrar. Si sabes qué hace cada una, sabes qué revisar.
# 
# ### Desarrollo
# **Qué hace cada pieza.**
# 
# - **Placa base:** conecta todo.
# - **CPU:** ejecuta instrucciones; necesita disipador y pasta térmica.
# - **RAM:** memoria temporal rápida; se borra al apagar.
# - **Disco / SSD:** guarda sistema y archivos de forma permanente.
# - **Fuente de poder:** convierte CA en voltajes continuos (3,3 V, 5 V, 12 V).
# - **GPU:** genera la imagen; puede estar integrada o ser una tarjeta aparte.
# 
# | Pieza | Síntoma de falla |
# |---|---|
# | Fuente | No enciende, se apaga sola |
# | Placa | Sin imagen ni pitidos |
# | CPU | Apagados por temperatura |
# | RAM | Pantallazos azules, reinicios, pitidos |
# | Disco | Lentitud, archivos corruptos, no arranca |
# | GPU | Artefactos o sin video |
# 
# **Conexiones:** SATA (discos), M.2 (SSD NVMe), PCIe (tarjetas), conector de 24 pines (placa) y de 4+4 u 8 pines (CPU).
# 
# ### Fórmulas y reglas
# 
# ```
# CPU
# RAM
# almacenamiento
# PSU
# GPU
# placa base
# ```
# 

# ### Otro ejemplo
# 
# ```
# Pieza          Función                         Síntoma si falla
# -------------  ------------------------------  -----------------------------
# Fuente (PSU)   Da energía                      No enciende / se apaga sola
# Placa base     Conecta todo                    No da imagen ni pitidos
# CPU            Procesa                         Se apaga por temperatura
# RAM            Memoria temporal                Pantallazos, pitidos, reinicios
# Disco/SSD      Guarda datos y sistema          Lentitud, archivos corruptos
# GPU            Imagen                          Artefactos o sin video
# ```

# ### Ejercicios
# 1. ¿Qué convierte la corriente alterna en continua?
# 2. ¿Qué pieza guarda archivos de forma permanente?
# 3. ¿Qué conecta todas las piezas?
# 4. ¿Qué pieza genera la imagen?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La fuente de poder
# 2. Disco duro o SSD
# 3. La placa base
# 4. La tarjeta gráfica
# 
# </details>
# 
# ### Pregunta de práctica
# La memoria RAM es…
# - A) Un disco
# - B) Temporal: se borra al apagar
# - C) Una fuente de poder
# - D) Permanente
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Guarda datos mientras la computadora está encendida.
# 
# </details>

# ## PC1.3 · Método de diagnóstico: de lo simple a lo complejo
# 
# ### Explicado fácil
# Un técnico no cambia piezas al azar: pregunta, observa, prueba y descarta, empezando por lo más barato y probable.
# 
# ### Desarrollo
# **Del síntoma a la causa.** Un buen técnico no «prueba piezas»: pregunta, observa y descarta.
# 
# 1. **Escucha:** ¿qué pasó?, ¿cuándo empezó?, ¿hubo golpe, líquido o un cambio reciente?
# 2. **Lo evidente:** cable, regleta, interruptor de la fuente, cable de video.
# 3. **Observa:** luces, ruidos, olor a quemado.
# 4. **Configuración mínima:** CPU, una RAM, video integrado, sin periféricos. Añade de a una pieza.
# 5. **Pieza buena conocida:** sustituye para confirmar.
# 6. **Documenta.**
# 
# **POST:** al encender, la placa se autocomprueba y avisa con pitidos o luces. Los códigos dependen del fabricante: consulta el manual.
# 
# ```
# ¿Enciende algo (luces, ventiladores)?
#   No → cable, regleta, interruptor de la fuente, fuente, botón
#   Sí → ¿hay imagen?
#         No → cable de video, RAM, GPU, CPU
#         Sí → ¿arranca el sistema?
#               No → disco, sistema operativo, RAM
#               Sí → rendimiento, drivers, virus, temperatura
# ```
# 
# #### 💬 Conversación de estudio: «No enciende»
# 
# **Clienta Marta:** Mi computadora ya no enciende. Ayer funcionaba.
# 
# **Técnico Óscar:** ¿Se apagó de golpe o se fue la luz?
# 
# **Marta:** Hubo un apagón y luego no encendió.
# 
# **Óscar:** Primero lo simple: ¿la regleta tiene luz? ¿El interruptor de atrás de la fuente está en I?
# 
# **Marta:** La regleta no tiene luz.
# 
# **Óscar:** Probablemente la regleta quedó dañada por el pico. Conecto la computadora directo a la pared… enciende. La computadora está bien; lo que falló fue la regleta.
# 
# **Marta:** ¡Qué alivio! ¿No necesito cambiar la fuente?
# 
# **Óscar:** No por ahora. Te recomiendo una regleta con protección o un UPS: un pico de tensión puede quemar la fuente la próxima vez.
# 
# ### Fórmulas y reglas
# 
# ```
# Preguntar → revisar lo simple → configuración mínima → sustituir piezas conocidas → documentar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Árbol rápido:
# ¿Enciende algo (luces, ventiladores)?
#   No → cable, regleta, interruptor de la fuente, fuente, botón
#   Sí → ¿hay imagen?
#        No → cable de video, RAM, tarjeta gráfica, CPU
#        Sí → ¿arranca el sistema?
#             No → disco, sistema operativo, RAM
#             Sí → rendimiento, drivers, virus, temperatura
# ```

# ### Ejercicios
# 1. ¿Qué es el POST?
# 2. ¿Qué es una configuración mínima?
# 3. ¿Qué se hace antes de cambiar una pieza?
# 4. ¿Qué se documenta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El autodiagnóstico de la placa al encender
# 2. Probar con las piezas esenciales
# 3. Descartar con una pieza buena conocida
# 4. Síntomas, pruebas y resultados
# 
# </details>
# 
# ### Pregunta de práctica
# El primer paso de un diagnóstico es…
# - A) Formatear
# - B) Escuchar al cliente y revisar lo evidente
# - C) Comprar una fuente
# - D) Cambiar la placa
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Muchos problemas son cables sueltos o configuraciones.
# 
# </details>

# # Bloque PC2

# ## PC2.1 · La fuente de poder y el cálculo de potencia
# 
# ### Explicado fácil
# Si la fuente es débil o mala, todo falla de forma extraña. Se elige por potencia, calidad y conectores.
# 
# ### Desarrollo
# **La fuente de poder.** Convierte 110/220 V de la pared en 12, 5 y 3,3 V. Las piezas que más chupan son CPU y GPU, por el riel de 12 V.
# 
# **Cómo elegirla**
# 
# 1. Suma el consumo estimado: CPU, GPU, placa, discos, ventiladores.
# 2. Multiplica por unos 1,3 para dejar margen.
# 3. Elige buena eficiencia (80 PLUS) y los conectores necesarios.
# 
# Ejemplo: $105+200+60+16+12=393\ \text{W}$ → $393\cdot1{,}3\approx511\ \text{W}$ → conviene una de 650 W.
# 
# **Eficiencia:** si entrega 400 W con 88 %, de la pared toma $400/0{,}88\approx455\ \text{W}$.
# 
# **Falla de fuente:** apagados, reinicios, no enciende, olor a quemado, ruidos. Pruébala con probador o cambiándola por una buena. **No la abras.**
# 
# ### Sintaxis clave
# 
# ```
# P_fuente ≥ 1,3·ΣP
# eficiencia = P_salida/P_entrada
# ```
# 


cpu, gpu, placa, discos, ventiladores = 105, 200, 60, 2*8, 4*3
total = cpu+gpu+placa+discos+ventiladores
print("Consumo estimado:", total, "W")
print("Fuente recomendada (×1.3):", round(total*1.3), "W → compra de", 650 if total*1.3<650 else 750, "W")
salida, eficiencia = 400, 0.88
print("Con 88 % de eficiencia, de la pared toma", round(salida/eficiencia), "W")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Consumo estimado: 393 W
# Fuente recomendada (×1.3): 511 W → compra de 650 W
# Con 88 % de eficiencia, de la pared toma 455 W
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué voltaje alimenta sobre todo a CPU y GPU?
# 2. ¿Qué certificación indica eficiencia?
# 3. ¿Se debe abrir una fuente?
# 4. ¿Qué protege de cortes y picos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. 12 V
# 2. 80 PLUS
# 3. No
# 4. Una regleta con protección o un UPS
# 
# </details>
# 
# ### Pregunta de práctica
# Al elegir una fuente conviene dejar un margen porque…
# - A) Consume menos
# - B) Es más bonita
# - C) Los picos de consumo y el envejecimiento
# - D) Pesa más
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La fuente rinde mejor y dura más si no trabaja al límite.
# 
# </details>

# ## PC2.2 · Placa base, BIOS/UEFI y pila CMOS
# 
# ### Explicado fácil
# La placa es el esqueleto: define qué CPU, RAM y discos puedes usar. La BIOS/UEFI es el programa que la despierta.
# 
# ### Desarrollo
# **Placa base y BIOS/UEFI.** La placa fija qué CPU, RAM y discos puedes usar. La BIOS/UEFI es el programa que la inicia: se entra con una tecla (Supr, F2, F10 o Esc según marca).
# 
# **Qué se configura:** orden de arranque, modo SATA (AHCI), Secure Boot, virtualización, perfil XMP de la RAM, temperaturas.
# 
# **La pila CMOS (CR2032, 3 V)** guarda hora y configuración. Si la fecha vuelve sola a 2000 o 2010, cámbiala.
# 
# | Síntoma | Causa probable | Acción |
# |---|---|---|
# | No arranca desde USB | Orden de arranque | Cambiarlo en la BIOS |
# | No ve el disco al instalar | Modo RAID/Intel RST | Cambiar a AHCI o cargar driver |
# | Pitidos | Error de POST | Manual: RAM, video |
# | Condensadores hinchados | Placa dañada | Reparar o cambiar placa |
# 
# **Precaución:** una actualización de BIOS interrumpida puede inutilizar la placa. Hazla solo si es necesaria, con UPS y siguiendo al fabricante.
# 
# ### Fórmulas y reglas
# 
# ```
# BIOS/UEFI
# pila CR2032
# jumper CLR_CMOS
# cuidado al actualizar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Síntoma                                  Causa probable            Acción
# ---------------------------------------  ------------------------  --------------------------
# Fecha y hora vuelven a 2000 / 2010       Pila CMOS agotada         Cambiar CR2032
# No arranca desde el USB                  Orden de arranque         Cambiarlo en la BIOS/UEFI
# Se instala Windows pero no ve el disco   Modo SATA / RAID          Cambiar a AHCI o cargar driver
# Pitidos al encender                      Error de POST             Ver manual: RAM, video
# Condensadores hinchados                  Placa dañada              Reparar/cambiar la placa
# ```

# ### Ejercicios
# 1. ¿Cómo se entra a la BIOS?
# 2. ¿Qué síntoma da una pila CMOS agotada?
# 3. ¿Qué es el jumper CLR_CMOS?
# 4. ¿Qué riesgo tiene actualizar la BIOS?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Con una tecla al encender (Supr, F2, F10, Esc)
# 2. La fecha y hora se pierden
# 3. Un puente para restablecer la BIOS
# 4. Un corte de energía puede dañar la placa
# 
# </details>
# 
# ### Pregunta de práctica
# La pila CMOS sirve para…
# - A) Mejorar la imagen
# - B) Alimentar el disco
# - C) Guardar la hora y configuración de la BIOS
# - D) Enfriar el CPU
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Es una pila de botón CR2032 de 3 V.
# 
# </details>

# ## PC2.3 · Procesador, enfriamiento y pasta térmica
# 
# ### Explicado fácil
# El procesador genera calor; si no sale, se ralentiza o se apaga para protegerse. La pasta térmica llena los huecos microscópicos entre el chip y el disipador.
# 
# ### Desarrollo
# **Procesador y temperatura.** El CPU convierte casi toda su energía en calor. Si no sale, el procesador **baja su velocidad** (throttling) o se apaga a unos 90–100 °C.
# 
# **Modelo sencillo:** $T_{CPU}=T_{amb}+P\cdot R$. Con 95 W y 25 °C ambiente: enfriador limpio ($R=0{,}35$ K/W) → 58 °C; con polvo y pasta seca ($R=0{,}80$) → 101 °C.
# 
# **Cambio de pasta térmica**
# 
# 1. Apaga y desconecta.
# 2. Retira el disipador y limpia ambas superficies con alcohol isopropílico.
# 3. Pon una gota pequeña (como un grano de arroz) en el centro.
# 4. Asienta el disipador con presión pareja y aprieta en cruz.
# 5. Prueba temperaturas en reposo y con carga.
# 
# Instalar un CPU: alinea el triángulo del chip con el socket y baja sin forzar. Nunca dobles pines.
# 
# #### 💬 Conversación de estudio: «Se apaga sola»
# 
# **Cliente Julián:** Mi PC se apaga sola cuando juego.
# 
# **Técnica Natalia:** ¿Se apaga de golpe o primero se pone lenta?
# 
# **Julián:** Se pone lenta y los ventiladores suenan como avión.
# 
# **Natalia:** Eso apunta a temperatura. Abro el equipo: el disipador está lleno de polvo y la pasta se ve seca y dura.
# 
# **Julián:** ¿Y la fuente no será?
# 
# **Natalia:** También puede ser, pero primero lo más barato y probable. Limpio, cambio la pasta y mido: antes llegaba a 100 °C; ahora 72 °C bajo carga.
# 
# **Julián:** ¿Entonces era temperatura?
# 
# **Natalia:** Sí. Si se siguiera apagando con buena temperatura, probaría la fuente y la RAM. Siempre descartar en orden.
# 
# ### Sintaxis clave
# 
# ```
# ΔT = T_CPU − T_ambiente
# R_térmica = ΔT/P
# ```
# 


P = 95        # W disipados por el CPU
T_amb = 25
R_bueno, R_polvo = 0.35, 0.80     # K/W del conjunto disipador+aire
print("T con enfriador limpio:", round(T_amb+P*R_bueno), "°C")
print("T con polvo/pasta seca:", round(T_amb+P*R_polvo), "°C → throttling")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# T con enfriador limpio: 58 °C
# T con polvo/pasta seca: 101 °C → throttling
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el throttling?
# 2. ¿Con qué se limpia la pasta vieja?
# 3. ¿Cuánta pasta se pone?
# 4. ¿Qué causa el polvo en un disipador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Que el procesador baja la velocidad por temperatura
# 2. Con alcohol isopropílico
# 3. Una pequeña gota del tamaño de un grano de arroz
# 4. Peor enfriamiento y sobrecalentamiento
# 
# </details>
# 
# ### Pregunta de práctica
# La pasta térmica sirve para…
# - A) Aumentar la RAM
# - B) Pegar el disipador
# - C) Mejorar la transferencia de calor entre el chip y el disipador
# - D) Aislar el CPU
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Llena los huecos microscópicos entre las superficies.
# 
# </details>

# # Bloque PC3

# ## PC3.1 · Memoria RAM
# 
# ### Explicado fácil
# La RAM es la mesa de trabajo del procesador: más RAM, más cosas abiertas a la vez; pero una RAM defectuosa hace fallar todo.
# 
# ### Desarrollo
# **RAM.** Es la mesa de trabajo del procesador. DDR3, DDR4 y DDR5 **no son intercambiables** (la muesca está en lugares distintos). En portátiles se usa el formato más corto, SO-DIMM.
# 
# **Ancho de banda** de un canal de 64 bits: $MT/s\cdot8\ \text{bytes}$. DDR4-3200: $3200\cdot8=25{,}6\ \text{GB/s}$; en doble canal, $51{,}2\ \text{GB/s}$. Por eso se ponen dos módulos iguales en las ranuras que indica el manual.
# 
# **Capacidad orientativa:** 8 GB ofimática, 16 GB uso general, 32 GB o más edición y máquinas virtuales.
# 
# **Fallas de RAM:** pantallazos azules, reinicios, pitidos, archivos corruptos. Pruebas: MemTest86 o el diagnóstico de Windows, módulo por módulo y ranura por ranura.
# 
# ### Sintaxis clave
# 
# ```
# Ancho de banda = MT/s × 8 bytes × canales
# ```
# 


mts = 3200
bw1 = mts*8/1000       # GB/s, un canal de 64 bits
print("DDR4-3200, un canal:", bw1, "GB/s")
print("Doble canal:", bw1*2, "GB/s")
print("Con 4 módulos de 8 GB:", 4*8, "GB")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# DDR4-3200, un canal: 25.6 GB/s
# Doble canal: 51.2 GB/s
# Con 4 módulos de 8 GB: 32 GB
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Se puede poner DDR4 en una ranura DDR3?
# 2. ¿Qué formato de RAM usan los portátiles?
# 3. ¿Qué programa prueba la RAM?
# 4. ¿Qué síntomas da la RAM defectuosa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. No
# 2. SO-DIMM
# 3. MemTest86
# 4. Pantallazos azules y reinicios
# 
# </details>
# 
# ### Pregunta de práctica
# Dos módulos iguales en doble canal…
# - A) Duplican el ancho de banda
# - B) Reducen la memoria
# - C) Ocupan menos espacio
# - D) Aumentan el disco
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cada canal añade 64 bits de ancho.
# 
# </details>

# ## PC3.2 · Discos HDD y SSD, y su estado de salud
# 
# ### Explicado fácil
# El disco guarda tu sistema y tus archivos. El SSD es mucho más rápido; el HDD es barato por GB, pero frágil si se golpea.
# 
# ### Desarrollo
# **HDD y SSD.**
# 
# | | HDD | SSD SATA | SSD NVMe |
# |---|---|---|---|
# | Velocidad típica | 80–160 MB/s | hasta ~550 MB/s | 1500–7000+ MB/s |
# | Golpes | Frágil | Resistente | Resistente |
# | Precio por GB | Bajo | Medio | Medio–alto |
# 
# **SMART** es el autodiagnóstico del disco. Si CrystalDiskInfo marca «precaución» o «malo», respalda ya.
# 
# **Señales de un HDD que muere:** clics repetidos, lentitud extrema, archivos que no abren. Un SSD falla a menudo de golpe, sin avisar.
# 
# **Regla 3-2-1:** tres copias, en dos tipos de medio, una fuera del lugar.
# 
# ### Fórmulas y reglas
# 
# ```
# SMART
# GPT/MBR
# NTFS
# regla de respaldo 3-2-1
# ```
# 

# ### Otro ejemplo
# 
# ```
# Característica      HDD                  SSD SATA          SSD NVMe
# ------------------  -------------------  ----------------  -----------------
# Velocidad típica    80–160 MB/s          Hasta ~550 MB/s   1500–7000+ MB/s
# Golpes              Frágil               Resistente        Resistente
# Precio por GB       Bajo                 Medio             Medio–alto
# Ruido               Sí                   No                No
# ```

# ### Ejercicios
# 1. ¿Qué es SMART?
# 2. ¿Qué sistema de particiones usa UEFI?
# 3. ¿Qué es la regla 3-2-1?
# 4. ¿Cuál es más sensible a los golpes, el HDD o el SSD?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El autodiagnóstico del disco
# 2. GPT
# 3. 3 copias, 2 medios, 1 fuera del sitio
# 4. El HDD
# 
# </details>
# 
# ### Pregunta de práctica
# Un disco duro que hace 'clic clic' repetido indica…
# - A) Que está nuevo
# - B) Que necesita pasta térmica
# - C) Que sobra RAM
# - D) Posible falla mecánica: respaldar de inmediato
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Es una señal clásica de cabezales dañados.
# 
# </details>

# ## PC3.3 · Recuperación de datos y clonado
# 
# ### Explicado fácil
# Cuando un disco falla, lo primero es no empeorarlo: dejar de usarlo y trabajar sobre una copia.
# 
# ### Desarrollo
# **Recuperar sin empeorar.**
# 
# 1. **Deja de usar el disco**: cada escritura puede pisar lo que quieres recuperar.
# 2. **Clona** el disco sector por sector a otro y trabaja sobre la copia.
# 3. En un **archivo borrado**, un programa de recuperación puede hallarlo si no se sobrescribió (en SSD con TRIM, es mucho más difícil).
# 4. **Disco con clics o que no gira:** apágalo; solo un laboratorio especializado puede ayudar.
# 5. **Disco cifrado:** sin la clave de recuperación, no hay datos.
# 6. Verifica lo recuperado antes de entregarlo.
# 
# **Honestidad:** nunca prometas recuperar el 100 %.
# 
# **Cambio de HDD a SSD:** conecta el SSD con adaptador, clona con un programa fiable, apaga, cambia el disco y arranca.
# 
# #### 💬 Conversación de estudio: «Las fotos de la boda»
# 
# **Clienta Daniela:** Mi disco externo dejó de funcionar y tiene las fotos de mi boda. Hace «clic, clic».
# 
# **Técnico Ricardo:** Suéltalo, no lo conectes más. Cada vez que gira puede dañar más los platos.
# 
# **Daniela:** Pero ya lo probé varias veces, ¿no puedes arreglarlo tú?
# 
# **Ricardo:** No te voy a prometer nada. Con clics repetidos puede haber cabezales dañados y eso se trata en laboratorio con sala limpia, no con un destornillador en mi mesa. Abrirlo aquí lo empeoraría.
# 
# **Daniela:** ¿Y yo qué hago?
# 
# **Ricardo:** Llévalo a un laboratorio de recuperación, cuéntales el síntoma y pide un presupuesto. Y desde ahora, la regla 3-2-1: tus fotos en tres copias, en dos medios, una fuera de casa.
# 
# ### Fórmulas y reglas
# 
# ```
# Dejar de usar → clonar → recuperar sobre la copia → verificar
# ```
# 

# ### Otro ejemplo
# 
# ```
# Caso                       Qué hacer
# -------------------------  -------------------------------------------------
# Archivo borrado            Dejar de escribir en el disco; programa de recuperación
# Disco con errores SMART    Clonar ya a otro disco; después reparar
# Disco que hace clics       Apagar; laboratorio especializado
# Cambio HDD → SSD           Clonar, verificar, cambiar y arrancar
# Disco cifrado              Buscar la clave de recuperación primero
# ```

# ### Ejercicios
# 1. ¿Por qué se debe dejar de usar el disco?
# 2. ¿Qué se hace con un disco que hace clics?
# 3. ¿Se puede prometer recuperar todo?
# 4. ¿Qué necesitas si el disco está cifrado con BitLocker?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para no sobrescribir los datos
# 2. Apagarlo y llevarlo a un laboratorio
# 3. No
# 4. La clave de recuperación
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de intentar recuperar datos de un disco con fallas conviene…
# - A) Hacer una imagen o clon y trabajar sobre la copia
# - B) Seguir usándolo
# - C) Formatearlo
# - D) Golpearlo suavemente
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Cada intento sobre el original puede empeorarlo.
# 
# </details>

# # Bloque PC4

# ## PC4.1 · Portátiles: batería, pantalla y teclado
# 
# ### Explicado fácil
# El portátil es una computadora apretada: poco espacio, mucho calor y piezas específicas de cada modelo.
# 
# ### Desarrollo
# **Portátiles.**
# 
# **Batería.** Se mide en Wh. Autonomía ≈ Wh ÷ consumo. Una de 56 Wh dura 7 h leyendo (8 W), 3,7 h en oficina (15 W) y 1,6 h jugando (35 W). Si hoy entrega 38 Wh, su salud es $38/56=68\ \%$.
# 
# **Hinchada:** deja de usarla, no la perfores, recíclala.
# 
# **Cargador:** voltaje y potencia iguales a la etiqueta; uno equivocado daña la placa.
# 
# **¿Pantalla o placa?** Conecta un monitor externo: si hay imagen, falla la pantalla o su cable; si no, la placa o la RAM.
# 
# **Desarmado:** busca la guía del modelo, desconecta primero la batería, fotografía y ordena los tornillos (varían de largo). Las cintas planas (FFC) se sueltan levantando su seguro, no tirando.
# 
# ### Sintaxis clave
# 
# ```
# Autonomía (h) = Wh / W
# ciclos de carga
# ```
# 


wh = 56
for w, uso in [(8,"lectura"), (15,"oficina"), (35,"juegos")]:
    print(uso, ":", round(wh/w,1), "horas")
cap_actual, cap_diseno = 38, 56
print("Salud de la batería:", round(cap_actual/cap_diseno*100), "%")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# lectura : 7.0 horas
# oficina : 3.7 horas
# juegos : 1.6 horas
# Salud de la batería: 68 %
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿En qué unidad se mide la capacidad de una batería?
# 2. ¿Cómo se sabe si falla la pantalla o la placa?
# 3. ¿Qué se verifica en un cargador de reemplazo?
# 4. ¿Qué se desconecta antes de abrir un portátil?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En vatios-hora (Wh)
# 2. Conectando un monitor externo
# 3. Voltaje y potencia iguales a la etiqueta
# 4. La batería
# 
# </details>
# 
# ### Pregunta de práctica
# Una batería de portátil hinchada…
# - A) Es peligrosa: se deja de usar y se recicla
# - B) Es normal
# - C) Mejora con carga
# - D) Se perfora para liberar gas
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Riesgo de incendio; no se perfora.
# 
# </details>

# ## PC4.2 · Instalación y recuperación del sistema operativo
# 
# ### Explicado fácil
# Instalar el sistema es como reconstruir la casa: primero respaldas lo que quieres conservar.
# 
# ### Desarrollo
# **Instalar el sistema.**
# 
# 1. **Respalda** datos y claves.
# 2. Crea un **USB de instalación** desde el sitio oficial del sistema, en otra computadora.
# 3. Entra a la BIOS/UEFI o al menú de arranque y arranca desde el USB.
# 4. **Particiona con cuidado**: la instalación limpia borra la partición elegida. Confirma que es el disco correcto.
# 5. Espera la copia y reinicios; crea el usuario.
# 6. Instala **actualizaciones y controladores** del fabricante.
# 7. Restaura datos y programas.
# 
# **Recuperación:** reparación de inicio, restaurar sistema, restablecer conservando archivos, modo seguro.
# 
# **Alternativa:** un Linux ligero revive equipos viejos. Usa siempre software con licencia legal.
# 
# ### Fórmulas y reglas
# 
# ```
# Respaldar → USB oficial → instalar → controladores → actualizar → restaurar datos
# ```
# 

# ### Otro ejemplo
# 
# ```
# Problema                              Primer intento
# ------------------------------------  -----------------------------------
# No arranca el sistema                 Reparación de inicio / modo seguro
# Sistema lento tras instalar programa  Desinstalar / restaurar sistema
# Virus persistente                     Escaneo sin conexión / reinstalar
# Disco nuevo sin sistema               Instalación limpia desde USB
# Olvidó la contraseña                  Opciones de recuperación de la cuenta
# ```

# ### Ejercicios
# 1. ¿Qué se crea para instalar desde cero?
# 2. ¿Qué tabla de particiones usa un equipo UEFI?
# 3. ¿Qué opción conserva los archivos al restablecer?
# 4. ¿Para qué sirve el modo seguro?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un USB de instalación
# 2. GPT
# 3. Restablecer conservando mis archivos
# 4. Para arrancar con lo mínimo y diagnosticar
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de reinstalar el sistema hay que…
# - A) Cambiar la pantalla
# - B) Apagar el router
# - C) Respaldar los datos
# - D) Comprar RAM
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. La instalación limpia puede borrar todo.
# 
# </details>

# ## PC4.3 · Controladores, rendimiento y mantenimiento del sistema
# 
# ### Explicado fácil
# Una computadora lenta rara vez necesita piezas nuevas: muchas veces solo necesita limpieza, menos programas al inicio o un SSD.
# 
# ### Desarrollo
# **Rendimiento y mantenimiento.**
# 
# - **Administrador de dispositivos:** un signo de exclamación amarillo = falta un driver.
# - **Administrador de tareas:** muestra qué consume CPU, memoria, disco y red.
# - **Inicio:** desactiva lo que no necesitas.
# - **Espacio libre:** deja 15–20 %.
# - **Desfragmentar:** solo HDD, nunca SSD.
# - **Mejoras reales:** SSD (la más notable), más RAM, limpieza y pasta.
# - **Evita** «optimizadores milagrosos».
# 
# **Mantenimiento preventivo** cada 6–12 meses: limpieza física, actualizaciones, copias de seguridad y revisión del antivirus.
# 
# #### 💬 Conversación de estudio: «Está muy lenta»
# 
# **Cliente Héctor:** Mi laptop tarda cinco minutos en arrancar. ¿Compro otra?
# 
# **Técnica Paula:** Primero miremos. Abro el Administrador de tareas: el disco está al 100 % al encender y tienes 14 programas de inicio.
# 
# **Héctor:** ¿Eso es grave?
# 
# **Paula:** Es un HDD viejo con mucha carga. Desactivo lo innecesario, miro SMART… el estado es bueno. Con un SSD de 480 GB y 8 GB de RAM arrancaría en menos de un minuto.
# 
# **Héctor:** ¿Cuánto cuesta?
# 
# **Paula:** Unos 63 dólares con instalación y clonado, frente a unos 250 de una laptop nueva. Hago antes un respaldo.
# 
# **Héctor:** Entonces no hay que cambiarla.
# 
# **Paula:** No. A veces la mejor reparación es la más barata.
# 
# ### Fórmulas y reglas
# 
# ```
# Administrador de tareas
# programas de inicio
# SSD
# RAM
# limpieza
# ```
# 

# ### Otro ejemplo
# 
# ```
# Síntoma                         Revisar primero                            Mejora típica
# ------------------------------  -----------------------------------------  ------------------------
# Arranque lento                  Programas de inicio, disco al 100 %        SSD
# Muchas pestañas lentas          RAM disponible                             Ampliar a 16 GB
# Ventiladores a tope             Polvo, pasta, procesos pesados             Limpieza y pasta
# Sin sonido / wifi               Drivers                                    Instalar el del fabricante
# Disco lleno                     Archivos grandes y temporales              Liberar o ampliar
# ```

# ### Ejercicios
# 1. ¿Qué indica un signo de exclamación amarillo en el Administrador de dispositivos?
# 2. ¿Se desfragmenta un SSD?
# 3. ¿Dónde se ve qué consume recursos?
# 4. ¿De dónde se bajan los drivers?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Falta o falla un controlador
# 2. No
# 3. En el Administrador de tareas
# 4. Del sitio del fabricante
# 
# </details>
# 
# ### Pregunta de práctica
# La mejora más notable en un equipo viejo con HDD suele ser…
# - A) Cambiar la regleta
# - B) Cambiar el teclado
# - C) Cambiar a un SSD
# - D) Comprar un mouse
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El almacenamiento rápido acelera arranque y programas.
# 
# </details>

# # Bloque PC5

# ## PC5.1 · Redes básicas: IP, máscara y puerta de enlace
# 
# ### Explicado fácil
# Para que dos equipos hablen en una red necesitan direcciones: una IP, una máscara y la puerta de enlace hacia internet.
# 
# ### Desarrollo
# **Redes.** Una IP identifica al equipo (192.168.1.20); la máscara (255.255.255.0 = /24) dice cuál parte es la red; la **puerta de enlace** es el router; el **DNS** traduce nombres a IP; el **DHCP** reparte direcciones.
# 
# Una red /24 tiene $2^{8}-2=254$ equipos utilizables. Rangos privados: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.
# 
# **IP 169.254.x.x:** el equipo no consiguió DHCP.
# 
# **Diagnóstico en capas**
# 
# 1. Cable y luces; Wi-Fi activado.
# 2. `ping` al router (la red local).
# 3. `ping 8.8.8.8` (salida a internet).
# 4. `ping` a un nombre (DNS).
# 5. Reiniciar equipo y router.
# 
# **Wi-Fi:** 2,4 GHz alcanza más; 5 GHz va más rápido. Usa WPA2/WPA3 con clave larga y cambia la del router de fábrica.
# 
# ### Sintaxis clave
# 
# ```
# Hosts utilizables = 2^(32 − prefijo) − 2
# ```
# 


# Ejemplo local RFC 1918; no se contacta ningún equipo.
# RFC 1918 local example; no device is contacted.
import ipaddress
r = ipaddress.ip_network("192.168.1.0/24")
print("Red:", r, "| máscara:", r.netmask)
print("Equipos utilizables:", r.num_addresses-2)
ip = ipaddress.ip_address("192.168.1.20")
print(ip, "pertenece a la red:", ip in r, "| es privada:", ip.is_private)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Red: 192.168.1.0/24 | máscara: 255.255.255.0
# Equipos utilizables: 254
# 192.168.1.20 pertenece a la red: True | es privada: True
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace el DNS?
# 2. ¿Qué comando prueba la comunicación?
# 3. ¿Qué banda tiene más alcance, 2,4 GHz o 5 GHz?
# 4. ¿Qué seguridad Wi-Fi se recomienda?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Traduce nombres a direcciones IP
# 2. ping
# 3. 2,4 GHz
# 4. WPA2 o WPA3
# 
# </details>
# 
# ### Pregunta de práctica
# Una IP que empieza en 169.254 indica que…
# - A) No se obtuvo dirección por DHCP
# - B) Hay internet perfecto
# - C) Es de otro país
# - D) Es una dirección pública
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Es una dirección automática de enlace local por falta de DHCP.
# 
# </details>

# ## PC5.2 · Malware, seguridad y buenas prácticas
# 
# ### Explicado fácil
# Muchos 'problemas de la computadora' son virus, publicidad o engaños. La mejor protección es el hábito, no solo el antivirus.
# 
# ### Desarrollo
# **Malware y hábitos.**
# 
# | Señal | Causa probable | Acción |
# |---|---|---|
# | Ventanas emergentes | Adware | Quitar extensiones y programas |
# | Archivos con extensión rara y nota de rescate | Ransomware | Aislar, restaurar copia |
# | Correo que pide tu clave | Phishing | No abrir ni responder |
# | Llamada «de soporte técnico» | Estafa | Colgar, no dar acceso remoto |
# 
# **Respuesta ante infección:** desconecta de la red, arranca en modo seguro, escanea con antivirus actualizado, desinstala lo sospechoso, cambia las contraseñas **desde otro equipo limpio** y, si hay duda, respalda y reinstala.
# 
# **Prevención:** actualizaciones al día, copias desconectadas, contraseñas únicas con un gestor, doble factor, usuario sin permisos de administrador en el uso diario y desconfiar de adjuntos y enlaces inesperados.
# 
# ### Fórmulas y reglas
# 
# ```
# Aislar → escanear → limpiar → cambiar claves → respaldar y prevenir
# ```
# 

# ### Otro ejemplo
# 
# ```
# Señal                              Probable causa            Qué hacer
# ---------------------------------  ------------------------  ---------------------------
# Ventanas emergentes por todos     Adware                    Quitar extensiones y programas
# Archivos con extensión extraña    Ransomware                Aislar el equipo, restaurar copia
# Correo pidiendo la clave          Phishing                  No abrir; reportar
# Navegador con otra página de inicio  Secuestro de navegador  Restablecer navegador, escanear
# Llamada 'de Microsoft'            Estafa de soporte         Colgar; no dar acceso remoto
# ```

# ### Ejercicios
# 1. ¿Qué es el phishing?
# 2. ¿Qué se hace primero ante una infección?
# 3. ¿Qué protege mejor las cuentas, además de la clave?
# 4. ¿Sirve un solo antivirus sin buenos hábitos?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Engaños para robar claves con correos o páginas falsas
# 2. Desconectar de la red
# 3. La autenticación de dos factores
# 4. No es suficiente
# 
# </details>
# 
# ### Pregunta de práctica
# El mejor remedio contra el ransomware es…
# - A) Tener copias de seguridad desconectadas
# - B) Pagar rápido
# - C) Apagar el router siempre
# - D) Cambiar el fondo de pantalla
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Con copias, restauras sin negociar.
# 
# </details>

# ## PC5.3 · El servicio profesional: presupuesto y atención al cliente
# 
# ### Explicado fácil
# Reparar bien no basta: hay que explicar, cotizar con claridad y dejar constancia de lo que se hizo.
# 
# ### Desarrollo
# **Servicio profesional.**
# 
# 1. **Recepción** con orden de servicio: estado del equipo, accesorios, falla.
# 2. **Diagnóstico** (tiene valor y se cobra).
# 3. **Presupuesto** aprobado antes de reparar: piezas + mano de obra + traslado.
# 4. **Reparación** con el cambio mínimo necesario.
# 5. **Pruebas** y entrega con explicación.
# 6. **Garantía** por escrito.
# 
# Ejemplo: SSD 38 + pasta 4 + cable 3 = 45 USD; mano de obra 1,5 h × 12 = 18 USD; total 63 USD.
# 
# **Privacidad:** los datos del cliente son confidenciales; no los abras ni copies sin permiso.
# 
# **Honestidad:** si no conviene reparar, dilo. Enseña al cliente a respaldar y cuidar su equipo: eso construye una clientela que vuelve.
# 
# #### 💬 Conversación de estudio: «Un presupuesto honesto»
# 
# **Cliente Sebastián:** El técnico anterior me dijo que cambiara la placa de $180. ¿Usted qué opina?
# 
# **Técnica Camila:** Primero hago mi propio diagnóstico y te cobro solo eso si no me contratas. Reviso lo básico: la fuente prueba bien, la RAM también, pero el equipo tiene un cable de video flojo.
# 
# **Sebastián:** ¿Solo eso?
# 
# **Camila:** Sí. Reasiento el cable y la pantalla vuelve. Te cobro el diagnóstico y 15 minutos de trabajo, y te dejo la orden de servicio por escrito con una garantía de 30 días.
# 
# **Sebastián:** Qué bueno que no me hizo comprar la placa.
# 
# **Camila:** Si hubiera hecho falta, te lo habría explicado con pruebas y con el presupuesto aprobado por ti antes de tocar nada.
# 
# ### Sintaxis clave
# 
# ```
# Presupuesto = Σ piezas + horas × tarifa + traslado
# margen
# ```
# 


piezas = {"SSD 480 GB": 38, "Pasta térmica": 4, "Cable SATA": 3}
horas, tarifa = 1.5, 12
sub = sum(piezas.values()) + horas*tarifa
print("Piezas:", sum(piezas.values()), "USD")
print("Mano de obra:", horas*tarifa, "USD")
print("Total:", sub, "USD")
nuevo = 250
print("Conviene reparar" if sub < nuevo*0.5 else "Comparar con un equipo nuevo", "(nuevo ≈", nuevo, "USD)")


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Piezas: 45 USD
# Mano de obra: 18.0 USD
# Total: 63.0 USD
# Conviene reparar (nuevo ≈ 250 USD)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué documento se hace al recibir el equipo?
# 2. ¿Qué se hace con los datos del cliente?
# 3. ¿Qué se entrega al terminar?
# 4. ¿Qué hacer si no conviene reparar?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una orden de servicio
# 2. Se mantienen confidenciales
# 3. El equipo probado, con explicación y garantía
# 4. Decirlo con honestidad
# 
# </details>
# 
# ### Pregunta de práctica
# Antes de reparar, el técnico debe…
# - A) Esperar un mes
# - B) Cambiar piezas sin avisar
# - C) Tener la aprobación del presupuesto por el cliente
# - D) Copiar todas las fotos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El cliente decide con información clara.
# 
# </details>
