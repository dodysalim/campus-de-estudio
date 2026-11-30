# Python · PY4 · Expresiones regulares, fechas y texto
#
# EXPLICADO FÁCIL:
# Una expresión regular es un molde para buscar patrones de texto: 'tres letras, un
# guion, cuatro números'. Sirve para validar correos, extraer datos de archivos y
# limpiar texto.
#
# FÓRMULAS / SINTAXIS:
#   re.findall(r"\d+", t)
#   re.sub(patrón, nuevo, t)
#   (?P<nombre>…)
#   datetime.strptime
#   timedelta

import re
from datetime import datetime, timedelta

texto = "Pedidos: A-102 (2026-03-01), B-250 (2026-03-15)"
print(re.findall(r"[A-Z]-\d+", texto))
m = re.search(r"(?P<codigo>[A-Z]-\d+) \((?P<fecha>[\d-]+)\)", texto)
print(m.group("codigo"), m.group("fecha"))
f = datetime.strptime("2026-03-01", "%Y-%m-%d")
print((f + timedelta(days=45)).strftime("%d/%m/%Y"))
print(re.sub(r"\s+", " ", "a   b    c"))

# --- RESULTADO ESPERADO ---
# ['A-102', 'B-250']
# A-102 2026-03-01
# 15/04/2026
# a b c
