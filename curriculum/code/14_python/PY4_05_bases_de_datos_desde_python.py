# Python · PY4 · Bases de datos desde Python
#
# EXPLICADO FÁCIL:
# Conectar Python a una base de datos es como darle a tu programa una línea telefónica
# con el archivero: marcas (conectas), pides datos (consulta) y cuelgas. Lo más
# importante: nunca armes las consultas pegando texto, usa parámetros.
#
# FÓRMULAS / SINTAXIS:
#   sqlite3.connect("db")
#   cur.execute(sql, (param,))
#   fetchall()
#   con.commit()
#   pandas.read_sql
#   SQLAlchemy

import sqlite3
con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("CREATE TABLE ventas (producto TEXT, total REAL)")
cur.executemany("INSERT INTO ventas VALUES (?, ?)", [("Laptop", 800), ("Mouse", 15), ("Laptop", 800)])
con.commit()
cur.execute("SELECT producto, SUM(total) FROM ventas GROUP BY producto ORDER BY 2 DESC")
print(cur.fetchall())
nombre = "Mouse"
cur.execute("SELECT total FROM ventas WHERE producto = ?", (nombre,))
print(cur.fetchone())

# --- RESULTADO ESPERADO ---
# [('Laptop', 1600.0), ('Mouse', 15.0)]
# (15.0,)
