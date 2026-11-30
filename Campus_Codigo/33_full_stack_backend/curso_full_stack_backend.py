#!/usr/bin/env python
# coding: utf-8

# # Full Stack: Backend
# 
# HTTP y APIs REST, FastAPI y Express, capas, bases de datos y transacciones, autenticación, seguridad OWASP, asincronía, pruebas, Docker, CI/CD, observabilidad y diseño de sistemas.
# 
# > **Cuaderno completo del curso, con formato de libro de texto.** Cada tema trae: idea intuitiva, desarrollo (definiciones y resultados), fórmulas en notación matemática, ejemplo resuelto, comprobación con código ejecutable, ejercicios con respuesta y un problema de autoevaluación. Ejecuta las celdas **en orden** (Shift+Enter): los temas se apoyan en los anteriores.
# 
# Versión en archivos sueltos: carpeta de este curso (un archivo por tema).

# ## Índice
# - **BE1**: 1. Cliente, servidor y el protocolo HTTP; 2. Diseño de una API REST; 3. Un servidor web con Python (FastAPI) y Node (Express); 4. Estructura por capas y lógica de negocio
# - **BE2**: 1. Bases de datos: SQL, ORM y transacciones; 2. Autenticación y autorización: contraseñas, sesiones y JWT; 3. Validación, errores y seguridad de la API (OWASP); 4. Asincronía, colas y caché (Redis)
# - **BE3**: 1. Pruebas de backend y calidad; 2. Docker, CI/CD y despliegue; 3. Observabilidad: logs, métricas y trazas; 4. Monolito, microservicios y diseño de sistemas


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


# # Bloque BE1

# ## BE1.1 · Cliente, servidor y el protocolo HTTP
# 
# ### Explicado fácil
# Como pedir comida por ventanilla: tú (cliente) haces un pedido con un formato; la cocina (servidor) responde con tu plato y una nota de estado.
# 
# ### Desarrollo
# El **cliente** (navegador, app) envía una **petición HTTP**: método (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), URL, cabeceras (*headers*) y a veces un cuerpo (*body*, normalmente JSON). El **servidor** responde con un **código de estado** (2xx éxito, 3xx redirección, 4xx error del cliente, 5xx error del servidor), cabeceras y cuerpo.
# 
# ```
# GET /usuarios/42 HTTP/1.1
# Host: api.ejemplo.com
# Accept: application/json
# 
# HTTP/1.1 200 OK
# Content-Type: application/json
# {"id": 42, "nombre": "Ana"}
# ```
# 
# HTTPS cifra la comunicación; DNS traduce el nombre del sitio a una dirección IP.
# 
# ### Fórmulas y reglas
# 
# ```
# petición: método + URL + headers + body
# respuesta: código + headers + body
# 2xx / 4xx / 5xx
# HTTPS
# DNS
# ```
# 

# ### Otro ejemplo
# 
# ```
# GET /api/productos/7 HTTP/1.1
# Host: tienda.com
# Authorization: Bearer <token>
# 
# → 200 OK
# Content-Type: application/json
# {"id":7,"nombre":"Mouse","precio":15.0}
# ```

# ### Ejercicios
# 1. ¿Qué significa que HTTP no tiene estado?
# 2. ¿Qué hace DNS?
# 3. ¿Qué método crea un recurso?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Cada petición es independiente
# 2. Traduce dominios a IP
# 3. POST
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué familia de códigos indica un error del cliente?
# - A) 3xx
# - B) 4xx
# - C) 5xx
# - D) 2xx
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Ej.: 400, 401, 404.
# 
# </details>

# ## BE1.2 · Diseño de una API REST
# 
# ### Explicado fácil
# Una API bien diseñada se entiende sin manual: los sustantivos son recursos y los verbos HTTP son las acciones.
# 
# ### Desarrollo
# Diseño REST: **recursos en plural** (`/usuarios`, `/usuarios/42/pedidos`), métodos con semántica clara y códigos correctos: `201` al crear, `204` sin contenido, `404` no existe, `409` conflicto, `422` validación fallida. Filtros, orden y paginación por *query*: `?ciudad=Quito&page=2&limit=20`. Versiona la API (`/v1`) y documéntala con **OpenAPI**. `GET`, `PUT` y `DELETE` deben ser **idempotentes** (repetirlos no cambia el resultado). Evita verbos en la URL: `POST /pedidos`, no `/crearPedido`.
# 
# ### Sintaxis clave
# 
# ```
# /recurso/{id}
# GET POST PUT PATCH DELETE
# paginación
# /v1
# OpenAPI
# idempotencia
# ```
# 


