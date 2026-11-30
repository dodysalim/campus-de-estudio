#!/usr/bin/env python
# coding: utf-8

# # Comunicación Profesional
# 
# Cómo comunicar bien en el trabajo: escucha, asertividad, correos, informes, currículum, presentaciones, reuniones, negociación, entrevistas y comunicación digital.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **CP1**: 1. El proceso comunicativo: emisor, mensaje, canal y ruido; 2. Comunicación verbal, no verbal y escucha activa; 3. Asertividad y empatía; 4. Registro, tono, claridad y concisión
# - **CP2**: 1. El correo electrónico profesional; 2. Informes, memorandos y actas; 3. Currículum, carta de presentación y LinkedIn; 4. Redacción clara: párrafos, conectores y errores comunes; 5. Comunicación técnica y de datos: documentar, reportar y explicar
# - **CP3**: 1. Presentaciones efectivas y storytelling con datos; 2. Reuniones eficaces, trabajo en equipo y feedback; 3. Negociación y manejo de conflictos; 4. La entrevista de trabajo; 5. Comunicación digital, ética y marca personal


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

# ## CP1.1 · El proceso comunicativo: emisor, mensaje, canal y ruido
# 
# ### Explicado fácil
# Comunicar es pasar una pelota: alguien la lanza, otro la atrapa y avisa si la recibió bien. Si la pelota se cae por el camino, no hubo comunicación.
# 
# ### Desarrollo
# La **comunicación** es el proceso de intercambiar información, ideas y emociones. Sus elementos:
# 
# - **Emisor:** quien envía el mensaje.
# - **Receptor:** quien lo recibe e interpreta.
# - **Mensaje:** lo que se quiere decir.
# - **Código:** el idioma o lenguaje usado (palabras, imágenes, gestos).
# - **Canal:** el medio (voz, correo, chat, videollamada).
# - **Contexto:** la situación en que ocurre.
# - **Retroalimentación (*feedback*):** la respuesta que confirma si se entendió.
# 
# El **ruido** es todo lo que distorsiona el mensaje (sonido ambiente, jerga desconocida, prejuicios, distracciones del celular). Comunicar bien no es «hablar mucho», sino **asegurarse de que el otro entendió lo que quisiste decir**; por eso se pide o se da retroalimentación.
# 
# ### Fórmulas y reglas
# 
# ```
# emisor → mensaje (código + canal) → receptor → feedback
# el ruido distorsiona
# ```
# 

# ### Otro ejemplo
# 
# ```
# SITUACIÓN: un jefe dice «Necesito el reporte pronto».
# Emisor: jefe. Receptor: analista. Canal: pasillo.
# Ruido: «pronto» no dice cuándo (¿hoy, mañana, el viernes?).
# Mensaje mejorado: «Necesito el reporte de ventas de septiembre
#   antes de las 15:00 de hoy, en Excel».
# Feedback: «Entendido: reporte de ventas de septiembre, en Excel,
#   hoy 15:00. ¿Incluyo la comparación con agosto?»
# ```

# ### Ejercicios
# 1. ¿Para qué sirve el feedback?
# 2. Nombra los elementos de la comunicación.
# 3. ¿Qué falla en «hazlo pronto»?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para confirmar que el mensaje fue entendido
# 2. Emisor, receptor, mensaje, código, canal y contexto
# 3. Es ambiguo: no indica plazo ni formato
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el ruido en la comunicación?
# - A) Cualquier cosa que distorsiona el mensaje
# - B) Solo el sonido fuerte
# - C) El canal usado
# - D) La respuesta del receptor
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Puede ser físico, técnico o emocional.
# 
# </details>

# ## CP1.2 · Comunicación verbal, no verbal y escucha activa
# 
# ### Explicado fácil
# Hablar es solo la mitad: la cara, las manos y el tono dicen cosas que las palabras no dicen. Y escuchar bien es más difícil que hablar bien.
# 
# ### Desarrollo
# La comunicación **verbal** usa palabras (habladas o escritas). La **no verbal** incluye gestos, postura, mirada, expresión facial y distancia; la **paraverbal** es el tono, volumen, ritmo y pausas de la voz. Cuando las palabras y el cuerpo se contradicen, el receptor tiende a creer al cuerpo.
# 
# **Escucha activa** (cuatro pasos): (1) **atender** sin interrumpir ni mirar el celular; (2) **parafrasear** («Si entiendo bien, dices que…»); (3) **preguntar** para aclarar; (4) **resumir** los acuerdos. Escuchar para entender, no para responder.
# 
# ### Fórmulas y reglas
# 
# ```
# verbal + no verbal + paraverbal
# escucha activa: atender → parafrasear → preguntar → resumir
# ```
# 

