# Full Stack: Backend · BE2 · Autenticación y autorización: contraseñas, sesiones y JWT
#
# EXPLICADO FÁCIL:
# Autenticar es mostrar tu cédula (quién eres); autorizar es ver si tu pase te deja
# entrar a esa sala (qué puedes hacer).
#
# FÓRMULAS / SINTAXIS:
#   hash + sal (bcrypt/Argon2)
#   cookie HttpOnly
#   JWT
#   OAuth2
#   RBAC
#   MFA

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

# --- RESULTADO ESPERADO ---
# correcta: True incorrecta: False
# token: eyJzdWIiOiAiYW5hIiwg... e7f8eeefd25a72eb
