# Teoría de Conjuntos · TC3 · Relaciones de equivalencia y particiones
#
# EXPLICADO FÁCIL:
# Agrupar alumnos por el mismo año de nacimiento: cada grupo es una clase y ninguno se
# mezcla.
#
# FÓRMULAS / SINTAXIS:
#   reflexiva + simétrica + transitiva
#   partición
#   a ≡ b (mod n)

n = 3
clases = {r: [x for x in range(-6, 10) if x % n == r] for r in range(n)}
for r, c in clases.items(): print(f"clase del residuo {r}:", c)
print("¿son disjuntas y cubren todo?", sum(len(c) for c in clases.values()) == len(range(-6, 10)))

# --- RESULTADO ESPERADO ---
# clase del residuo 0: [-6, -3, 0, 3, 6, 9]
# clase del residuo 1: [-5, -2, 1, 4, 7]
# clase del residuo 2: [-4, -1, 2, 5, 8]
# ¿son disjuntas y cubren todo? True
