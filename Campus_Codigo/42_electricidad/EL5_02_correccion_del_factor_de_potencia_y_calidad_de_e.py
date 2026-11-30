# Electricidad · EL5 · Corrección del factor de potencia y calidad de energía
#
# EXPLICADO FÁCIL:
# Un banco de condensadores 'devuelve' la energía reactiva que pide el motor, y la red
# se descarga.
#
# FÓRMULAS / SINTAXIS:
#   Qc = P(tanφ1 − tanφ2)
#   C = Qc/(2π·f·V²)

import math
P, fp1, fp2 = 50e3, 0.80, 0.95
Qc = P*(math.tan(math.acos(fp1))-math.tan(math.acos(fp2)))
print("Qc necesario:", round(Qc/1000,1), "kvar")
I1 = P/(math.sqrt(3)*440*fp1)
I2 = P/(math.sqrt(3)*440*fp2)
print("Corriente antes:", round(I1,1), "A  después:", round(I2,1), "A")

# --- RESULTADO ESPERADO ---
# Qc necesario: 21.1 kvar
# Corriente antes: 82.0 A  después: 69.1 A
