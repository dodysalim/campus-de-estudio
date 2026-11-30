# Google Sheets · GS1 · Compartir, comentarios y control de versiones
#
# EXPLICADO FÁCIL:
# Compartes un enlace y trabajan juntos; si alguien rompe algo, regresas a la versión
# anterior.
#
# FÓRMULAS / SINTAXIS:
#   Compartir
#   lector / comentador / editor
#   historial de versiones
#   @mención

perm = {"Lector": "solo ver", "Comentador": "ver y comentar", "Editor": "ver, comentar y modificar"}
for k, v in perm.items(): print(f"{k:11s} → {v}")
print("Regla: da siempre el permiso mínimo necesario.")

# --- RESULTADO ESPERADO ---
# Lector      → solo ver
# Comentador  → ver y comentar
# Editor      → ver, comentar y modificar
# Regla: da siempre el permiso mínimo necesario.
