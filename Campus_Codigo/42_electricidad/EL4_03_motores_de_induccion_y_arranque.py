# Electricidad · EL4 · Motores de inducción y arranque
#
# EXPLICADO FÁCIL:
# El campo magnético giratorio arrastra al rotor como un imán arrastra un clip; el
# rotor siempre gira un poco más lento que el campo.
#
# FÓRMULAS / SINTAXIS:
#   ns = 120f/p
#   s = (ns − n)/ns
#   P = √3·V·I·fp·η
#   arranque Y-Δ: I = ⅓·I(directo)

f, p = 60, 4
ns = 120*f/p
n = 1750
s = (ns-n)/ns
print("Velocidad síncrona:", ns, "rpm   deslizamiento:", round(s*100,2), "%")
V, I, fp, eta = 220, 25, 0.85, 0.9
import math
Peje = math.sqrt(3)*V*I*fp*eta
print("Potencia en el eje ≈", round(Peje/745.7,1), "HP")
print("Corriente de arranque directo (6×):", 6*I, "A  → en Y-Δ:", 6*I/3, "A")

# --- RESULTADO ESPERADO ---
# Velocidad síncrona: 1800.0 rpm   deslizamiento: 2.78 %
# Potencia en el eje ≈ 9.8 HP
# Corriente de arranque directo (6×): 150 A  → en Y-Δ: 50.0 A