import json
# Simula un manejador REST mínimo (sin servidor) para ver la lógica
bd = {1:{"id":1,"nombre":"Mouse"}}
def manejar(metodo, ruta, cuerpo=None):
    partes = ruta.strip("/").split("/")
    if partes[0] != "productos": return 404, {"error":"no existe"}
    if metodo == "GET" and len(partes)==2:
        p = bd.get(int(partes[1])); return (200,p) if p else (404,{"error":"no encontrado"})
    if metodo == "POST":
        nuevo = {"id":max(bd)+1, **cuerpo}; bd[nuevo["id"]] = nuevo; return 201, nuevo
    return 405, {"error":"método no permitido"}
print(manejar("GET","/productos/1"))
print(manejar("POST","/productos",{"nombre":"Teclado"}))
print(manejar("GET","/productos/9"))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# (200, {'id': 1, 'nombre': 'Mouse'})
# (201, {'id': 2, 'nombre': 'Teclado'})
# (404, {'error': 'no encontrado'})
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué métodos son idempotentes?
# 2. ¿Cómo se pagina?
# 3. ¿Qué es OpenAPI?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. GET, PUT y DELETE
# 2. Con parámetros como page y limit
# 3. Una especificación para documentar APIs
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué código devuelve un POST que crea un recurso?
# - A) 201
# - B) 200
# - C) 204
# - D) 404
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. 201 Created.
# 
# </details>

# ## BE1.3 · Un servidor web con Python (FastAPI) y Node (Express)
# 
# ### Explicado fácil
# Un framework web es una cocina equipada: te da los fogones (rutas, validación, JSON) para que te concentres en la receta (tu lógica).
# 
# ### Desarrollo
# **FastAPI** (Python): rutas con decoradores, validación con Pydantic, documentación automática en `/docs`, asincronía. **Express** (Node): minimalista, con *middleware* encadenado.
# 
# ```python
# from fastapi import FastAPI, HTTPException
# app = FastAPI()
# usuarios = {1: "Ana"}
# @app.get("/usuarios/{id}")
# def leer(id: int):
#     if id not in usuarios: raise HTTPException(404, "No existe")
#     return {"id": id, "nombre": usuarios[id]}
# ```
# 
# Conceptos comunes: rutas, validación, middleware, inyección de dependencias, CORS y configuración por entorno (variables de entorno, no código).
# 
# ### Sintaxis clave
# 
# ```
# ruta
# validación
# middleware
# inyección de dependencias
# CORS
# configuración por entorno
# ```
# 


# FastAPI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
class Producto(BaseModel):
    nombre: str
    precio: float
bd = {}
@app.post("/productos", status_code=201)
def crear(p: Producto):
    bd[len(bd)+1] = p
    return {"id": len(bd), **p.model_dump()}
@app.get("/productos/{id}")
def leer(id: int):
    if id not in bd: raise HTTPException(404, "no encontrado")
    return bd[id]


# ### Ejercicios
# 1. ¿Qué es un middleware?
# 2. ¿Dónde ver la documentación automática?
# 3. ¿Qué es CORS?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Código que procesa peticiones antes o después del manejador
# 2. En /docs
# 3. Reglas sobre qué orígenes pueden llamar a la API
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué librería valida el cuerpo en FastAPI?
# - A) Jinja
# - B) Pydantic
# - C) Pandas
# - D) NumPy
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Modelos tipados.
# 
# </details>

