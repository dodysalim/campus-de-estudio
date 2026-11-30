# Full Stack: Backend · BE2 · Validación, errores y seguridad de la API (OWASP)
#
# EXPLICADO FÁCIL:
# Todo lo que llega de fuera es sospechoso hasta demostrar lo contrario: valida,
# limita y registra.
#
# FÓRMULAS / SINTAXIS:
#   validación en servidor
#   OWASP Top 10
#   límite de tasa
#   CORS
#   secretos
#   mensajes de error genéricos

import sqlite3
con = sqlite3.connect(":memory:"); con.execute("CREATE TABLE u(nombre TEXT)"); con.execute("INSERT INTO u VALUES ('ana')")
entrada = "x' OR '1'='1"
inseguro = con.execute("SELECT * FROM u WHERE nombre = '" + entrada + "'").fetchall()
seguro   = con.execute("SELECT * FROM u WHERE nombre = ?", (entrada,)).fetchall()
print("concatenando:", inseguro)
print("parametrizada:", seguro)

# --- RESULTADO ESPERADO ---
# concatenando: [('ana',)]
# parametrizada: []
