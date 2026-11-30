# Lógica Matemática · LM3 · Métodos de demostración: directa, contrarrecíproca y contradicción
#
# EXPLICADO FÁCIL:
# Demostrar es convencer sin dejar dudas: mostrar paso a paso que algo debe ser
# cierto.
#
# FÓRMULAS / SINTAXIS:
#   directa
#   contrarrecíproca
#   contradicción
#   por casos
#   ∎

# Probar con datos NO es demostrar: comprobar que n² + n es par para varios n solo da evidencia
print([n*n + n for n in range(1, 9)], "todos pares:", all((n*n + n) % 2 == 0 for n in range(1, 1000)))
print("Demostración: n²+n = n(n+1) y entre dos enteros consecutivos uno es par ⇒ el producto es par. ∎")

# --- RESULTADO ESPERADO ---
# [2, 6, 12, 20, 30, 42, 56, 72] todos pares: True
# Demostración: n²+n = n(n+1) y entre dos enteros consecutivos uno es par ⇒ el producto es par. ∎
