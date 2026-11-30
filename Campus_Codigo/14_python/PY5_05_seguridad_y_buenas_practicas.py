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

import hashlib, hmac, secrets

sal = b"sal-fija-solo-para-demo"
def hashear(clave: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", clave.encode(), sal, 100_000).hex()

guardado = hashear("MiClave#2026")
print(len(guardado))
print(hmac.compare_digest(guardado, hashear("MiClave#2026")))
print(hmac.compare_digest(guardado, hashear("otra")))
print(len(secrets.token_hex(16)))

# --- RESULTADO ESPERADO ---
# 64
# True
# False
# 32
