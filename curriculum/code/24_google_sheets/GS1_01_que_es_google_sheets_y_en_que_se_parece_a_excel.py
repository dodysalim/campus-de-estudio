# Google Sheets · GS1 · Qué es Google Sheets y en qué se parece a Excel
#
# EXPLICADO FÁCIL:
# Es una hoja de cálculo que vive en internet: la abres desde cualquier lugar y puedes
# editarla con otras personas al mismo tiempo.
#
# FÓRMULAS / SINTAXIS:
#   Drive
#   autoguardado
#   colaboración en tiempo real
#   .xlsx/.csv
#   Apps Script

comparacion = [("Guardado", "manual / OneDrive", "automático en Drive"), ("Colaboración", "limitada / 365", "tiempo real"), ("Automatización", "VBA, Power Query", "Apps Script"), ("Datos enormes", "Power Pivot", "BigQuery conectado")]
print(f"{'Tema':16s}{'Excel':22s}{'Sheets':22s}")
for a, b, c in comparacion: print(f"{a:16s}{b:22s}{c:22s}")

# --- RESULTADO ESPERADO ---
# Tema            Excel                 Sheets
# Guardado        manual / OneDrive     automático en Drive
# Colaboración    limitada / 365        tiempo real
# Automatización  VBA, Power Query      Apps Script
# Datos enormes   Power Pivot           BigQuery conectado
