#!/usr/bin/env python
# coding: utf-8

# # Bash, Linux y Git
# 
# La terminal, scripts de automatización y control de versiones con Git y GitHub. Incluye niveles avanzado y senior.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **SH1**: 1. Qué es la terminal y la shell; 2. Moverte y manejar archivos; 3. Ver y buscar en archivos; 4. Tuberías y redirecciones; 5. Permisos y procesos
# - **SH2**: 1. Variables y entrada de datos; 2. Condicionales; 3. Bucles; 4. Funciones y manejo de errores
# - **SH3**: 1. Qué es Git y primeros pasos; 2. Ramas y fusiones; 3. Repositorios remotos y GitHub; 4. Deshacer errores y buenas prácticas
# - **SH4**: 1. Scripts robustos: set -euo pipefail y funciones; 2. grep, sed y awk: el trío del texto; 3. Procesos, señales y servicios; 4. Permisos, usuarios y seguridad básica; 5. Redes desde la terminal; 6. Git avanzado: rebase, bisect y recuperación
# - **SH5**: 1. Automatización avanzada y buenas prácticas de scripting; 2. Docker y contenedores; 3. CI/CD con GitHub Actions; 4. Infraestructura como código: Terraform y Ansible; 5. Operación: monitoreo, incidentes y SRE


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


# # Bloque SH1

# ## SH1.1 · Qué es la terminal y la shell
# 
# ### Explicado fácil
# La terminal es una ventana donde en vez de hacer clic escribes órdenes. Es como mandar mensajes de texto a tu computadora: más rápido y repetible que hacer clic. Bash es el traductor que entiende tus órdenes. Todos los servidores del mundo se manejan así.
# 
# ### Desarrollo
# La **shell** es el programa que interpreta tus comandos (Bash, Zsh, PowerShell). Un comando tiene la forma `comando [opciones] [argumentos]`; las opciones empiezan con `-` (corta) o `--` (larga). El *prompt* (`$`) indica que está listo. Para aprender un comando: `man comando` o `comando --help`.
# 
# ```bash
# echo "Hola"       # imprime texto
# date              # fecha y hora
# whoami            # tu usuario
# ls --help         # ayuda rápida
# ```
# 
# ### Sintaxis clave
# 
# ```bash
# comando [opciones] [argumentos]
# echo texto
# man comando
# --help
# $ prompt
# ```
# 


