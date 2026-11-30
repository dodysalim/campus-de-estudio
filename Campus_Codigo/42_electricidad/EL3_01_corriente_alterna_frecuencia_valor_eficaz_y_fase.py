# Electricidad · EL3 · Corriente alterna: frecuencia, valor eficaz y fase
#
# EXPLICADO FÁCIL:
# La corriente alterna va y viene como un péndulo, 60 veces por segundo en Ecuador. El
# valor 'efectivo' dice cuánto trabajo hace, igual que una continua.
#
# FÓRMULAS / SINTAXIS:
#   v = Vmáx·sen(2πft+φ)
#   T = 1/f
#   Vrms = Vmáx/√2
#   Vmáx = √2·Vrms

import math
Vrms, f = 120, 60
Vmax = math.sqrt(2)*Vrms
print("Pico de 120 V RMS:", round(Vmax,1), "V")
print("Periodo a 60 Hz:", round(1000/f,2), "ms")
for ms in (0, 2.08, 4.17, 8.33):
    v = Vmax*math.sin(2*math.pi*f*ms/1000)
    print(f"t = {ms:5.2f} ms → v = {v:7.1f} V")

# --- RESULTADO ESPERADO ---
# Pico de 120 V RMS: 169.7 V
# Periodo a 60 Hz: 16.67 ms
# t =  0.00 ms → v =     0.0 V
# t =  2.08 ms → v =   119.8 V
# t =  4.17 ms → v =   169.7 V
# t =  8.33 ms → v =     0.2 V
