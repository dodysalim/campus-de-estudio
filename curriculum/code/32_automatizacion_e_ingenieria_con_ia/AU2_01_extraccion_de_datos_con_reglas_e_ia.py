# Automatización e Ingeniería con IA · AU2 · Extracción de datos con reglas e IA
#
# EXPLICADO FÁCIL:
# Para leer una factura puedes usar reglas ('busca la palabra TOTAL') o un modelo que
# entiende el documento. Las reglas son baratas y predecibles; la IA es flexible.
#
# FÓRMULAS / SINTAXIS:
#   regex
#   OCR
#   extracción con LLM
#   JSON validado
#   confianza
#   revisión humana

import re
texto = "Factura No. 001-002-000123  Fecha: 2026-10-05  Subtotal 100.00  IVA 15.00  TOTAL 115.00"
num = re.search(r"No\.\s*([\d-]+)", texto).group(1)
fecha = re.search(r"Fecha:\s*(\d{4}-\d{2}-\d{2})", texto).group(1)
sub,iva,tot = (float(re.search(p+r"\s*([\d.]+)", texto).group(1)) for p in ("Subtotal","IVA","TOTAL"))
print(num, fecha, "validación:", round(sub+iva,2) == tot)

# --- RESULTADO ESPERADO ---
# 001-002-000123 2026-10-05 validación: True
