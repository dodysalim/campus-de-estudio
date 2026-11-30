# Ecuaciones Diferenciales · ED2 · Aplicaciones: vibraciones y circuitos RLC
#
# EXPLICADO FÁCIL:
# Un amortiguador de auto, un edificio en un sismo y un circuito de radio obedecen la
# misma ecuación: masa-resorte-amortiguador ≈ inductor-capacitor-resistor.
#
# FÓRMULAS / SINTAXIS:
#   m x″ + c x′ + k x = F
#   ω₀ = √(k/m)
#   ζ = c/(2√(km))
#   L q″ + R q′ + q/C = V

import math
m, k = 2.0, 200.0
w0 = math.sqrt(k/m)
for c in (10, 40, 100):
    z = c/(2*math.sqrt(k*m))
    tipo = "subamortiguado" if z<1 else "crítico" if abs(z-1)<1e-9 else "sobreamortiguado"
    print(f"c={c:3d}  ζ={z:.2f}  {tipo}", f"  ω_d={w0*math.sqrt(1-z**2):.2f} rad/s" if z<1 else "")
print("ω₀ =", w0, "rad/s  frecuencia =", round(w0/(2*math.pi),2), "Hz")

# --- RESULTADO ESPERADO ---
# c= 10  ζ=0.25  subamortiguado   ω_d=9.68 rad/s
# c= 40  ζ=1.00  crítico
# c=100  ζ=2.50  sobreamortiguado
# ω₀ = 10.0 rad/s  frecuencia = 1.59 Hz