# ## BE1.4 · Estructura por capas y lógica de negocio
# 
# ### Explicado fácil
# Un restaurante separa mesero, cocina y despensa. Un backend separa recepción de peticiones, reglas del negocio y acceso a datos.
# 
# ### Desarrollo
# Capas: **controladores/rutas** (HTTP) → **servicios** (reglas de negocio) → **repositorios** (acceso a datos) → base de datos. Ventajas: pruebas aisladas, cambios locales y reutilización. Los **DTO** separan lo que entra y sale de las entidades internas. La inyección de dependencias permite sustituir el repositorio por uno falso en pruebas. La arquitectura hexagonal lleva la idea más lejos: el negocio no depende de la base de datos ni del framework.
# 
# #### 💬 Conversación de estudio: «Qué pasa cuando abres una página»
# 
# **Mentora Gabriela:** Escribes una dirección y pulsas Enter. ¿Qué ocurre?
# 
# **Aprendiz Esteban:** El navegador, el cliente, envía una petición HTTP al servidor.
# 
# **Gabriela:** ¿Con qué método pide un recurso y con cuál lo crea?
# 
# **Esteban:** GET para leer y POST para crear. El servidor responde con un código: 200 si va bien, 404 si no existe, 500 si falló.
# 
# **Gabriela:** Y en una API REST, ¿cómo nombras los recursos?
# 
# **Esteban:** Con sustantivos: /usuarios y /usuarios/5. Y separo el código en capas: rutas, lógica de negocio y acceso a datos.
# 
# ### Sintaxis clave
# 
# ```
# controlador → servicio → repositorio → base de datos
# DTO
# inyección de dependencias
# hexagonal
# ```
# 


class RepoMemoria:
    def __init__(self): self.d = {}
    def guardar(self, k, v): self.d[k] = v
    def leer(self, k): return self.d.get(k)
class ServicioPedidos:
    def __init__(self, repo): self.repo = repo
    def crear(self, id, total, cliente_vip):
        if total <= 0: raise ValueError("total inválido")
        desc = 0.1 if cliente_vip else 0
        self.repo.guardar(id, round(total*(1-desc),2)); return self.repo.leer(id)
s = ServicioPedidos(RepoMemoria())
print(s.crear(1, 200, True), s.crear(2, 200, False))


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# 180.0 200
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Para qué sirve un repositorio?
# 2. ¿Qué ventaja da inyectar dependencias?
# 3. ¿Qué es un DTO?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Para aislar el acceso a datos
# 2. Cambiar o simular piezas en pruebas
# 3. Un objeto para transportar datos entre capas
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué capa contiene las reglas de negocio?
# - A) Base de datos
# - B) Servicio
# - C) Vista
# - D) Controlador
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Es independiente de HTTP y de la base.
# 
# </details>

# # Bloque BE2

# ## BE2.1 · Bases de datos: SQL, ORM y transacciones
# 
# ### Explicado fácil
# La base de datos es el archivo central. SQL es el idioma para preguntarle; el ORM traduce tus objetos a filas de tablas.
# 
# ### Desarrollo
# Relacionales (PostgreSQL, MySQL): tablas, claves primarias y foráneas, **índices**, normalización y transacciones **ACID** (atomicidad, consistencia, aislamiento, durabilidad). NoSQL: documentos (MongoDB), clave-valor (Redis), columnares, grafos; se elige según el patrón de acceso.
# 
# ```python
# cur.execute("SELECT * FROM usuarios WHERE email = %s", (email,))   # parametrizada
# ```
# 
# **Nunca** concatenes entradas en el SQL (inyección). Un **ORM** mapea tablas a objetos; vigila el problema **N+1** (una consulta por fila) y usa migraciones para versionar el esquema.
# 
# ### Sintaxis clave
# 
# ```
# ACID
# PK / FK
# índices
# ORM
# N+1
# migraciones
# consultas parametrizadas
# ```
# 


import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE cuentas(id INTEGER PRIMARY KEY, saldo REAL)")
con.executemany("INSERT INTO cuentas VALUES (?,?)", [(1,100.0),(2,50.0)])
con.commit()
try:
    with con:   # transacción: todo o nada
        con.execute("UPDATE cuentas SET saldo = saldo - 80 WHERE id = ?", (1,))
        con.execute("UPDATE cuentas SET saldo = saldo + 80 WHERE id = ?", (2,))
        if con.execute("SELECT saldo FROM cuentas WHERE id=1").fetchone()[0] < 30: raise ValueError("saldo mínimo")
except ValueError as e:
    print("revertido:", e)