# ### Otro ejemplo
# 
# ```
# ESCUCHA ACTIVA – ejemplo
# Cliente: «Estoy cansado de que nadie me responda.»
# Respuesta pobre: «Eso no es verdad, aquí respondemos rápido.»
# Respuesta activa:
#   1) Parafrasear: «Entiendo que enviaste mensajes y no tuviste respuesta.»
#   2) Empatizar: «Debe ser frustrante esperar.»
#   3) Preguntar: «¿Desde cuándo esperas y por qué canal escribiste?»
#   4) Resumir y actuar: «Reviso tu caso ahora y te escribo antes de las 16:00.»
# ```

# ### Ejercicios
# 1. ¿Qué es comunicación paraverbal?
# 2. ¿Por qué no se debe interrumpir?
# 3. ¿Qué es una pregunta abierta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El tono, volumen, ritmo y pausas de la voz
# 2. Porque se pierde información y el otro se siente ignorado
# 3. Una que no se responde con sí o no
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es parafrasear?
# - A) Cambiar de tema
# - B) Decir con tus palabras lo que entendiste
# - C) Dar un consejo
# - D) Repetir exactamente lo mismo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Sirve para verificar que entendiste.
# 
# </details>

# ## CP1.3 · Asertividad y empatía
# 
# ### Explicado fácil
# Hay tres formas de pedir que bajen la música: gritar (agresivo), no decir nada y sufrir (pasivo) o pedirlo con respeto y claridad (asertivo).
# 
# ### Desarrollo
# La **asertividad** es expresar lo que piensas, sientes o necesitas con claridad y respeto, sin atacar ni callarte.
# 
# | Estilo | Qué hace | Efecto |
# |---|---|---|
# | **Pasivo** | Evita el conflicto, no defiende sus derechos | Acumula resentimiento |
# | **Agresivo** | Se impone a costa del otro | Daña la relación |
# | **Asertivo** | Expresa con claridad y respeto | Resuelve y mantiene la relación |
# 
# **Mensaje «yo»:** «Yo me siento ___ cuando ___ porque ___; necesito ___.» Ejemplo: «Me siento presionada cuando me piden cambios el mismo día porque no alcanzo a revisarlos; necesito que me avisen con un día de anticipación.» La **empatía** es entender cómo se siente el otro sin necesariamente estar de acuerdo.
# 
# ### Fórmulas y reglas
# 
# ```
# mensaje yo: «Yo me siento… cuando… porque… necesito…»
# pasivo / asertivo / agresivo
# ```
# 

# ### Otro ejemplo
# 
# ```
# ESTILO         FRASE
# Pasivo         «Bueno… no importa, yo lo hago.»
# Agresivo       «¡Siempre dejas todo para el final!»
# Pasivo-agres.  «Qué bien que por fin llegaste…»
# Asertivo       «Me preocupa que el informe llegue sobre la hora
#                porque no alcanzo a revisarlo. Necesito tus datos
#                hasta el martes; ¿te parece?»
# ```

# ### Ejercicios
# 1. ¿Qué es el mensaje «yo»?
# 2. ¿Qué diferencia hay entre empatía y acuerdo?
# 3. ¿Cómo se dice «no» con asertividad?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Hablar de lo que sientes y necesitas en vez de acusar al otro
# 2. Entender al otro no obliga a estar de acuerdo
# 3. Con claridad, respeto y, si se puede, una alternativa
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es una frase asertiva?
# - A) Siempre me interrumpes
# - B) No pasa nada, sigue
# - C) Qué educado eres… (con sarcasmo)
# - D) Me incomoda que me interrumpan; ¿puedo terminar mi idea?
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Expresa lo que sientes y necesitas sin atacar.
# 
# </details>

