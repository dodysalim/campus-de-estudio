# Lógica Matemática · LM2 · Cuantificadores: para todo y existe
#
# EXPLICADO FÁCIL:
# «Todos los alumnos aprobaron» no es lo mismo que «algún alumno aprobó». Los
# cuantificadores dicen cuántos elementos cumplen algo.
#
# FÓRMULAS / SINTAXIS:
#   ∀x P(x)
#   ∃x P(x)
#   ∃!
#   contraejemplo
#   ∀x∃y ≠ ∃y∀x

dominio = range(-5, 6)
print("∀x: x² ≥ 0 →", all(x*x >= 0 for x in dominio))
print("∃x: x² = 9 →", any(x*x == 9 for x in dominio))
print("∀x: x > 0 →", all(x > 0 for x in dominio), "(contraejemplo: x =", next(x for x in dominio if not x > 0), ")")
print("∀x ∃y: x + y = 0 →", all(any(x + y == 0 for y in dominio) for x in dominio))

# --- RESULTADO ESPERADO ---
# ∀x: x² ≥ 0 → True
# ∃x: x² = 9 → True
# ∀x: x > 0 → False (contraejemplo: x = -5 )
# ∀x ∃y: x + y = 0 → True
