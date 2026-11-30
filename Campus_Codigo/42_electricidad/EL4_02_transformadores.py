# Electricidad · EL4 · Transformadores
#
# EXPLICADO FÁCIL:
# Un transformador cambia el voltaje sin cambiar casi la potencia: sube la tensión y
# baja la corriente para transportar, o baja la tensión para usar.
#
# FÓRMULAS / SINTAXIS:
#   Vp/Vs = Np/Ns = Is/Ip
#   Vp·Ip ≈ Vs·Is
#   S(kVA) = √3·VL·IL/1000

Vp, Vs = 13800, 220
print("Relación de transformación:", round(Vp/Vs,1))
S = 75*1000       # transformador trifásico de 75 kVA
Is = S/(3**0.5*Vs)
print("Corriente nominal del secundario:", round(Is,1), "A")
Np, Ns = 1000, 100
print("Si Vp = 120 V → Vs =", 120*Ns/Np, "V")

# --- RESULTADO ESPERADO ---
# Relación de transformación: 62.7
# Corriente nominal del secundario: 196.8 A
# Si Vp = 120 V → Vs = 12.0 V
