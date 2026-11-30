# Bash, Linux y Git · SH4 · Redes desde la terminal
#
# EXPLICADO FÁCIL:
# Con unos comandos puedes preguntar si un servidor responde, descargar datos de una
# API y ver qué puertos están abiertos, sin abrir el navegador.
#
# FÓRMULAS / SINTAXIS:
#   curl -fsSL
#   wget
#   dig
#   ss -tulpn
#   nc
#   rsync
#   scp
#   túnel SSH
#   jq

echo '{"usuarios":[{"nombre":"Ana","edad":28},{"nombre":"Luis","edad":19}]}' > datos.json
python3 -c "import json;d=json.load(open('datos.json'));print([u['nombre'] for u in d['usuarios'] if u['edad']>20])"
# con jq (si está instalado): jq -r '.usuarios[] | select(.edad>20) | .nombre' datos.json
rm datos.json

# --- RESULTADO ESPERADO ---
# ['Ana']
