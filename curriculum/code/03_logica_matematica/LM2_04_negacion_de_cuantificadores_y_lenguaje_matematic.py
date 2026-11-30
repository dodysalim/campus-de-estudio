# Lógica Matemática · LM2 · Negación de cuantificadores y lenguaje matemático
#
# EXPLICADO FÁCIL:
# Lo contrario de «todos aprobaron» es «alguien no aprobó», no «nadie aprobó».
#
# FÓRMULAS / SINTAXIS:
#   ¬∀ ≡ ∃¬
#   ¬∃ ≡ ∀¬
#   ∀x(A→B)
#   ∃x(A∧B)

notas = [14, 16, 9, 18, 15]
todos = all(n >= 10 for n in notas)
print("∀ aprobó:", todos, "  ¬∀ ≡ ∃ no aprobó:", not todos == any(n < 10 for n in notas))
print("¬∃x (x > 20) ≡ ∀x (x ≤ 20):", (not any(n > 20 for n in notas)) == all(n <= 20 for n in notas))

# --- RESULTADO ESPERADO ---
# ∀ aprobó: False   ¬∀ ≡ ∃ no aprobó: True
# ¬∃x (x > 20) ≡ ∀x (x ≤ 20): True