# ## CP1.4 · Registro, tono, claridad y concisión
# 
# ### Explicado fácil
# No le hablas igual a tu mejor amigo que al gerente: la ropa cambia según la ocasión y las palabras también.
# 
# ### Desarrollo
# El **registro** es la forma de hablar o escribir según la situación: formal (trabajo, trámites, clientes), semiformal (compañeros) o informal (amigos). El **tono** es la actitud que transmite el mensaje: cordial, neutro, firme, urgente.
# 
# Claves de claridad y concisión:
# 
# - **Una idea por frase.**
# - **Voz activa:** «El equipo aprobó el plan», no «El plan fue aprobado por el equipo».
# - **Lo importante primero.**
# - **Define las siglas** la primera vez.
# - Elimina el relleno («en estos momentos», «con el fin de poder»).
# 
# #### 💬 Conversación de estudio: «Que te entiendan»
# 
# **Coach Mauricio:** En la comunicación hay emisor, mensaje, canal, receptor y ruido. ¿Dónde se pierde más?
# 
# **Practicante Lucía:** En el ruido: distracciones, supuestos distintos.
# 
# **Mauricio:** Y escuchar activamente es parafrasear: «Si entiendo bien, dices que…». Ser asertivo es decir lo que piensas con respeto, ni agresivo ni pasivo.
# 
# **Lucía:** ¿Cómo adapto el tono?
# 
# **Mauricio:** Según el público y la situación: claro, concreto y breve.
# 
# ### Fórmulas y reglas
# 
# ```
# una idea por frase
# voz activa
# lo importante primero
# define siglas
# ```
# 

# ### Otro ejemplo
# 
# ```
# ANTES: «Por medio de la presente me permito comunicarle que en el
#         momento actual nos encontramos en la fase de análisis de los
#         datos que fueron recolectados por el equipo.»
# DESPUÉS: «Estamos analizando los datos que recolectó el equipo.»
# 
# INFORMAL: «Oye, mándame eso ya.»
# FORMAL:   «Estimada Ana, ¿podrías enviarme el archivo hoy? Gracias.»
# ```

# ### Ejercicios
# 1. ¿Qué es el registro?
# 2. ¿Cómo se reescribe «a nivel de ventas»?
# 3. ¿Por qué conviene la voz activa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La forma de hablar o escribir según la situación
# 2. «En ventas»
# 3. Es más directa y corta
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa «pirámide invertida» al escribir?
# - A) Empezar con una anécdota
# - B) Lo más importante va primero
# - C) Escribir en orden cronológico
# - D) Lo más importante va al final
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El lector atareado debe ver la conclusión de inmediato.
# 
# </details>

# # Bloque CP2

# ## CP2.1 · El correo electrónico profesional
# 
# ### Explicado fácil
# Un buen correo es como una buena nota para un compañero ocupado: se entiende en diez segundos y dice qué hacer.
# 
# ### Desarrollo
# Estructura de un buen correo: **asunto** claro y específico («Reporte de ventas de septiembre – revisión hasta el jueves»), **saludo**, **motivo en la primera línea**, desarrollo breve (párrafos cortos o viñetas), **solicitud concreta con fecha**, cierre cortés y firma.
# 
# > Asunto: Aprobación del presupuesto – respuesta hasta el miércoles 12
# > Estimado Sr. Pérez:
# > Le escribo para solicitar su aprobación del presupuesto adjunto (\$4 200).
# > Necesitamos su respuesta hasta el miércoles 12 para ordenar el material.
# > Quedo atento a cualquier duda. Saludos cordiales, Ana Torres
# 
# Revisa destinatarios y adjuntos antes de enviar; usa «Responder a todos» solo cuando todos necesiten leerlo.
# 
# ### Fórmulas y reglas
# 
# ```
# Asunto
# Saludo
# Motivo
# Detalle
# Solicitud con fecha
# Cierre
# Firma
# ```
# 

# ### Otro ejemplo
# 
# ```
# Asunto: Propuesta de cronograma del proyecto Ventas 2027 – respuesta hasta el 25/10
# 
# Estimado Carlos:
# 
# Te escribo para validar el cronograma del proyecto Ventas 2027.
# Adjunto el borrador (Excel) con tres hitos:
#   • 04/11: limpieza de datos
#   • 18/11: modelo y tablero
#   • 02/12: presentación a gerencia
# 
# ¿Podrías confirmar o sugerir cambios hasta el 25/10?
# Con tu respuesta agendo la reunión de arranque.
# 
# Saludos cordiales,
# Ana Mora · Analista de Datos · ana.mora@empresa.com · 099 000 0000
# ```