print(con.execute("SELECT * FROM cuentas").fetchall())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# revertido: saldo mínimo
# [(1, 100.0), (2, 50.0)]
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué es el problema N+1?
# 2. ¿Qué evita las inyecciones SQL?
# 3. ¿Para qué sirven las migraciones?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Hacer una consulta extra por cada fila de un resultado
# 2. Consultas parametrizadas
# 3. Para versionar cambios del esquema
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué garantiza la atomicidad?
# - A) Cifrado
# - B) Velocidad
# - C) Que la transacción se complete toda o no se aplique nada
# - D) Orden alfabético
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Todo o nada.
# 
# </details>

# ## BE2.2 · Autenticación y autorización: contraseñas, sesiones y JWT
# 
# ### Explicado fácil
# Autenticar es mostrar tu cédula (quién eres); autorizar es ver si tu pase te deja entrar a esa sala (qué puedes hacer).
# 
# ### Desarrollo
# **Contraseñas:** jamás en texto plano; usa un hash lento con sal (**bcrypt, scrypt, Argon2**). **Sesiones:** el servidor guarda el estado y entrega una cookie `HttpOnly; Secure; SameSite`. **JWT:** token firmado con datos (*claims*) y expiración; sin estado en el servidor, pero difícil de revocar, así que usa vidas cortas.
# 
# **Autenticación** = quién eres; **autorización** = qué puedes hacer (RBAC: roles). OAuth2/OIDC permite «iniciar sesión con…». Activa **MFA** donde sea posible.
# 
# ### Sintaxis clave
# 
# ```
# hash + sal (bcrypt/Argon2)
# cookie HttpOnly
# JWT
# OAuth2
# RBAC
# MFA
# ```
# 


import hashlib, os, hmac, base64, json, time
def hash_pw(pw, sal=None):
    sal = sal or os.urandom(16)
    return sal, hashlib.scrypt(pw.encode(), salt=sal, n=2**14, r=8, p=1)
sal, h = hash_pw("claveSegura1")
_, h2 = hash_pw("claveSegura1", sal); _, h3 = hash_pw("otra", sal)
print("correcta:", hmac.compare_digest(h,h2), "incorrecta:", hmac.compare_digest(h,h3))
secreto = b"s3creto"
carga = base64.urlsafe_b64encode(json.dumps({"sub":"ana","exp":int(time.time())+900}).encode()).decode()
firma = hmac.new(secreto, carga.encode(), "sha256").hexdigest()[:16]
print("token:", carga[:20]+"...", firma)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# correcta: True incorrecta: False
# token: eyJzdWIiOiAiYW5hIiwg... e7f8eeefd25a72eb
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué diferencia hay entre autenticar y autorizar?
# 2. ¿Qué desventaja tiene JWT?
# 3. ¿Qué flags lleva una cookie de sesión segura?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Identidad vs permisos
# 2. Es difícil de revocar
# 3. HttpOnly, Secure y SameSite
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cómo se guardan las contraseñas?
# - A) Cifradas con la misma clave
# - B) Con hash lento y sal
# - C) Con MD5
# - D) En texto plano
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. bcrypt, scrypt o Argon2.
# 
# </details>

# ## BE2.3 · Validación, errores y seguridad de la API (OWASP)
# 
# ### Explicado fácil
# Todo lo que llega de fuera es sospechoso hasta demostrar lo contrario: valida, limita y registra.
# 
# ### Desarrollo
# Valida **en el servidor** tipo, rango, longitud y formato de toda entrada (la validación del cliente es solo comodidad). **OWASP Top 10** incluye: control de acceso roto, fallos criptográficos, **inyección** (SQL, comandos), diseño inseguro, configuración incorrecta, componentes vulnerables y fallos de registro.
# 
# Medidas: límite de tasa, CORS restrictivo, secretos fuera del código, actualizaciones de dependencias y **mensajes de error genéricos** hacia el cliente (el detalle va a los logs). Verifica siempre que el usuario puede acceder al recurso concreto (`/pedidos/42` ¿es suyo?).
# 
# ### Sintaxis clave
# 
# ```
# validación en servidor
# OWASP Top 10
# límite de tasa
# CORS
# secretos
# mensajes de error genéricos
# ```
# 


