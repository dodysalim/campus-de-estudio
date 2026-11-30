# Lógica Matemática · LM1 · Proposiciones y valores de verdad
#
# EXPLICADO FÁCIL:
# Una proposición es una frase que es verdadera o falsa, pero no las dos cosas. «Quito
# es la capital de Ecuador» es verdadera; «¡Ven acá!» no es proposición.
#
# FÓRMULAS / SINTAXIS:
#   p, q, r
#   V/F (1/0)
#   tercero excluido
#   no contradicción

frases = {"Quito es la capital de Ecuador": True, "2 + 2 = 5": False, "¡Ven acá!": None, "x + 1 = 3": None}
for f, v in frases.items(): print(f"{f!r:36s} →", "proposición," if v is not None else "NO es proposición", ("V" if v else "F") if v is not None else "")

# --- RESULTADO ESPERADO ---
# 'Quito es la capital de Ecuador'     → proposición, V
# '2 + 2 = 5'                          → proposición, F
# '¡Ven acá!'                          → NO es proposición
# 'x + 1 = 3'                          → NO es proposición