# ### Ejercicios
# 1. ¿Cuándo se usa CCO?
# 2. ¿Qué va en la primera línea?
# 3. ¿Por qué evitar mayúsculas sostenidas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para ocultar destinatarios, por ejemplo en listas grandes
# 2. El motivo del correo
# 3. Se interpreta como gritar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué debe llevar el asunto de un correo profesional?
# - A) Solo «Hola»
# - B) Todo el mensaje
# - C) Nada, no es necesario
# - D) Un resumen específico del tema y, si hay, la fecha límite
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Permite entender y priorizar antes de abrir.
# 
# </details>

# ## CP2.2 · Informes, memorandos y actas
# 
# ### Explicado fácil
# Son los «papeles oficiales» del trabajo: el informe cuenta qué pasó y qué recomiendas, el memorando avisa algo interno y el acta guarda lo que se acordó.
# 
# ### Desarrollo
# **Informe:** presenta hechos, análisis y recomendaciones. Estructura: portada, **resumen ejecutivo** (una página con conclusión y recomendación), introducción (objetivo y alcance), desarrollo (método, datos, hallazgos con tablas y gráficos), conclusiones, recomendaciones y anexos.
# 
# **Memorando:** comunicación interna breve (para, de, fecha, asunto, cuerpo). **Acta de reunión:** fecha, asistentes, temas, **acuerdos, responsable y plazo** de cada uno. Un acta sin responsables y fechas no sirve.
# 
# ### Fórmulas y reglas
# 
# ```
# informe: resumen → objetivo → método → hallazgos → conclusiones → recomendaciones
# acta: acuerdos + responsable + plazo
# ```
# 

# ### Otro ejemplo
# 
# ```
# ACTA DE REUNIÓN
# Fecha: 21/10/2026  Hora: 10:00  Lugar: Sala 2 / Teams
# Asistentes: A. Mora (analista), C. Ruiz (jefe), L. Paz (TI)
# Orden del día: 1) Avance del tablero  2) Acceso a datos
# Acuerdos:
#  1. Se aprueba el diseño del tablero. Resp.: A. Mora. Plazo: 28/10.
#  2. TI habilitará el acceso a la base de ventas. Resp.: L. Paz. Plazo: 23/10.
# Próxima reunión: 28/10, 10:00.
# ```

# ### Ejercicios
# 1. ¿Qué datos lleva un memorando?
# 2. ¿En qué tiempo verbal se redacta un acta?
# 3. ¿Qué debe tener cada acuerdo del acta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. PARA, DE, FECHA y ASUNTO
# 2. En pasado, de forma objetiva
# 3. Responsable y plazo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el resumen ejecutivo?
# - A) La bibliografía
# - B) La portada
# - C) Una síntesis breve con conclusión y recomendación para decidir
# - D) Los anexos
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Quien lo lea debe poder decidir sin leer todo.
# 
# </details>

# ## CP2.3 · Currículum, carta de presentación y LinkedIn
# 
# ### Explicado fácil
# Tu currículum es tu tráiler: no cuenta toda la película, solo lo suficiente para que quieran ver el resto.
# 
# ### Desarrollo
# El **currículum** debe tener 1 página (2 si hay mucha experiencia), diseño limpio y contacto actualizado. Secciones: **perfil profesional** (3 líneas: especialidad y valor), **experiencia** (de lo más reciente a lo más antiguo, con **logros medibles**), educación, habilidades y proyectos.
# 
# - Débil: «Encargada de ventas».
# - Fuerte: «Aumenté las ventas del local 18 % en seis meses con un plan de promociones».
# 
# La **carta de presentación** explica por qué eres adecuado para ese cargo concreto. En **LinkedIn**: foto profesional, titular claro, resumen y experiencia coherente con el CV. Nunca inventes datos.
# 
# ### Fórmulas y reglas
# 
# ```
# perfil
# experiencia con logros
# educación
# habilidades
# proyectos
# 1 página
# ```
# 

# ### Otro ejemplo
# 
# ```
# PERFIL
# Analista de datos junior con bases en Python, SQL y Power BI. Busco aportar
# limpieza de datos y tableros claros que ayuden a decidir mejor.
# 
# EXPERIENCIA
# Pasante de Análisis · Comercial Andina · 2026
# • Automaticé el reporte semanal con Python: reduje 6 h de trabajo manual.
# • Construí un tablero en Power BI con 12 indicadores usado por 3 áreas.
# 
# PROYECTOS
# • Predicción de ventas con regresión (GitHub: usuario/ventas-ml)
# ```