import sqlite3
con = sqlite3.connect(":memory:"); con.execute("CREATE TABLE u(nombre TEXT)"); con.execute("INSERT INTO u VALUES ('ana')")
entrada = "x' OR '1'='1"
inseguro = con.execute("SELECT * FROM u WHERE nombre = '" + entrada + "'").fetchall()
seguro   = con.execute("SELECT * FROM u WHERE nombre = ?", (entrada,)).fetchall()
print("concatenando:", inseguro)
print("parametrizada:", seguro)


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# concatenando: [('ana',)]
# parametrizada: []
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Dónde se valida?
# 2. ¿Qué es el control de acceso roto?
# 3. ¿Qué hace un límite de tasa?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Siempre en el servidor
# 2. Que un usuario acceda a datos que no le corresponden
# 3. Restringe peticiones por tiempo
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué previene la inyección SQL?
# - A) Más memoria
# - B) Ocultar la base
# - C) Consultas parametrizadas
# - D) HTTPS
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Separan código y datos.
# 
# </details>

# ## BE2.4 · Asincronía, colas y caché (Redis)
# 
# ### Explicado fácil
# Un restaurante no deja esperando al cliente mientras lava los platos: delega la tarea y sigue atendiendo.
# 
# ### Desarrollo
# **Asincronía:** `async/await` espera E/S sin bloquear. Las **tareas pesadas** (correos, imágenes, entrenamiento) van a colas con trabajadores (Celery, RQ, BullMQ) para responder rápido. **Caché:** resultados costosos en memoria (Redis, Memcached) con tiempo de vida (**TTL**).
# 
# ```python
# v = redis.get(clave)
# if v is None:
#     v = consulta_costosa()
#     redis.setex(clave, 300, v)     # cache-aside, 5 min
# ```
# 
# Lo difícil es **invalidar** la caché; y los trabajos deben ser idempotentes porque pueden reintentarse.
# 
# #### 💬 Conversación de estudio: «Seguridad antes que velocidad»
# 
# **Líder Fabiola:** ¿Cómo guardas las contraseñas?
# 
# **Dev Ricardo:** Nunca en texto plano: con hash lento y sal, por ejemplo bcrypt o argon2.
# 
# **Fabiola:** ¿Y la sesión del usuario?
# 
# **Ricardo:** Con cookies de sesión o un token JWT firmado y con expiración. Autenticación es saber quién eres; autorización, qué puedes hacer.
# 
# **Fabiola:** ¿Qué más cuidas?
# 
# **Ricardo:** Valido toda entrada, uso consultas parametrizadas contra inyección SQL y sigo las recomendaciones de OWASP. Las tareas lentas van a una cola y los datos repetidos a una caché como Redis.
# 
# ### Sintaxis clave
# 
# ```
# async/await
# cola
# trabajador
# Redis
# TTL
# cache-aside
# idempotencia
# ```
# 


import asyncio, time
async def consulta(n, seg):
    await asyncio.sleep(seg); return f"servicio {n}"
async def main():
    t = time.perf_counter()
    r = await asyncio.gather(consulta(1,.3), consulta(2,.3), consulta(3,.3))
    print(r, "tiempo ≈", round(time.perf_counter()-t,1), "s (en paralelo; en serie serían 0.9 s)")
asyncio.run(main())


# <details><summary>Resultado esperado (para comparar)</summary>
# 
# ```
# ['servicio 1', 'servicio 2', 'servicio 3'] tiempo ≈ 0.3 s (en paralelo; en serie serían 0.9 s)
# ```
# 
# </details>

# ### Ejercicios
# 1. ¿Qué tareas van a una cola?
# 2. ¿Qué hace asyncio.gather?
# 3. ¿Qué es cache-aside?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Las pesadas o lentas
# 2. Ejecuta corrutinas concurrentemente
# 3. Leer de la caché y, si falta, consultar la base y guardar
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Para qué sirve una caché con TTL?
# - A) Para cifrar
# - B) Para borrar la base
# - C) Para compilar
# - D) Para guardar resultados temporalmente y acelerar respuestas
# 
# <details><summary>Ver respuesta</summary>
# 
# **D**. El dato expira solo.
# 
# </details>

# # Bloque BE3

