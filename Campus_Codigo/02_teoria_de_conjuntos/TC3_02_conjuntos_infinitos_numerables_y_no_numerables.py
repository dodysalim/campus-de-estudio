# Teoría de Conjuntos · TC3 · Conjuntos infinitos: numerables y no numerables
#
# EXPLICADO FÁCIL:
# Hay infinitos más grandes que otros: los números naturales se pueden contar uno a
# uno; los reales, no.
#
# FÓRMULAS / SINTAXIS:
#   ℕ ~ ℤ ~ ℚ
#   ℝ no numerable
#   |A| < |P(A)|
#   argumento diagonal

# Biyección entre ℕ y ℤ: 0,1,2,3,4... → 0,1,-1,2,-2...
def nat_a_ent(n):
    return (n + 1) // 2 if n % 2 else -(n // 2)
print([nat_a_ent(n) for n in range(11)])
print("→ ℤ se puede enumerar, por tanto es numerable")

# --- RESULTADO ESPERADO ---
# [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5]
# → ℤ se puede enumerar, por tanto es numerable