# ### Ejercicios
# 1. ¿Cuántas páginas debería tener un CV al iniciar?
# 2. ¿Para qué sirve la carta de presentación?
# 3. ¿Qué es un titular de LinkedIn?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una
# 2. Para explicar por qué te interesa el puesto y qué aportas
# 3. La frase bajo tu nombre que dice quién eres profesionalmente
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué estructura tiene un buen logro en el CV?
# - A) Solo el nombre de la empresa
# - B) Verbo de acción + qué hiciste + resultado medible
# - C) Un párrafo largo sin números
# - D) Una lista de tareas
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Los números demuestran impacto.
# 
# </details>

# ## CP2.4 · Redacción clara: párrafos, conectores y errores comunes
# 
# ### Explicado fácil
# Un texto claro es una buena escalera: cada párrafo es un escalón firme y los conectores son los pasamanos que te llevan al siguiente.
# 
# ### Desarrollo
# Un **párrafo** desarrolla una sola idea: oración principal, oraciones de apoyo (datos, ejemplos) y cierre. Los **conectores** enlazan ideas:
# 
# | Función | Ejemplos |
# |---|---|
# | Adición | además, también |
# | Contraste | sin embargo, no obstante, en cambio |
# | Causa | porque, ya que |
# | Consecuencia | por lo tanto, así que |
# | Orden | primero, luego, finalmente |
# 
# Errores comunes: oraciones larguísimas, repetir palabras, faltas de ortografía, queísmo/dequeísmo y exceso de gerundios. **Relee en voz alta** y borra lo que no aporte.
# 
# ### Fórmulas y reglas
# 
# ```
# párrafo = idea + apoyo + cierre
# conectores: además
# sin embargo
# por lo tanto
# finalmente
# ```
# 

# ### Otro ejemplo
# 
# ```
# INCORRECTO                                CORRECTO
# «Me alegra de que vengas»                «Me alegra que vengas»
# «En base a los datos…»                   «Con base en los datos…» / «Según los datos…»
# «Los resultados, muestran mejoría»       «Los resultados muestran mejoría»
# «Se aprobó el plan, siendo enviado hoy»  «Se aprobó el plan y se envió hoy»
# «A nivel de ventas subimos»              «Las ventas subieron»
# ```

# ### Ejercicios
# 1. ¿Cuál es la forma correcta: «con base en» o «en base a»?
# 2. ¿Cuántas ideas lleva un párrafo?
# 3. ¿Se pone coma entre sujeto y verbo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. «Con base en» (o «según»)
# 2. Una sola idea central
# 3. No
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué indica el conector «sin embargo»?
# - A) Ejemplo
# - B) Adición
# - C) Contraste
# - D) Causa
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Introduce una idea que se opone a la anterior.
# 
# </details>

# ## CP2.5 · Comunicación técnica y de datos: documentar, reportar y explicar
# 
# ### Explicado fácil
# Cuando haces algo técnico, el trabajo no termina hasta que otra persona pueda entenderlo y repetirlo.
# 
# ### Desarrollo
# Para públicos no técnicos, **empieza por el problema de negocio y la conclusión**, no por la herramienta. Un reporte de datos responde: ¿qué pregunta tenía?, ¿qué datos usé y de dónde?, ¿qué encontré?, ¿qué tan confiable es? y ¿qué recomiendo? Un buen **README** explica: qué es el proyecto, cómo instalarlo y ejecutarlo, un ejemplo y sus límites. Traduce la jerga («tasa de error del 2 %» → «2 de cada 100 pedidos salen con falla»).
# 
# #### 💬 Conversación de estudio: «Un correo que se lee»
# 
# **Jefa Marta:** Tu correo de ayer tenía cinco párrafos y no entendí qué pedías.
# 
# **Analista Felipe:** Era para pedir una reunión.
# 
# **Marta:** Pon el asunto claro, la petición en la primera línea, los detalles después y una fecha límite. Un informe, igual: resumen, hallazgos y recomendación.
# 
# **Felipe:** ¿Y mi currículum?
# 
# **Marta:** Una página, logros medibles con verbos de acción y una carta de presentación personalizada para cada puesto.
# 
# ### Fórmulas y reglas
# 
# ```
# problema → datos → hallazgo → confiabilidad → recomendación
# README: qué, cómo, ejemplo, límites
# ```
# 

