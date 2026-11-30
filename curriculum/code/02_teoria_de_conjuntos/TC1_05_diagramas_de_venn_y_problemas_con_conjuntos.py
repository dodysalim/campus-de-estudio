# Teoría de Conjuntos · TC1 · Diagramas de Venn y problemas con conjuntos
#
# EXPLICADO FÁCIL:
# Un dibujo con círculos ayuda a contar: cuántos estudian inglés, cuántos programación
# y cuántos ambos.
#
# FÓRMULAS / SINTAXIS:
#   |A∪B| = |A| + |B| − |A∩B|
#   inclusión–exclusión

total, ingles, prog, ambos = 40, 25, 18, 8
solo_ingles = ingles - ambos; solo_prog = prog - ambos
ninguno = total - (solo_ingles + solo_prog + ambos)
print("solo inglés:", solo_ingles, " solo programación:", solo_prog, " ambos:", ambos, " ninguno:", ninguno)
print("|A ∪ B| =", ingles + prog - ambos)

# --- RESULTADO ESPERADO ---
# solo inglés: 17  solo programación: 10  ambos: 8  ninguno: 5
# |A ∪ B| = 35
