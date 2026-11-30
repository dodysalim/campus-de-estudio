# Full Stack: Backend · BE2 · Bases de datos: SQL, ORM y transacciones
#
# EXPLICADO FÁCIL:
# La base de datos es el archivo central. SQL es el idioma para preguntarle; el ORM
# traduce tus objetos a filas de tablas.
#
# FÓRMULAS / SINTAXIS:
#   ACID
#   PK / FK
#   índices
#   ORM
#   N+1
#   migraciones
#   consultas parametrizadas

import sqlite3
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE cuentas(id INTEGER PRIMARY KEY, saldo REAL)")
con.executemany("INSERT INTO cuentas VALUES (?,?)", [(1,100.0),(2,50.0)])
con.commit()
try:
    with con:   # transacción: todo o nada
        con.execute("UPDATE cuentas SET saldo = saldo - 80 WHERE id = ?", (1,))
        con.execute("UPDATE cuentas SET saldo = saldo + 80 WHERE id = ?", (2,))
        if con.execute("SELECT saldo FROM cuentas WHERE id=1").fetchone()[0] < 30: raise ValueError("saldo mínimo")
except ValueError as e:
    print("revertido:", e)
print(con.execute("SELECT * FROM cuentas").fetchall())

# --- RESULTADO ESPERADO ---
# revertido: saldo mínimo
# [(1, 100.0), (2, 50.0)]