# ### Otro ejemplo
# 
# ```
# README.md (esqueleto)
# # Predicción de ventas
# Qué hace: estima las ventas del próximo mes con regresión lineal.
# Cómo usarlo:
#     pip install -r requirements.txt
#     python predecir.py datos/ventas.csv
# Ejemplo de salida: «Ventas estimadas noviembre: 18 450 USD (±900)»
# Limitaciones: no considera promociones.
# 
# COMMIT: «Corrige cálculo del IVA en reporte mensual»
# BUG: Pasos: 1) abrir hoja Ventas 2) filtrar mes = marzo.
#      Esperado: total 12 400. Obtenido: 11 980.
# ```

# ### Ejercicios
# 1. ¿Qué debe incluir un README?
# 2. ¿Cómo se redacta un buen commit?
# 3. ¿Por dónde se empieza ante un público no técnico?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Qué hace el proyecto, cómo instalarlo y ejecutarlo, ejemplos y límites
# 2. En imperativo, breve y específico
# 3. Por el problema de negocio y la conclusión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué debe decir el título de un gráfico en un reporte?
# - A) El nombre de la herramienta
# - B) La conclusión principal
# - C) Nada
# - D) Solo el nombre de la variable
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. El título-conclusión guía al lector.
# 
# </details>

# # Bloque CP3

# ## CP3.1 · Presentaciones efectivas y storytelling con datos
# 
# ### Explicado fácil
# Una buena presentación es contar un cuento corto con un mensaje: nadie recuerda 40 diapositivas, todos recuerdan una buena historia.
# 
# ### Desarrollo
# Planifica con tres preguntas: ¿quién es mi público?, ¿qué quiero que **sepan, sientan o hagan**? y ¿cuánto tiempo tengo? Estructura: **apertura** (gancho: pregunta, dato o historia), **cuerpo** (máximo tres ideas) y **cierre** (resumen y llamado a la acción).
# 
# Para contar con datos usa la estructura **contexto → conflicto → resolución**. Diapositivas: una idea por diapositiva, poco texto, gráficos claros con título-conclusión. Ensaya en voz alta con cronómetro; la diapositiva apoya, tú eres la presentación.
# 
# ### Fórmulas y reglas
# 
# ```
# público → mensaje → tiempo
# apertura / 3 ideas / cierre
# contexto → conflicto → resolución
# ```
# 

# ### Otro ejemplo
# 
# ```
# GUION DE 5 MINUTOS (resultados del tablero)
# 0:00  Gancho: «Cada mes perdemos 12 000 USD por devoluciones.»
# 0:30  Idea 1: dónde ocurren (gráfico por región).
# 1:30  Idea 2: por qué ocurren (causa principal: embalaje).
# 3:00  Idea 3: qué hacer (cambiar proveedor, ahorro estimado 7 000 USD).
# 4:30  Cierre: «Les pido aprobar la prueba piloto con el nuevo proveedor.»
# 5:00  Preguntas.
# ```

# ### Ejercicios
# 1. ¿Qué es un llamado a la acción?
# 2. ¿Qué estructura usa el storytelling con datos?
# 3. ¿Qué haces si no sabes una respuesta?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Lo que quieres que el público haga al final
# 2. Contexto, conflicto y resolución
# 3. Lo dices con honestidad y ofreces averiguarla
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuántas ideas principales conviene en una presentación corta?
# - A) Diez
# - B) Una por minuto
# - C) Las que quepan
# - D) Tres como máximo
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. La audiencia retiene muy pocas ideas.
# 
# </details>

# ## CP3.2 · Reuniones eficaces, trabajo en equipo y feedback
# 
# ### Explicado fácil
# Una reunión sin objetivo es como un viaje sin destino: gastas combustible de todos y no llegas a ningún lado.
# 
# ### Desarrollo
# **Antes:** define el objetivo, invita solo a quien aporta o decide y envía **agenda con tiempos**. **Durante:** empieza a la hora, designa moderador y quien tome el acta, respeta los tiempos y termina con acuerdos, responsables y fechas. **Después:** envía el acta el mismo día.
# 
# **Feedback con el modelo SBI:** **S**ituación (cuándo y dónde) → **C**onducta (lo observable) → **I**mpacto (el efecto). «En la reunión de ayer (S) interrumpiste dos veces a Luis (C); eso hizo que dejara de aportar ideas (I).» Se critica la conducta, no a la persona.
# 
# ### Fórmulas y reglas
# 
# ```
# reunión: objetivo + agenda + acta
# feedback SBI: Situación → Conducta → Impacto
# ```
# 

