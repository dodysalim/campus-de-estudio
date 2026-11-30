# Google Sheets · GS2 · Validación de datos y formato condicional
#
# EXPLICADO FÁCIL:
# Menús desplegables, casillas de verificación y colores automáticos hacen que los
# datos entren limpios.
#
# FÓRMULAS / SINTAXIS:
#   Menú desplegable
#   casilla
#   formato condicional
#   fórmula personalizada

estados = ["Pendiente", "En curso", "Hecho"]
filas = ["Hecho", "En curso", "Hecho", "Pendiente"]
print("Hechas:", filas.count("Hecho"), "de", len(filas), f"→ {filas.count('Hecho')/len(filas):.0%} de avance")
print("Regla: =A2=\"Hecho\" → fondo verde")

# --- RESULTADO ESPERADO ---
# Hechas: 2 de 4 → 50% de avance
# Regla: =A2="Hecho" → fondo verde
