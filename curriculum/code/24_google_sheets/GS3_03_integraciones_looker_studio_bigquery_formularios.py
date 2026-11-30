# Google Sheets · GS3 · Integraciones: Looker Studio, BigQuery, Formularios y APIs
#
# EXPLICADO FÁCIL:
# Sheets es la puerta de entrada: recibe respuestas de formularios y alimenta
# tableros.
#
# FÓRMULAS / SINTAXIS:
#   Forms → Sheets → Looker Studio
#   BigQuery
#   Zapier
#   fuente de verdad

flujo = ["Formulario de Google", "Hoja con respuestas", "QUERY / limpieza", "Looker Studio (tablero)"]
print("  →  ".join(flujo))
print("Regla: datos crudos en una hoja, análisis en otra, presentación en un tablero.")

# --- RESULTADO ESPERADO ---
# Formulario de Google  →  Hoja con respuestas  →  QUERY / limpieza  →  Looker Studio (tablero)
# Regla: datos crudos en una hoja, análisis en otra, presentación en un tablero.
