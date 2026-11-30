# Fundamentos de Producción · PR3 · Mantenimiento y confiabilidad
#
# EXPLICADO FÁCIL:
# Una máquina que se avería frena toda la fábrica. Mantener a tiempo cuesta menos que
# reparar de emergencia.
#
# FÓRMULAS / SINTAXIS:
#   R(t) = e^(−λt)
#   MTBF = 1/λ
#   A = MTBF/(MTBF+MTTR)
#   serie ΠRi
#   paralelo 1−Π(1−Ri)

import math
MTBF, MTTR = 500, 10
print("disponibilidad:", round(MTBF/(MTBF+MTTR),4))
lam = 1/MTBF
print("R(100 h) =", round(math.exp(-lam*100),4))
R = [0.95, 0.9, 0.98]
serie = math.prod(R); par = 1-math.prod(1-r for r in R)
print("serie:", round(serie,4), " paralelo:", round(par,5))

# --- RESULTADO ESPERADO ---
# disponibilidad: 0.9804
# R(100 h) = 0.8187
# serie: 0.8379  paralelo: 0.9999
