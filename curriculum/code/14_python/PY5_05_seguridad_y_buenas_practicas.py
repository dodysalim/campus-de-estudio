# Python · PY5 · Seguridad y buenas prácticas
#
# EXPLICADO FÁCIL:
# La seguridad no es un extra: es parte de escribir bien. Los errores más comunes son
# confiar en lo que escribe el usuario y dejar secretos a la vista.
#
# FÓRMULAS / SINTAXIS:
#   consultas parametrizadas
#   bcrypt / argon2
#   validar entradas
#   secrets
#   pip-audit
#   mínimo privilegio

import hashlib
import hmac
import secrets

# Una sal diferente por contraseña / A unique salt for each password.
ITERACIONES = 600_000

def hashear(clave: str, sal: bytes) -> str:
    return hashlib.pbkdf2_hmac("sha256", clave.encode(), sal, ITERACIONES).hex()

# Ejemplo local: guardar sal, iteraciones y hash, nunca la contraseña.
# Local example: store salt, iterations and hash; never the password.
sal = secrets.token_bytes(16)
clave_demo = secrets.token_hex(16)
guardado = hashear(clave_demo, sal)
print(len(guardado))
print(hmac.compare_digest(guardado, hashear(clave_demo, sal)))
print(hmac.compare_digest(guardado, hashear("otra", sal)))
print(len(secrets.token_hex(16)))

# --- RESULTADO ESPERADO ---
# 64
# True
# False
# 32