ejecutar("sh", r'''echo "Hola desde la terminal"
echo "Suma:" $((2 + 3))
basename /usr/bin/python3
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola desde la terminal
# Suma: 5
# python3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace echo?
# 2. ¿Qué es Bash?
# 3. ¿Qué indica el símbolo \$ del prompt?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Imprime texto
# 2. Un intérprete de comandos (shell)
# 3. Que la terminal espera una orden
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando muestra la ayuda de otro comando?
# - A) show
# - B) man comando
# - C) about
# - D) help me
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. man abre el manual del comando.
# 
# </details>

# ## SH1.2 · Moverte y manejar archivos
# 
# ### Explicado fácil
# El sistema de archivos es un árbol de carpetas, como el de tu casa: cuarto dentro de piso dentro de edificio. Con pwd ves dónde estás, con cd te mueves y con ls miras qué hay.
# 
# ### Desarrollo
# Una ruta **absoluta** empieza con `/` (la raíz); una **relativa** parte de la carpeta actual. `.` es «aquí», `..` es «la carpeta de arriba», `~` es tu carpeta personal.
# 
# ```bash
# pwd                    # ¿dónde estoy?
# ls -la                 # lista detallada con ocultos
# mkdir proyecto && cd proyecto
# touch notas.txt
# cp notas.txt copia.txt
# mv copia.txt viejo.txt # mover o renombrar
# rm viejo.txt           # borrar: NO hay papelera
# ```
# 
# **Cuidado:** `rm -r carpeta` borra todo lo de adentro sin preguntar. Revisa antes con `ls`.
# 
# ### Sintaxis clave
# 
# ```bash
# pwd
# ls -la
# cd carpeta
# cd ..
# mkdir
# touch
# cp origen destino
# mv
# rm -r
# ```
# 


ejecutar("sh", r'''mkdir proyecto
cd proyecto
touch notas.txt datos.csv
mkdir informes
cp notas.txt informes/copia.txt
mv datos.csv ventas.csv
ls
ls informes
rm notas.txt
ls
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# informes
# notas.txt
# ventas.csv
# copia.txt
# informes
# ventas.csv
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace cd ..?
# 2. ¿Tiene rm papelera de reciclaje?
# 3. ¿Qué comando renombra un archivo?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Sube a la carpeta superior
# 2. No, borra definitivamente
# 3. mv
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando crea una carpeta?
# - A) touch
# - B) newdir
# - C) cd
# - D) mkdir
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. mkdir crea directorios.
# 
# </details>

# ## SH1.3 · Ver y buscar en archivos
# 
# ### Explicado fácil
# No tienes que abrir un archivo para mirarlo: con unos comandos lees las primeras líneas, cuentas palabras o buscas una palabra como con Ctrl+F, pero en miles de archivos a la vez.
# 
# ### Desarrollo
# `cat` muestra un archivo; `head -n 3` y `tail -n 3` las primeras/últimas líneas (`tail -f` sigue un archivo que crece, útil con logs); `wc -l` cuenta líneas; `grep` busca texto (`-i` ignora mayúsculas, `-n` muestra el número de línea, `-r` recorre carpetas); `find` busca archivos.
# 
# ```bash
# grep -in "error" registro.log
# find . -name "*.txt"
# wc -l datos.csv
# ```
# 
# Usa comillas cuando el patrón tenga espacios o símbolos.
# 
# ### Sintaxis clave
# 
# ```bash
# cat
# head -n 3
# tail -n 3
# wc -l
# grep -in "texto" archivo
# find . -name "*.txt"
# ```
# 


ejecutar("sh", r'''printf "ana,quito,28\nluis,guayaquil,35\nmaria,quito,41\n" > clientes.csv
cat clientes.csv
head -n 2 clientes.csv
wc -l clientes.csv
grep "quito" clientes.csv
grep -c "quito" clientes.csv
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ana,quito,28
# luis,guayaquil,35
# maria,quito,41
# ana,quito,28
# luis,guayaquil,35
# 3 clientes.csv
# ana,quito,28
# maria,quito,41
# 2
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace wc -l?
# 2. ¿Qué hace tail -f?
# 3. ¿Qué opción de grep ignora mayúsculas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cuenta las líneas
# 2. Sigue mostrando las líneas nuevas de un archivo
# 3. -i
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando busca un texto dentro de archivos?
# - A) grep
# - B) find
# - C) cat
# - D) wc
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. grep busca patrones de texto.
# 
# </details>

# ## SH1.4 · Tuberías y redirecciones
# 
# ### Explicado fácil
# Una tubería conecta comandos como una línea de ensamblaje: la salida de uno entra al siguiente. Cada comando hace una cosa y juntos hacen magia.
# 
# ### Desarrollo
# El **pipe** `|` envía la salida de un comando como entrada del siguiente. `>` guarda en un archivo (sobrescribe), `>>` agrega al final, `<` lee de un archivo y `2>` redirige los errores.
# 
# ```bash
# cut -d, -f2 ventas.csv | sort | uniq -c | sort -rn | head -3
# ls > lista.txt
# echo "otra línea" >> lista.txt
# comando 2> errores.log
# ```
# 
# Filtros clave: `sort`, `uniq -c`, `cut -d, -f`, `tr`, `sed`, `awk`. Combinarlos permite analizar datos sin escribir un programa.
# 
# ### Sintaxis clave
# 
# ```bash
# cmd1 | cmd2
# > archivo
# >> archivo
# < archivo
# 2> errores
# sort | uniq -c
# ```
# 


ejecutar("sh", r'''printf "quito\nguayaquil\nquito\ncuenca\nquito\nguayaquil\n" > ciudades.txt
sort ciudades.txt | uniq -c | sort -nr
printf "ana,28\nluis,35\n" | cut -d, -f1
echo "primera" > salida.txt
echo "segunda" >> salida.txt
cat salida.txt
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#       3 quito
#       2 guayaquil
#       1 cuenca
# ana
# luis
# primera
# segunda
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre > y >>?
# 2. ¿Qué hace uniq -c?
# 3. ¿Qué hace cut -d, -f2?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. > sobrescribe; >> agrega al final
# 2. Cuenta las repeticiones consecutivas
# 3. Extrae la segunda columna separada por comas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué símbolo conecta la salida de un comando con la entrada de otro?
# - A) <
# - B) &
# - C) |
# - D) >
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El pipe | encadena comandos.
# 
# </details>

# ## SH1.5 · Permisos y procesos
# 
# ### Explicado fácil
# Cada archivo dice quién puede leerlo, escribirlo o ejecutarlo, como la llave de cada habitación. Y la computadora ejecuta muchos procesos a la vez, que puedes ver y detener.
# 
# ### Desarrollo
# `ls -l` muestra permisos `rwx` para **dueño, grupo y otros**: lectura = 4, escritura = 2, ejecución = 1. Por ejemplo, $7 = 4+2+1$ (`rwx`) y $5 = 4+1$ (`r-x`), así que `chmod 755` da `rwxr-xr-x`.
# 
# ```bash
# chmod +x script.sh
# chmod 755 programa
# ps aux | grep python
# kill 1234              # pedir que termine el proceso
# sleep 60 &             # segundo plano
# export VAR=valor
# ```
# 
# `sudo` ejecuta como administrador: úsalo solo cuando sepas qué hace el comando.
# 
# #### 💬 Conversación de estudio: «Primer día en la terminal»
# 
# **Instructor Néstor:** Abre la terminal y escribe pwd.
# 
# **Alumna Ana:** Me muestra /home/ana.
# 
# **Néstor:** Es tu directorio actual. Ahora ls para ver archivos y cd documentos para entrar.
# 
# **Ana:** ¿Cómo busco una palabra en un archivo?
# 
# **Néstor:** grep "error" registro.txt. Y con una tubería puedes combinarlo: cat registro.txt | grep error | wc -l cuenta las líneas.
# 
# **Ana:** ¿Y los permisos?
# 
# **Néstor:** ls -l los muestra; chmod +x script.sh lo hace ejecutable.
# 
# ### Sintaxis clave
# 
# ```bash
# rwx = 4+2+1
# chmod 755
# chmod +x
# sudo
# ps aux
# kill PID
# export VAR=valor
# ```
# 


ejecutar("sh", r'''touch script.sh
chmod 755 script.sh
ls -l script.sh | cut -c1-10
chmod 600 script.sh
ls -l script.sh | cut -c1-10
export SALUDO="Hola"
echo "$SALUDO desde una variable de entorno"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# -rwxr-xr-x
# -rw-------
# Hola desde una variable de entorno
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace chmod +x?
# 2. ¿Para qué sirve sudo?
# 3. ¿Qué muestra ps?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Da permiso de ejecución
# 2. Para ejecutar como administrador
# 3. Los procesos en ejecución
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué permiso numérico equivale a lectura, escritura y ejecución?
# - A) 4
# - B) 6
# - C) 5
# - D) 7
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. 4 + 2 + 1 = 7.
# 
# </details>

# # Bloque SH2

# ## SH2.1 · Variables y entrada de datos
# 
# ### Explicado fácil
# Un script es una lista de comandos guardada en un archivo para ejecutarla cuando quieras: una receta que se cocina sola. Las variables guardan datos como etiquetas pegadas en cajas.
# 
# ### Desarrollo
# Un script comienza con el *shebang* `#!/bin/bash` y se ejecuta con `bash script.sh` o `./script.sh` (si tiene permiso `x`). Las variables **no llevan espacios** alrededor del `=` y se leen con `$`.
# 
# ```bash
# #!/bin/bash
# nombre="Ana"
# echo "Hola, $nombre"
# echo "Primer argumento: $1, total: $#"
# read -p "Edad: " edad
# suma=$((edad + 1))
# hoy=$(date +%F)
# ```
# 
# ### Sintaxis clave
# 
# ```bash
# #!/bin/bash
# var=valor
# $var
# $1 $2 $#
# read x
# $(comando)
# $((a + b))
# ```
# 


ejecutar("sh", r'''nombre="Ana"
edad=28
echo "Hola $nombre, tienes $edad años"
siguiente=$((edad + 1))
echo "El próximo año tendrás $siguiente"
fecha_larga=$(echo "2026-10-19" | tr "-" "/")
echo "Fecha: $fecha_larga"
set -- uno dos tres
echo "Primero: $1, total: $#"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola Ana, tienes 28 años
# El próximo año tendrás 29
# Fecha: 2026/10/19
# Primero: uno, total: 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve #!/bin/bash?
# 2. ¿Qué es \$1?
# 3. ¿Se permiten espacios en nombre = valor?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para indicar qué intérprete ejecuta el script
# 2. El primer argumento del script
# 3. No, la asignación va sin espacios
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se usa el valor de una variable llamada x?
# - A) %x
# - B) x
# - C) \$x
# - D) @x
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Se antepone el signo \$.
# 
# </details>

# ## SH2.2 · Condicionales
# 
# ### Explicado fácil
# Un script también decide: si el archivo existe, lo uso; si no, lo creo. Los corchetes [ ] hacen las preguntas.
# 
# ### Desarrollo
# Sintaxis: `if [ condición ]; then … elif … else … fi`. **Los espacios dentro de los corchetes son obligatorios.** Números: `-eq -ne -lt -le -gt -ge`; texto: `=` y `!=`; archivos: `-f`, `-d`, `-r`, `-w`, `-x`. Todo comando devuelve un código de salida (`$?`): 0 es éxito.
# 
# ```bash
# if [ -f "datos.csv" ] && [ "$a" -gt 5 ]; then
#     echo "ok"
# else
#     echo "falta algo"
# fi
# mkdir tmp || echo "no se pudo"
# ```
# 
# ### Sintaxis clave
# 
# ```bash
# if [ $a -gt 5 ]; then … fi
# -f archivo
# [ "$s" = "x" ]
# $?
# && ||
# ```
# 


ejecutar("sh", r'''edad=20
if [ $edad -ge 18 ]; then
  echo "Mayor de edad"
else
  echo "Menor de edad"
fi
touch datos.txt
if [ -f datos.txt ]; then echo "datos.txt existe"; fi
if [ -d informes ]; then echo "hay informes"; else echo "no hay carpeta informes"; fi
if grep -q "x" datos.txt; then echo "encontrado"; else echo "no hay x"; fi
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Mayor de edad
# datos.txt existe
# no hay carpeta informes
# no hay x
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué prueba -f?
# 2. ¿Qué código de salida indica éxito?
# 3. ¿Qué operador compara números mayores o iguales?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Si existe un archivo
# 2. 0
# 3. -ge
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué cierra un if en Bash?
# - A) fi
# - B) end
# - C) endif
# - D) }
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. if se cierra con fi.
# 
# </details>

# ## SH2.3 · Bucles
# 
# ### Explicado fácil
# Un bucle repite una orden para cada archivo, cada línea o cada número: renombrar 200 fotos en un segundo.
# 
# ### Desarrollo
# ```bash
# for f in *.txt; do echo "$f"; done
# for i in {1..5}; do echo $i; done
# n=0
# while [ $n -lt 3 ]; do echo $n; n=$((n+1)); done
# while read -r linea; do echo "> $linea"; done < archivo.txt
# ```
# 
# `break` y `continue` controlan el bucle. **Entrecomilla siempre las variables** (`"$f"`): sin comillas, un nombre con espacios se rompe en dos.
# 
# ### Sintaxis clave
# 
# ```bash
# for x in a b c; do … done
# for i in {1..5}
# for f in *.txt
# while read l; do … done < archivo
# ```
# 


ejecutar("sh", r'''for i in {1..3}; do echo "Vuelta $i"; done
touch a.txt b.txt c.txt
for f in *.txt; do mv "$f" "copia_$f"; done
ls
printf "ana\nluis\n" > nombres.txt
while read n; do echo "Hola $n"; done < nombres.txt
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Vuelta 1
# Vuelta 2
# Vuelta 3
# copia_a.txt
# copia_b.txt
# copia_c.txt
# Hola ana
# Hola luis
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué recorre for f in *.txt?
# 2. ¿Para qué sirve while read?
# 3. ¿Por qué usar comillas dobles en "\$f"?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Todos los archivos .txt
# 2. Para leer un archivo línea por línea
# 3. Para soportar nombres con espacios
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué cierra un bucle for en Bash?
# - A) done
# - B) end
# - C) }
# - D) next
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. for … do … done.
# 
# </details>

# ## SH2.4 · Funciones y manejo de errores
# 
# ### Explicado fácil
# Las funciones también existen en Bash: pones un bloque de pasos con nombre y lo llamas cuando quieras. Y puedes pedirle al script que se detenga apenas algo falle, en lugar de seguir como si nada.
# 
# ### Desarrollo
# Una función se define con `nombre() { … }`; recibe `$1`, `$2`; `return` devuelve un código (0–255) y el texto se captura con `$(…)`. Al inicio de scripts serios:
# 
# ```bash
# set -euo pipefail    # salir ante error, variable no definida o fallo en tubería
# trap 'echo "falló en línea $LINENO" >&2' ERR
# saludar() { echo "Hola, $1"; }
# mensaje=$(saludar "Ana")
# ```
# 
# Los mensajes de error van a **stderr** (`>&2`).
# 
# #### 💬 Conversación de estudio: «Mi primer script»
# 
# **Mentor Raúl:** Un script es una lista de comandos en un archivo. Empieza con #!/bin/bash.
# 
# **Alumno Pablo:** ¿Cómo uso variables?
# 
# **Raúl:** nombre="Pablo" y luego echo "Hola $nombre". Para leer del teclado, read.
# 
# **Pablo:** ¿Y las decisiones?
# 
# **Raúl:** if [ -f archivo.txt ]; then … fi. Para repetir, for f in *.txt; do … done. Y las funciones agrupan pasos.
# 
# **Pablo:** ¿Y si un comando falla?
# 
# **Raúl:** Revisa $? o usa set -e para que el script se detenga.
# 
# ### Sintaxis clave
# 
# ```bash
# f() { … }
# return n
# set -euo pipefail
# trap
# >&2
# ```
# 


ejecutar("sh", r'''saludar() {
  echo "Hola, $1"
}
cuadrado() {
  echo $(( $1 * $1 ))
}
saludar "Ana"
resultado=$(cuadrado 7)
echo "7 al cuadrado = $resultado"
verificar() {
  if [ $# -lt 1 ]; then echo "Falta argumento" >&2; return 1; fi
  echo "ok: $1"
}
verificar datos.csv
verificar || echo "código de salida: $?"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, Ana
# 7 al cuadrado = 49
# ok: datos.csv
# código de salida: 1
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Cómo recibe una función sus argumentos?
# 2. ¿Para qué sirve >&2?
# 3. ¿Qué hace set -u?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Como \$1, \$2…
# 2. Para enviar mensajes a la salida de errores
# 3. Da error si usas una variable no definida
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué opción detiene el script ante el primer error?
# - A) set -n
# - B) set -x
# - C) set -e
# - D) set -v
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. set -e aborta si un comando falla.
# 
# </details>

# # Bloque SH3

# ## SH3.1 · Qué es Git y primeros pasos
# 
# ### Explicado fácil
# Git es una máquina del tiempo para tu proyecto: guarda fotos (commits) de cada momento importante y puedes volver a cualquiera. Es el 'guardar como...' infinito: versión1, versión2, versión_final... pero ordenado y sin duplicar archivos.
# 
# ### Desarrollo
# **Git** es un sistema de control de versiones distribuido. Un *repositorio* guarda la historia. Flujo básico: modificar → `git add` (preparar, *staging*) → `git commit` (guardar versión).
# 
# ```bash
# git init
# git config --global user.name "Tu Nombre"
# git add archivo.py
# git commit -m "Agrega función de promedio"
# git status
# git log --oneline
# ```
# 
# Un buen mensaje de commit explica el **qué y el porqué** en una línea clara.
# 
# ### Sintaxis clave
# 
# ```bash
# git init
# git status
# git add archivo
# git commit -m "msg"
# git log
# git config --global user.name
# ```
# 


ejecutar("sh", r'''git init -q
echo "Mi proyecto" > README.md
git add README.md
git commit -q -m "Primer commit"
echo "Se agrega una segunda línea" >> README.md
git status --short
git add README.md
git commit -q -m "Agrega descripción"
git log --format=%s
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#  M README.md
# Agrega descripción
# Primer commit
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace git add?
# 2. ¿Qué muestra git status?
# 3. ¿Qué es un repositorio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Prepara los cambios para el commit
# 2. El estado de los archivos (modificados, preparados)
# 3. Una carpeta con la historia de versiones del proyecto
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando guarda una versión en el historial?
# - A) git commit
# - B) git save
# - C) git push
# - D) git add
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. commit guarda la foto de los cambios preparados.
# 
# </details>

# ## SH3.2 · Ramas y fusiones
# 
# ### Explicado fácil
# Una rama es una línea del tiempo paralela: puedes probar una idea nueva sin dañar la versión que funciona, y si sale bien, la unes. Es como escribir un borrador aparte antes de pasarlo al documento final.
# 
# ### Desarrollo
# Una **rama** es un puntero a una línea de commits; la principal suele llamarse `main`. Permite trabajar en una función sin romper lo estable.
# 
# ```bash
# git switch -c nueva-funcion     # crear y cambiar
# # ... commits ...
# git switch main
# git merge nueva-funcion
# git branch -d nueva-funcion
# ```
# 
# Si dos ramas cambiaron la misma línea hay un **conflicto**: Git marca `<<<<<<<`, `=======`, `>>>>>>>`; eliges el contenido final, haces `git add` y `git commit`.
# 
# ### Sintaxis clave
# 
# ```bash
# git switch -c rama
# git branch
# git merge rama
# git branch -d rama
# conflictos
# ```
# 


ejecutar("sh", r'''git init -q
echo "version 1" > app.txt
git add . && git commit -q -m "Versión inicial"
git switch -q -c nueva-funcion
echo "funcion nueva" >> app.txt
git commit -q -am "Agrega función nueva"
git switch -q main
git merge -q nueva-funcion
cat app.txt
git log --format=%s
git branch
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# version 1
# funcion nueva
# Agrega función nueva
# Versión inicial
# * main
#   nueva-funcion
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve una rama?
# 2. ¿Qué es un conflicto de fusión?
# 3. ¿Cómo creas y cambias a una rama nueva?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para trabajar en cambios aislados sin afectar la principal
# 2. Dos ramas cambian la misma parte del archivo
# 3. git switch -c nombre
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando une los cambios de otra rama a la actual?
# - A) git merge
# - B) git join
# - C) git combine
# - D) git push
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. git merge incorpora los cambios de otra rama.
# 
# </details>

# ## SH3.3 · Repositorios remotos y GitHub
# 
# ### Explicado fácil
# GitHub es como una nube para tus repositorios: guardas allí una copia, la comparten otros y todos pueden proponer cambios. Es el portafolio de los programadores.
# 
# ### Desarrollo
# Un **remoto** es una copia del repositorio en otro lugar (GitHub, GitLab).
# 
# ```bash
# git clone https://github.com/usuario/proyecto.git
# git remote add origin URL
# git push -u origin main
# git pull            # trae y fusiona
# git fetch           # solo trae
# ```
# 
# Flujo en equipo: rama → commits → `push` → *pull request* → revisión → fusión. `.gitignore` lista lo que no se versiona (contraseñas, `node_modules`, archivos temporales). **Nunca subas secretos.**
# 
# ### Sintaxis clave
# 
# ```bash
# git clone url
# git remote add origin url
# git push
# git pull
# pull request
# .gitignore
# ```
# 


ejecutar("sh", r'''git init -q
echo "datos/\n*.log\n.env" > .gitignore
cat .gitignore
git add .gitignore && git commit -q -m "Agrega .gitignore"
git remote add origin https://github.com/usuario/proyecto.git
git remote -v
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# datos/\n*.log\n.env
# origin	https://github.com/usuario/proyecto.git (fetch)
# origin	https://github.com/usuario/proyecto.git (push)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve .gitignore?
# 2. ¿Qué es un pull request?
# 3. ¿Qué diferencia hay entre fetch y pull?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para indicar qué archivos Git no debe versionar
# 2. Una propuesta de cambios para revisar y fusionar
# 3. fetch solo trae; pull trae y fusiona
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando sube tus commits al repositorio remoto?
# - A) git fetch
# - B) git pull
# - C) git push
# - D) git clone
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. push envía tus commits al remoto.
# 
# </details>

# ## SH3.4 · Deshacer errores y buenas prácticas
# 
# ### Explicado fácil
# Equivocarse es normal y Git lo sabe: puedes ver qué cambió, deshacer un cambio o volver a una versión anterior sin perder el resto de la historia.
# 
# ### Desarrollo
# ```bash
# git diff                  # qué cambió
# git restore archivo       # descarta cambios sin commit
# git revert <commit>       # crea un commit que deshace otro (seguro en ramas compartidas)
# git stash                 # guarda cambios temporalmente
# git stash pop
# ```
# 
# `git reset` mueve la rama y es **peligroso** si ya subiste los commits. Buenas prácticas: commits pequeños, mensajes claros, ramas cortas y revisar con `git diff` antes de `git add`.
# 
# #### 💬 Conversación de estudio: «Git: la máquina del tiempo»
# 
# **Líder Carla:** Git guarda versiones de tu proyecto. ¿Cómo empiezas?
# 
# **Dev Joaquín:** git init, luego git add y git commit -m "mensaje".
# 
# **Carla:** ¿Y para trabajar en una función nueva sin romper nada?
# 
# **Joaquín:** Creo una rama con git switch -c mi-funcion, trabajo, y luego fusiono con git merge.
# 
# **Carla:** ¿Y si me equivoqué?
# 
# **Joaquín:** git restore deshace cambios del archivo; git revert crea un commit que deshace otro, sin reescribir la historia compartida. Y con GitHub subo todo con git push.
# 
# ### Sintaxis clave
# 
# ```bash
# git diff
# git restore
# git revert
# git stash
# commits pequeños
# mensajes claros
# ```
# 


ejecutar("sh", r'''git init -q
echo "texto original" > nota.txt
git add . && git commit -q -m "Nota inicial"
echo "cambio por error" > nota.txt
git diff --stat | tail -1
git restore nota.txt
cat nota.txt
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
#  1 file changed, 1 insertion(+), 1 deletion(-)
# texto original
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace git revert?
# 2. ¿Para qué sirve git stash?
# 3. ¿Qué NO se debe subir a un repositorio?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Crea un commit que deshace otro
# 2. Para guardar cambios temporalmente
# 3. Contraseñas, claves y secretos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando descarta los cambios no guardados de un archivo?
# - A) git restore
# - B) git erase
# - C) git undo
# - D) git push
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. git restore devuelve el archivo al último commit.
# 
# </details>

# # Bloque SH4

# ## SH4.1 · Scripts robustos: set -euo pipefail y funciones
# 
# ### Explicado fácil
# Un script frágil sigue adelante aunque algo falle, y puede borrar lo que no debe. Un script robusto se detiene al primer error y avisa claramente.
# 
# ### Desarrollo
# Cabecera recomendada: `#!/usr/bin/env bash` y `set -euo pipefail`. Entrecomilla variables (`"$var"`), usa `local` dentro de funciones, `[[ ]]` para condiciones, `mktemp` para temporales y `trap` para limpiar.
# 
# ```bash
# #!/usr/bin/env bash
# set -euo pipefail
# tmp=$(mktemp -d)
# trap 'rm -rf "$tmp"' EXIT
# uso() { echo "uso: $0 archivo" >&2; exit 1; }
# [[ $# -ge 1 ]] || uso
# ```
# 
# **ShellCheck** detecta errores comunes automáticamente.
# 
# ### Sintaxis clave
# 
# ```bash
# set -euo pipefail
# "$var"
# trap
# local
# getopts
# mktemp
# [[ ]]
# ShellCheck
# ```
# 


ejecutar("sh", r'''#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
saludar() {
  local nombre="${1:-mundo}"
  echo "Hola, $nombre"
}
saludar
saludar "Ana"
echo "carpeta temporal existe: $([[ -d $tmp ]] && echo sí || echo no)"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Hola, mundo
# Hola, Ana
# carpeta temporal existe: sí
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve trap ... EXIT?
# 2. ¿Por qué entrecomillar "\$var"?
# 3. ¿Qué detecta ShellCheck?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para ejecutar limpieza al terminar
# 2. Para evitar romper el valor con espacios
# 3. Errores y malas prácticas en scripts
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué hace set -u?
# - A) Muestra cada comando
# - B) Falla si usas una variable no definida
# - C) Desactiva funciones
# - D) Ignora errores
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Evita errores por variables vacías.
# 
# </details>

# ## SH4.2 · grep, sed y awk: el trío del texto
# 
# ### Explicado fácil
# Estas tres herramientas son como tijeras, corrector y calculadora para archivos de texto: grep busca, sed reemplaza, awk calcula por columnas.
# 
# ### Desarrollo
# ```bash
# grep -E "error|fallo" app.log          # regex extendida
# sed 's/viejo/nuevo/g' texto.txt        # sustituir (-i edita en el sitio)
# awk -F',' '{suma += $3} END {print suma}' ventas.csv
# awk -F',' 'NR > 1 && $3 > 100 {print $1}' ventas.csv   # NR = n.º de línea
# ```
# 
# `awk` divide cada línea en campos (`$1`, `$2`, `NF` = cantidad). Con `sort | uniq -c`, `cut`, `tr` y `xargs` se arman tuberías potentes; para JSON existe `jq`.
# 
# ### Sintaxis clave
# 
# ```bash
# grep -E
# sed s///g
# awk -F
# NR / NF
# sort | uniq -c
# cut
# tr
# xargs
# jq
# ```
# 


ejecutar("sh", r'''cat > ventas.csv <<EOF
ciudad,producto,total
Quito,Mouse,15
Guayaquil,Laptop,800
Quito,Laptop,800
Cuenca,Silla,60
EOF
awk -F, 'NR>1 {t[$1]+=$3} END {for (c in t) print c, t[c]}' ventas.csv | sort
grep -c Laptop ventas.csv
sed -n '2,3p' ventas.csv
cut -d, -f2 ventas.csv | tail -n +2 | sort | uniq -c | sort -rn | head -2
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# Cuenca 60
# Guayaquil 800
# Quito 815
# 2
# Quito,Mouse,15
# Guayaquil,Laptop,800
#       2 Laptop
#       1 Silla
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace sed -i?
# 2. ¿Qué hace grep -v?
# 3. ¿Qué herramienta procesa JSON?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Edita el archivo en el sitio
# 2. Muestra líneas que NO coinciden
# 3. jq
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué variable de awk guarda el número de campos de la línea?
# - A) FS
# - B) NF
# - C) OFS
# - D) NR
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. NF = number of fields.
# 
# </details>

# ## SH4.3 · Procesos, señales y servicios
# 
# ### Explicado fácil
# Un proceso es un programa en marcha. Puedes verlo, pausarlo, avisarle que termine y, si no obedece, forzarlo. systemd es el jefe que arranca los servicios del sistema.
# 
# ### Desarrollo
# ```bash
# ps aux | head; top; pgrep nginx
# ./tarea.sh &          # segundo plano
# jobs; fg; bg
# nohup ./servidor &    # sobrevive al cerrar la terminal
# kill -TERM 1234       # pedir que termine
# kill -KILL 1234       # forzar (último recurso)
# systemctl status nginx
# journalctl -u nginx -f
# crontab -e            # programar:  0 2 * * *  /ruta/respaldo.sh
# ```
# 
# Primero se pide terminar (`TERM`) y solo si no responde se fuerza (`KILL`).
# 
# ### Sintaxis clave
# 
# ```bash
# ps
# top
# kill -TERM
# nohup
# systemctl
# journalctl
# cron
# lsof
# ss
# ```
# 


ejecutar("sh", r'''sleep 30 &
pid=$!
echo "lanzado en segundo plano"
kill -TERM "$pid"
wait "$pid" 2>/dev/null || true
if kill -0 "$pid" 2>/dev/null; then echo "sigue vivo"; else echo "proceso terminado"; fi
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# lanzado en segundo plano
# proceso terminado
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace systemctl enable?
# 2. ¿Cómo ver logs de un servicio?
# 3. ¿Qué programa tareas periódicas?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Hace que el servicio inicie con el sistema
# 2. journalctl -u servicio
# 3. cron
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué señal pide amablemente que un proceso termine?
# - A) SIGSTOP
# - B) SIGTERM
# - C) SIGUSR1
# - D) SIGKILL
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. SIGTERM permite limpieza; SIGKILL no.
# 
# </details>

# ## SH4.4 · Permisos, usuarios y seguridad básica
# 
# ### Explicado fácil
# Cada archivo tiene dueño, grupo y reglas sobre quién puede leer, escribir o ejecutar. Dar permisos de más es dejar la puerta sin llave.
# 
# ### Desarrollo
# Los permisos se aplican a usuario, grupo y otros: `chmod 750 archivo`, `chown usuario:grupo archivo`. **Mínimo privilegio:** da solo el acceso necesario. En SSH usa **claves** en vez de contraseñas.
# 
# ```bash
# ssh-keygen -t ed25519
# chmod 700 ~/.ssh && chmod 600 ~/.ssh/id_ed25519
# sudo ufw allow 22/tcp && sudo ufw enable
# ```
# 
# Desactiva el acceso `root` y por contraseña en el servidor, mantén el sistema actualizado y considera `fail2ban`.
# 
# ### Sintaxis clave
# 
# ```bash
# chmod 750
# chown
# sudo
# ssh-keygen
# ~/.ssh
# ufw
# fail2ban
# mínimo privilegio
# ```
# 


ejecutar("sh", r'''f=$(mktemp)
chmod 640 "$f"
stat -c "%a %A" "$f"
chmod u+x "$f"
stat -c "%a %A" "$f"
rm -f "$f"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 640 -rw-r-----
# 740 -rwxr-----
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el mínimo privilegio?
# 2. ¿Qué permisos debe tener una clave SSH privada?
# 3. ¿Qué ventaja tienen las claves SSH?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Dar solo los permisos necesarios
# 2. 600
# 3. Más seguras que las contraseñas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué permisos da chmod 750?
# - A) rwxrwxrwx
# - B) rw-r--r--
# - C) r-x------
# - D) rwxr-x---
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. 7 = rwx, 5 = r-x, 0 = ---.
# 
# </details>

# ## SH4.5 · Redes desde la terminal
# 
# ### Explicado fácil
# Con unos comandos puedes preguntar si un servidor responde, descargar datos de una API y ver qué puertos están abiertos, sin abrir el navegador.
# 
# ### Desarrollo
# ```bash
# curl -fsSL https://ejemplo.com/api
# curl -sS -X POST -H 'Content-Type: application/json' -d '{"a":1}' URL
# ping -c 3 ejemplo.com
# dig ejemplo.com
# ss -tulpn             # puertos en escucha
# nc -zv host 22        # probar conexión
# rsync -avz carpeta/ usuario@host:/destino/
# ssh -L 8080:localhost:80 usuario@host    # túnel
# ```
# 
# `curl -f` falla ante errores HTTP; `-L` sigue redirecciones. **No ejecutes** `curl … | bash` de fuentes desconocidas.
# 
# ### Sintaxis clave
# 
# ```bash
# curl -fsSL
# wget
# dig
# ss -tulpn
# nc
# rsync
# scp
# túnel SSH
# jq
# ```
# 


ejecutar("sh", r'''echo '{"usuarios":[{"nombre":"Ana","edad":28},{"nombre":"Luis","edad":19}]}' > datos.json
python3 -c "import json;d=json.load(open('datos.json'));print([u['nombre'] for u in d['usuarios'] if u['edad']>20])"
# con jq (si está instalado): jq -r '.usuarios[] | select(.edad>20) | .nombre' datos.json
rm datos.json
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['Ana']
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué comando lista puertos en escucha?
# 2. ¿Qué herramienta copia solo diferencias?
# 3. ¿Qué hace dig?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. ss -tulpn
# 2. rsync
# 3. Consulta DNS
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué opción de curl hace que falle ante errores HTTP?
# - A) -n
# - B) -x
# - C) -f
# - D) -z
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. curl -f.
# 
# </details>

# ## SH4.6 · Git avanzado: rebase, bisect y recuperación
# 
# ### Explicado fácil
# Git guarda toda la historia, así que casi nada se pierde. Con rebase ordenas tu historia, con bisect encuentras qué cambio rompió algo y con reflog recuperas lo que creías borrado.
# 
# ### Desarrollo
# ```bash
# git rebase -i HEAD~3      # reordenar, unir (squash), editar commits
# git rebase main           # actualizar tu rama
# git cherry-pick <commit>
# git bisect start; git bisect bad; git bisect good <commit>   # búsqueda binaria del error
# git reflog                # historial de movimientos de HEAD: salva commits "perdidos"
# ```
# 
# **Regla de oro:** no reescribas historia que ya compartiste. `git worktree` permite varias ramas en carpetas separadas; los *hooks* automatizan comprobaciones antes del commit.
# 
# #### 💬 Conversación de estudio: «Bash robusto»
# 
# **Ingeniera Mariana:** Mi script sigue después de un error y borra cosas.
# 
# **Mentor Diego:** Empieza con set -euo pipefail: se detiene al fallar un comando, al usar una variable sin definir o si falla una parte de la tubería.
# 
# **Mariana:** ¿Y para procesar texto?
# 
# **Diego:** grep filtra, sed sustituye y awk trabaja por columnas. También usa comillas en las variables.
# 
# **Mariana:** Y en Git, ¿para qué rebase?
# 
# **Diego:** Para dejar el historial lineal antes de compartir; git bisect encuentra el commit que introdujo un error; y git reflog te salva de casi todo.
# 
# ### Sintaxis clave
# 
# ```bash
# rebase -i
# cherry-pick
# stash
# bisect
# reflog
# reset
# revert
# worktree
# hooks
# ```
# 


ejecutar("sh", r'''cd "$(mktemp -d)"
git init -q
git config user.email a@b.c; git config user.name Ana
for i in 1 2 3 4; do echo "v$i" > f.txt; git add f.txt; git commit -q -m "cambio $i"; done
git log --format=%s | cat
git reset -q --hard HEAD~2
echo "tras reset:" ; git log --format=%s | cat
echo "reflog conserva lo borrado:"; git reflog --format=%gs | head -3
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# cambio 4
# cambio 3
# cambio 2
# cambio 1
# tras reset:
# cambio 2
# cambio 1
# reflog conserva lo borrado:
# reset: moving to HEAD~2
# commit: cambio 4
# commit: cambio 3
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué hace git bisect?
# 2. ¿Cuándo NO usar rebase?
# 3. ¿Diferencia entre reset y revert?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Encuentra el commit que introdujo un fallo
# 2. En ramas ya compartidas
# 3. reset mueve la rama; revert crea un commit que deshace
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando recupera commits que parecían perdidos?
# - A) git clean
# - B) git stash
# - C) git reflog
# - D) git fetch
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. El reflog registra los movimientos de HEAD.
# 
# </details>

# # Bloque SH5

# ## SH5.1 · Automatización avanzada y buenas prácticas de scripting
# 
# ### Explicado fácil
# Un senior convierte tareas repetidas en herramientas confiables: con parámetros, ayuda, registros y pruebas.
# 
# ### Desarrollo
# Estructura de un buen script: función `main`, validación de argumentos, `--help`, logs a *stderr* con niveles, **códigos de salida** significativos, **idempotencia** (ejecutarlo dos veces no rompe nada), bloqueo con `flock` y reintentos con retroceso.
# 
# ```bash
# main() { validar "$@"; procesar; }
# log() { echo "[$(date +%T)] $*" >&2; }
# exec 9>/tmp/job.lock; flock -n 9 || exit 0
# printf '%s\n' "${archivos[@]}" | xargs -P4 -n1 ./procesar.sh
# ```
# 
# Pruebas con **bats**; formato con `shfmt`.
# 
# ### Sintaxis clave
# 
# ```bash
# main()
# --help
# stderr
# idempotencia
# flock
# xargs -P
# bats
# shfmt
# ```
# 


ejecutar("sh", r'''#!/usr/bin/env bash
set -euo pipefail
log() { echo "[$(date +%H:%M:%S)] $*" >&2; }
reintentar() {
  local n=0 max=3
  until "$@"; do
    n=$((n+1)); [[ $n -ge $max ]] && return 1
    echo "reintento $n"
  done
}
intentos=0
falla_dos_veces() { intentos=$((intentos+1)); [[ $intentos -ge 3 ]]; }
reintentar falla_dos_veces && echo "exitoso tras $intentos intentos"
''')


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# reintento 1
# reintento 2
# exitoso tras 3 intentos
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve flock?
# 2. ¿Dónde se escriben los logs de un script?
# 3. ¿Cuándo pasar de Bash a Python?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para evitar ejecuciones simultáneas
# 2. En stderr
# 3. Con lógica compleja o scripts muy largos
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa que un script sea idempotente?
# - A) Que es rápido
# - B) Que usa sudo
# - C) Que no tiene errores
# - D) Que ejecutarlo varias veces da el mismo resultado final
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. Repetirlo no rompe nada.
# 
# </details>

# ## SH5.2 · Docker y contenedores
# 
# ### Explicado fácil
# Un contenedor es una caja sellada con tu programa y todo lo que necesita: funciona igual en tu computadora y en el servidor.
# 
# ### Desarrollo
# Una **imagen** es una plantilla de solo lectura; un **contenedor** es una instancia en ejecución.
# 
# ```dockerfile
# FROM python:3.12-slim
# WORKDIR /app
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt
# COPY . .
# USER 1000
# CMD ["python", "app.py"]
# ```
# 
# ```bash
# docker build -t miapp .
# docker run -p 8080:80 -v datos:/data miapp
# ```
# 
# Buenas prácticas: compilaciones multietapa, imágenes mínimas, orden de capas para aprovechar la caché, `.dockerignore`, usuario no root y **sin secretos** dentro de la imagen.
# 
# ### Fórmulas y reglas
# 
# ```bash
# Dockerfile
# multietapa
# docker run -p -v
# compose
# .dockerignore
# USER no root
# Trivy
# ```
# 

# ### Otro ejemplo
# 
# ```
# # Dockerfile multietapa para una app Go
# FROM golang:1.24 AS build
# WORKDIR /src
# COPY go.mod go.sum ./
# RUN go mod download
# COPY . .
# RUN CGO_ENABLED=0 go build -o /app ./cmd/app
# 
# FROM gcr.io/distroless/static
# COPY --from=build /app /app
# USER nonroot
# EXPOSE 8080
# ENTRYPOINT ["/app"]
# ```

# ### Ejercicios
# 1. ¿Qué diferencia hay entre imagen y contenedor?
# 2. ¿Para qué sirve docker compose?
# 3. ¿Por qué usar USER no root?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. La imagen es la plantilla; el contenedor es una instancia en ejecución
# 2. Para definir y levantar varios servicios juntos
# 3. Para reducir el riesgo si hay una intrusión
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué ventaja da una construcción multietapa?
# - A) Evita usar caché
# - B) Imagen final más pequeña y segura
# - C) Solo sirve en Windows
# - D) Más lenta
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Solo se copia el resultado final.
# 
# </details>

# ## SH5.3 · CI/CD con GitHub Actions
# 
# ### Explicado fácil
# Cada vez que subes código, un robot lo revisa, lo prueba, lo empaqueta y, si todo sale bien, lo despliega. Así los errores se detectan en minutos.
# 
# ### Desarrollo
# **CI**: compilar, analizar y probar en cada cambio. **CD**: publicar y desplegar. En GitHub Actions los flujos viven en `.github/workflows/*.yml`.
# 
# ```yaml
# name: ci
# on: [push, pull_request]
# jobs:
#   test:
#     runs-on: ubuntu-latest
#     steps:
#       - uses: actions/checkout@v4
#       - run: pip install -r requirements.txt
#       - run: pytest
# ```
# 
# Usa *matrices* (varias versiones), caché, artefactos, **secretos** del repositorio y entornos con aprobación. Estrategias de despliegue: azul/verde y *canary*. Métricas DORA miden la salud de la entrega.
# 
# ### Fórmulas y reglas
# 
# ```bash
# workflow YAML
# on: push
# jobs / steps
# matrix
# secrets
# azul/verde
# canary
# DORA
# ```
# 

# ### Otro ejemplo
# 
# ```
# name: CI
# on: [push, pull_request]
# jobs:
#   prueba:
#     runs-on: ubuntu-latest
#     strategy:
#       matrix:
#         python: ["3.11", "3.12"]
#     steps:
#       - uses: actions/checkout@v4
#       - uses: actions/setup-python@v5
#         with: { python-version: ${{ matrix.python }} }
#       - run: pip install -r requirements.txt
#       - run: pytest -q
# ```

# ### Ejercicios
# 1. ¿Qué hace una matriz (matrix)?
# 2. ¿Qué es el despliegue canary?
# 3. ¿Qué mide DORA?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Ejecuta el mismo job con varias combinaciones
# 2. Liberar a un pequeño grupo antes que a todos
# 3. La eficacia de la entrega de software
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Dónde se guardan las contraseñas de un workflow?
# - A) En Secrets
# - B) En el YAML
# - C) En el README
# - D) En el commit
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Secrets cifrados del repositorio.
# 
# </details>

# ## SH5.4 · Infraestructura como código: Terraform y Ansible
# 
# ### Explicado fácil
# En vez de hacer clic en consolas para crear servidores, escribes un archivo que describe lo que quieres y la herramienta lo construye siempre igual.
# 
# ### Desarrollo
# **Terraform** (declarativo) describe infraestructura en archivos `.tf`; ciclo `init → plan → apply → destroy`; el **estado** se guarda en un backend remoto con bloqueo. **Ansible** configura servidores con *playbooks* YAML por SSH, de forma idempotente.
# 
# ```hcl
# resource "aws_s3_bucket" "datos" {
#   bucket = "mi-bucket-datos"
# }
# ```
# 
# Beneficios: reproducibilidad, revisión por *pull request*, detección de *drift*. Los secretos se manejan con Vault o gestores equivalentes, nunca en el repositorio.
# 
# ### Sintaxis clave
# 
# ```bash
# Terraform
# init / plan / apply
# state
# módulos
# Ansible
# playbook
# drift
# Vault
# ```
# 


ejecutar("sh", r'''resource "aws_s3_bucket" "datos" {
  bucket = "mi-empresa-datos-${var.entorno}"
  tags   = { entorno = var.entorno }
}
variable "entorno" { type = string }
output "bucket" { value = aws_s3_bucket.datos.id }

# Ciclo: terraform init → plan → apply
''')


# ### Ejercicios
# 1. ¿Dónde debe guardarse el state en un equipo?
# 2. ¿Qué es la deriva (drift)?
# 3. ¿Terraform o Ansible: cuál es declarativo para infraestructura?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. En un backend remoto con bloqueo
# 2. Cuando la realidad difiere del código
# 3. Terraform
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué comando muestra los cambios antes de aplicarlos?
# - A) terraform init
# - B) terraform plan
# - C) terraform fmt
# - D) terraform apply
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. plan es la vista previa.
# 
# </details>

# ## SH5.5 · Operación: monitoreo, incidentes y SRE
# 
# ### Explicado fácil
# Cuando algo falla a las 3 a.m., necesitas saber qué pasó, arreglarlo rápido y aprender para que no se repita. Eso es operar como un senior.
# 
# ### Desarrollo
# **Observabilidad:** métricas (Prometheus + Grafana), logs centralizados (Loki/ELK) y trazas (OpenTelemetry). Las alertas deben basarse en **síntomas del usuario**, no en ruido. **SLI** = medida, **SLO** = objetivo, **SLA** = contrato; el *presupuesto de errores* es $1-\text{SLO}$.
# 
# Por ejemplo, con SLO de $99{,}9\,\%$ al mes (≈ 43 800 min) se toleran unos $43{,}8$ min de caída.
# 
# **Incidentes:** detectar → mitigar primero → diagnosticar → comunicar → *postmortem sin culpables*. Mantén *runbooks* y respaldos con la regla **3-2-1** (3 copias, 2 medios, 1 fuera del sitio), probando la restauración.
# 
# #### 💬 Conversación de estudio: «Del script a la infraestructura»
# 
# **Ingeniero Lautaro:** ¿Cómo pasamos del servidor hecho a mano a algo repetible?
# 
# **SRE Natalia:** Con contenedores: Docker empaqueta la app con sus dependencias. Luego CI/CD, por ejemplo GitHub Actions, que prueba y construye en cada cambio.
# 
# **Lautaro:** ¿Y los servidores?
# 
# **Natalia:** Infraestructura como código: Terraform describe lo que existe y Ansible lo configura. Se revisa, se versiona y se repite.
# 
# **Lautaro:** ¿Y cuando algo se cae?
# 
# **Natalia:** Monitoreo, alertas, un plan de incidentes y un análisis posterior sin culpables para que no se repita.
# 
# ### Fórmulas y reglas
# 
# ```bash
# Prometheus
# Grafana
# SLI / SLO
# presupuesto de errores
# runbook
# postmortem sin culpa
# respaldo 3-2-1
# ```
# 

# ### Otro ejemplo
# 
# ```
# Plantilla de postmortem:
# 1. Resumen e impacto (quién, cuánto tiempo)
# 2. Línea de tiempo
# 3. Causa raíz (los 5 porqués)
# 4. Qué salió bien / qué salió mal
# 5. Acciones con responsable y fecha
# 6. Lecciones aprendidas
# ```

# ### Ejercicios
# 1. ¿Qué es un SLO?
# 2. ¿Qué hacer primero en un incidente?
# 3. ¿Qué es un runbook?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Un objetivo de nivel de servicio medible
# 2. Mitigar el impacto
# 3. Una guía paso a paso para resolver un problema operativo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué significa la regla de respaldo 3-2-1?
# - A) 1 copia diaria
# - B) 3 copias, 2 medios distintos, 1 fuera del sitio
# - C) Nada
# - D) 3 servidores y 2 nubes
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Resiliencia ante fallos.
# 
# </details>
