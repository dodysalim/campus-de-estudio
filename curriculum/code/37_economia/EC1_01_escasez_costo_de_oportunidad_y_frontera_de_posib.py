# Economía · EC1 · Escasez, costo de oportunidad y frontera de posibilidades
#
# EXPLICADO FÁCIL:
# Tienes una hora libre: si estudias no juegas. Lo que dejas de hacer es tu costo de
# oportunidad. Eso es economía: elegir con recursos limitados.
#
# FÓRMULAS / SINTAXIS:
#   costo de oportunidad
#   FPP
#   ventaja comparativa
#   positivo vs normativo

import numpy as np
# Ecuador y país B: producción máxima por trabajador (banano, cacao)
A = {"banano":10, "cacao":5}; B = {"banano":6, "cacao":6}
print("costo de oportunidad de 1 banano  A:", A["cacao"]/A["banano"], "cacao   B:", B["cacao"]/B["banano"], "cacao")
print("A se especializa en banano (menor costo de oportunidad); B en cacao")

# --- RESULTADO ESPERADO ---
# costo de oportunidad de 1 banano  A: 0.5 cacao   B: 1.0 cacao
# A se especializa en banano (menor costo de oportunidad); B en cacao
