# Estadística · ES1 · Teorema de Bayes
#
# EXPLICADO FÁCIL:
# Una prueba médica da positivo: ¿estás enfermo? Depende no solo de la prueba, sino de
# qué tan común es la enfermedad. Bayes combina ambas cosas.
#
# FÓRMULAS / SINTAXIS:
#   P(A|B) = P(B|A)P(A)/P(B)
#   P(B) = ΣP(B|Aᵢ)P(Aᵢ)
#   a priori → a posteriori

prev, sens, espec = 0.01, 0.95, 0.90        # prevalencia 1 %, sensibilidad, especificidad
P_pos = sens*prev + (1-espec)*(1-prev)
posterior = sens*prev/P_pos
print(f"P(positivo) = {P_pos:.4f}  →  P(enfermo | positivo) = {posterior:.3f}")
print("¡Solo", round(posterior*100,1), "% aunque la prueba sea 95 % sensible!")

# --- RESULTADO ESPERADO ---
# P(positivo) = 0.1085  →  P(enfermo | positivo) = 0.088
# ¡Solo 8.8 % aunque la prueba sea 95 % sensible!