# ### Otro ejemplo
# 
# ```
# FEEDBACK (modelo SBI)
# Situación: «En la presentación del jueves…»
# Conducta:  «…explicaste el modelo con muchos términos técnicos…»
# Impacto:   «…y el comité no entendió la recomendación.»
# Propuesta: «La próxima vez ¿empezamos con la conclusión y usamos un ejemplo?»
# 
# MAL FEEDBACK: «Eres desordenado y nunca explicas bien.»
# ```

# ### Ejercicios
# 1. ¿Qué debe tener toda reunión?
# 2. ¿Cuándo se envía el resumen de la reunión?
# 3. ¿Qué se evita al dar feedback?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Objetivo, agenda y acuerdos con responsables y fechas
# 2. En las siguientes 24 horas
# 3. Juzgar a la persona en vez de describir su conducta
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa la «B» de SBI?
# - A) Balance
# - B) Beneficio
# - C) Conducta (Behavior)
# - D) Barrera
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se habla de lo que la persona hizo, no de cómo es.
# 
# </details>

# ## CP3.3 · Negociación y manejo de conflictos
# 
# ### Explicado fácil
# Dos personas quieren la misma naranja: una la jugo y otra la cáscara. Si hablan, ambos ganan; si pelean, la naranja se pierde.
# 
# ### Desarrollo
# Un **conflicto** es una diferencia de intereses, ideas o necesidades percibida como incompatible. No es malo en sí; lo dañino es manejarlo mal. Estilos: competir, acomodar, evitar, transigir y **colaborar**.
# 
# La negociación basada en principios: separa a la persona del problema, distingue **posiciones** (lo que dices que quieres) de **intereses** (lo que realmente necesitas), genera opciones de beneficio mutuo y usa **criterios objetivos**. Conoce tu **MAAN** (mejor alternativa a un acuerdo negociado) antes de sentarte a negociar.
# 
# ### Fórmulas y reglas
# 
# ```
# posición ≠ interés
# opciones de beneficio mutuo
# criterios objetivos
# MAAN
# ```
# 

# ### Otro ejemplo
# 
# ```
# NEGOCIACIÓN SALARIAL
# Posición: «Quiero 1 200 USD.»
# Interés: reconocimiento por mis resultados y estabilidad.
# Criterios objetivos: encuesta de mercado (analista junior: 900–1 100 USD);
#   mi aporte: automatización que ahorró 6 h/semana.
# Opciones: 1 050 USD + revisión a los 6 meses + capacitación pagada.
# MAAN: otra oferta de 1 000 USD.
# Cierre: «Entonces acordamos 1 050 USD y revisión en abril; lo confirmo por correo.»
# ```

# ### Ejercicios
# 1. ¿Qué diferencia hay entre posición e interés?
# 2. ¿Qué hacer cuando la discusión se calienta?
# 3. ¿Por qué confirmar el acuerdo por escrito?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La posición es lo que pides; el interés es la necesidad que hay detrás
# 2. Hacer una pausa, bajar el tono y volver al tema
# 3. Para evitar malentendidos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es el MAAN?
# - A) La mejor alternativa si no hay acuerdo
# - B) El monto máximo
# - C) Un tipo de contrato
# - D) El mediador
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Te dice cuándo conviene levantarte de la mesa.
# 
# </details>

# ## CP3.4 · La entrevista de trabajo
# 
# ### Explicado fácil
# Una entrevista es una conversación donde ambos se evalúan: tú muestras cómo trabajas y descubres si ese lugar es para ti.
# 
# ### Desarrollo
# **Antes:** investiga la empresa, analiza la vacante, prepara tu **presentación de 60 segundos** («Soy…, estudié…, hice…, busco…»), repasa tu CV con ejemplos y practica en voz alta. Para preguntas de comportamiento usa **STAR**: **S**ituación → **T**area → **A**cción → **R**esultado.
# 
# **Durante:** puntualidad, escucha, respuestas concretas, honestidad. Haz preguntas finales (equipo, retos del cargo, proceso). **Después:** correo de agradecimiento en 24 horas.
# 
# ### Fórmulas y reglas
# 
# ```
# 60 segundos de presentación
# STAR: Situación → Tarea → Acción → Resultado
# preguntas finales
# agradecimiento
# ```
# 