# ## BE3.1 · Pruebas de backend y calidad
# 
# ### Explicado fácil
# Las pruebas son la red de seguridad: te dejan cambiar el código sin miedo a romper lo que ya funcionaba.
# 
# ### Desarrollo
# **Pirámide de pruebas:** muchas unitarias (servicios, funciones puras), algunas de integración (API + base de datos real o contenedor de pruebas) y pocas de extremo a extremo. Herramientas: `pytest`, Jest, JUnit, Testcontainers, `httpx`/`supertest`. Los dobles de prueba (*mocks*) aíslan servicios externos; las pruebas de contrato protegen la integración y las de **carga** (k6) revelan cuellos de botella. Todo corre en CI.
# 
# ### Sintaxis clave
# 
# ```
# pirámide de pruebas
# pytest / Jest
# Testcontainers
# mocks
# contratos
# carga (k6)
# CI
# ```
# 


def test_crear_pedido_rechaza_total_negativo(cliente_api):
    r = cliente_api.post('/pedidos', json={'total': -5})
    assert r.status_code == 422

def test_crear_pedido_guarda_y_devuelve_id(cliente_api, bd):
    r = cliente_api.post('/pedidos', json={'total': 25})
    assert r.status_code == 201
    assert bd.contar('pedidos') == 1


# ### Ejercicios
# 1. ¿Qué es una prueba de integración?
# 2. ¿Qué es TDD?
# 3. ¿Para qué sirve k6?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Probar piezas juntas, como API más base de datos
# 2. Escribir la prueba antes del código
# 3. Para pruebas de carga
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuál es la base de la pirámide de pruebas?
# - A) Manuales
# - B) Unitarias
# - C) De carga
# - D) De extremo a extremo
# 
# <details><summary>Ver respuesta</summary>
# 
# **B**. Rápidas y numerosas.
# 
# </details>

# ## BE3.2 · Docker, CI/CD y despliegue
# 
# ### Explicado fácil
# Empaquetas tu app con todo lo que necesita en una caja que funciona igual en cualquier computador, y un robot la prueba y la entrega solo.
# 
# ### Desarrollo
# **Docker:** imagen (plantilla) y contenedor (instancia); Dockerfile multietapa; `docker compose` para varios servicios (API + base + caché). **CI/CD:** en cada cambio se instalan dependencias, se ejecutan linter y pruebas, se construye la imagen y se despliega. Estrategias: azul/verde, *canary* y *rollback* rápido. Opciones de ejecución: máquinas virtuales, Kubernetes o *serverless*. Principios **12-factor**: configuración en el entorno, procesos sin estado, logs a stdout.
# 
# ### Sintaxis clave
# 
# ```
# Dockerfile
# compose
# CI/CD
# Kubernetes
# serverless
# 12-factor
# azul/verde
# rollback
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# services:
#   api:
#     build: .
#     ports: ["8000:8000"]
#     environment:
#       DATABASE_URL: postgresql://app:${DB_PASS}@db:5432/tienda
#     depends_on: [db]
#   db:
#     image: postgres:16
#     environment: { POSTGRES_PASSWORD: ${DB_PASS} }
#     volumes: [datos:/var/lib/postgresql/data]
# volumes: { datos: {} }
# ```

# ### Ejercicios
# 1. ¿Qué hace docker compose?
# 2. ¿Qué es un despliegue canary?
# 3. ¿Qué es serverless?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Orquesta varios contenedores
# 2. Liberar a un pequeño grupo antes de todos
# 3. Ejecutar funciones sin administrar servidores
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué principio guarda la configuración en variables de entorno?
# - A) 12-factor
# - B) SOLID
# - C) ACID
# - D) DRY
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Una de las doce reglas de apps modernas.
# 
# </details>

# ## BE3.3 · Observabilidad: logs, métricas y trazas
# 
# ### Explicado fácil
# Cuando algo falla a las 3 a.m., los instrumentos del avión te dicen qué pasó sin adivinar.
# 
# ### Desarrollo
# Tres pilares: **logs estructurados** (JSON, con identificador de correlación), **métricas** (método RED: *Rate, Errors, Duration*; y USE para recursos; latencia p95/p99) y **trazas distribuidas** (OpenTelemetry). Herramientas: Prometheus, Grafana, Loki, ELK, Jaeger. Expón `/health`, define **SLO** (por ejemplo, 99,9 % de disponibilidad) y alertas basadas en síntomas del usuario, no en ruido.
# 
# ### Sintaxis clave
# 
# ```
# logs estructurados
# métricas RED
# trazas
# OpenTelemetry
# SLO
# /health
# alertas
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# {"ts":"2026-10-19T18:30:01Z","nivel":"error","ruta":"POST /pedidos",
#  "id_peticion":"a1b2c3","ms":1850,"error":"timeout en pagos"}
# 
# Métricas RED: Rate (rps) · Errors (%) · Duration (p95)
# ```

