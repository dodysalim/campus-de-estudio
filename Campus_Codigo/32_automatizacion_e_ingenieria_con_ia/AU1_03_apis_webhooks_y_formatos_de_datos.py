# Automatización e Ingeniería con IA · AU1 · APIs, webhooks y formatos de datos
#
# EXPLICADO FÁCIL:
# Una API es como el mesero: tú pides con un formato acordado y la cocina (otro
# sistema) responde sin que veas lo que hay dentro. Un webhook es cuando la cocina te
# avisa sola.
#
# FÓRMULAS / SINTAXIS:
#   GET / POST / PUT / DELETE
#   200 / 201 / 400 / 401 / 404 / 429 / 500
#   OAuth2
#   webhook
#   reintento exponencial

import json, time
def llamar(intento):
    return {"status":200,"datos":{"id":1}} if intento >= 3 else {"status":429}
for n in range(1,6):
    r = llamar(n)
    if r["status"] == 200:
        print("éxito en el intento", n, json.dumps(r["datos"])); break
    espera = 2 ** (n-1)
    print(f"429: reintento en {espera} s")

# --- RESULTADO ESPERADO ---
# 429: reintento en 1 s
# 429: reintento en 2 s
# éxito en el intento 3 {"id": 1}