# ### Otro ejemplo
# 
# ```
# PREGUNTA: «Cuéntame de un reto que resolviste.»  (método STAR)
# S – Situación: En mi pasantía, el reporte semanal tardaba 6 horas.
# T – Tarea: Debía entregarlo cada lunes sin errores.
# A – Acción: Automaticé la carga y limpieza con Python y validé con totales de control.
# R – Resultado: El reporte pasó a 20 minutos y bajaron los errores de 5 a 0 por mes.
# ```

# ### Ejercicios
# 1. ¿Qué se prepara para «háblame de ti»?
# 2. ¿Qué se hace después de la entrevista?
# 3. ¿Qué se hace en una entrevista técnica?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Una presentación de unos 60 segundos
# 2. Enviar un correo de agradecimiento
# 3. Pensar en voz alta y explicar el enfoque
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa STAR?
# - A) Situación, Tarea, Acción, Resultado
# - B) Saber, Tener, Actuar, Responder
# - C) Sueldo, Tiempo, Área, Rol
# - D) Sí, Tal vez, Acepto, Rechazo
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Ordena una historia para mostrar competencias.
# 
# </details>

# ## CP3.5 · Comunicación digital, ética y marca personal
# 
# ### Explicado fácil
# Todo lo que escribes en internet es como un tatuaje: puede quedarse mucho tiempo y la gente lo verá antes de conocerte.
# 
# ### Desarrollo
# El chat laboral es rápido pero informal: sé breve, saluda y escribe **el contexto completo en un mismo mensaje** («Ana, ¿puedes enviarme el archivo de ventas de septiembre hoy a las 3 p. m.?» en lugar de «hola» y esperar). Netiqueta: no escribir en mayúsculas, respetar horarios, cuidar la **confidencialidad**.
# 
# Si usas inteligencia artificial para redactar, **verifica los datos** y revisa el tono antes de enviar. Tu **marca personal** es lo que otros dicen de ti: un portafolio actualizado y publicaciones profesionales cuentan.
# 
# #### 💬 Conversación de estudio: «Hablar en público y negociar»
# 
# **Entrenadora Pilar:** En tu presentación mostraste 20 diapositivas llenas de texto.
# 
# **Analista Diego:** Quería incluir todo.
# 
# **Pilar:** Cuenta una historia: contexto, problema, hallazgo, acción. Un gráfico por idea. En reuniones, agenda, tiempo y acuerdos por escrito.
# 
# **Diego:** ¿Y si hay conflicto?
# 
# **Pilar:** Negocia por intereses, no por posiciones. Y en la entrevista, prepara ejemplos con el método STAR: situación, tarea, acción y resultado.
# 
# ### Fórmulas y reglas
# 
# ```
# chat: contexto completo en un mensaje
# netiqueta
# confidencialidad
# verificar lo generado por IA
# portafolio
# ```
# 

# ### Otro ejemplo
# 
# ```
# MAL:  «Hola»  (y esperar respuesta)
# BIEN: «Hola Ana, ¿me envías hoy el archivo de ventas de septiembre?
#        Lo necesito para el informe de las 15:00. ¡Gracias!»
# 
# ANTES DE ENVIAR UN TEXTO GENERADO CON IA:
#  [ ] ¿Verifiqué los datos y las fuentes?
#  [ ] ¿Quité información confidencial?
#  [ ] ¿Suena a mí y es adecuado para el lector?
# ```

# ### Ejercicios
# 1. ¿Qué es la netiqueta?
# 2. ¿Qué se verifica antes de enviar un texto hecho con IA?
# 3. ¿Qué ley protege los datos personales en Ecuador?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las normas de buena educación en internet
# 2. Datos, fuentes, confidencialidad y tono
# 3. La Ley Orgánica de Protección de Datos Personales
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué conviene escribir en un mensaje de chat laboral?
# - A) Solo «Hola»
# - B) Mayúsculas para urgencia
# - C) Nada, mejor llamar siempre
# - D) Contexto y pedido completos en un solo mensaje
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Ahorra idas y vueltas.
# 
# </details>