# ### Ejercicios
# 1. ¿Qué mide la latencia p95?
# 2. ¿Qué es una traza distribuida?
# 3. ¿Para qué un id de correlación?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. El tiempo bajo el cual responde el 95 % de las peticiones
# 2. El recorrido de una petición por varios servicios
# 3. Para seguir una petición en todos los logs
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Qué es un SLO?
# - A) Un framework
# - B) Un lenguaje
# - C) Un objetivo medible de nivel de servicio
# - D) Una base
# 
# <details><summary>Ver respuesta</summary>
# 
# **C**. Ej.: 99,9 % de peticiones en menos de 300 ms.
# 
# </details>

# ## BE3.4 · Monolito, microservicios y diseño de sistemas
# 
# ### Explicado fácil
# Una ciudad pequeña funciona con una sola alcaldía; una metrópolis necesita distritos con sus propias oficinas, pero entonces hay que coordinarlos.
# 
# ### Desarrollo
# **Monolito modular:** simple de desplegar y probar; ideal al inicio. **Microservicios:** despliegue y escalado independientes, pero con costos (red, consistencia, observabilidad, equipos). Comunicación síncrona (REST, gRPC) y asíncrona (eventos con Kafka/RabbitMQ). Patrones: *saga* (transacciones distribuidas), CQRS, *sharding* y réplicas de lectura. El **teorema CAP** dice que en una partición de red hay que elegir entre consistencia y disponibilidad. Antes de elegir, haz estimaciones: usuarios, peticiones por segundo, tamaño de datos.
# 
# #### 💬 Conversación de estudio: «Llevar el servicio a producción»
# 
# **Ingeniero Héctor:** Mi API funciona en mi computadora, pero cae en producción.
# 
# **Arquitecta Mónica:** ¿Tienes pruebas, Docker y un pipeline?
# 
# **Héctor:** Pruebas pocas.
# 
# **Mónica:** Primero pruebas automáticas; luego Docker para tener el mismo entorno en todos lados; y CI/CD para probar y desplegar en cada cambio. Después, observabilidad: logs, métricas y trazas.
# 
# **Héctor:** ¿Microservicios?
# 
# **Mónica:** No empieces ahí: un monolito bien organizado es más simple. Divide cuando un equipo o una parte necesite escalar o desplegarse por separado.
# 
# ### Sintaxis clave
# 
# ```
# monolito modular
# microservicios
# eventos
# saga
# CQRS
# sharding
# réplicas
# CAP
# estimaciones
# ```
# 

# *Ejemplo de referencia (no se ejecuta en este cuaderno).*
# 
# ```
# Estimación (ejemplo): 1 M de usuarios, 10 peticiones/día cada uno
# → 10 M/día ≈ 116 peticiones/segundo promedio, ~350 en pico (×3)
# → 1 instancia atiende ~100 rps → ≈ 4 instancias + balanceador
# → lecturas 90 %: caché + réplicas de lectura
# ```

# ### Ejercicios
# 1. ¿Qué es consistencia eventual?
# 2. ¿Qué hace el sharding?
# 3. ¿Qué dice el teorema CAP?
# 
# <details><summary>Ver respuestas</summary>
# 
# 1. Los datos convergen tras un tiempo
# 2. Reparte datos entre varias bases
# 3. Ante una partición hay que elegir entre consistencia y disponibilidad
# 
# </details>
# 
# ### Pregunta de práctica
# ¿Cuándo conviene un monolito modular?
# - A) Al inicio, con equipos y dominio pequeños
# - B) Siempre nunca
# - C) Con 500 equipos
# - D) Nunca
# 
# <details><summary>Ver respuesta</summary>
# 
# **A**. Menos complejidad operativa.
# 
# </details>
