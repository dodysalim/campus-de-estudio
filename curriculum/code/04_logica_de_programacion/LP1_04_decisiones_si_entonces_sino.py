# Lógica de Programación · LP1 · Decisiones: si… entonces… sino
#
# EXPLICADO FÁCIL:
# Si hay sol, salgo sin paraguas; si no, llevo paraguas. Los programas también eligen
# caminos.
#
# FÓRMULAS / SINTAXIS:
#   SI cond ENTONCES … SINO …
#   Y / O / NO
#   casos límite

def clasifica(n):
    if n >= 14: return "Aprobado"
    elif n >= 10: return "Supletorio"
    return "Reprobado"
for n in (9, 10, 13.9, 14, 20): print(n, "→", clasifica(n))

# --- RESULTADO ESPERADO ---
# 9 → Reprobado
# 10 → Supletorio
# 13.9 → Supletorio
# 14 → Aprobado
# 20 → Aprobado
