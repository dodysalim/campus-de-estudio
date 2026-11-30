# Electricidad · EL1 · Leyes de Kirchhoff y divisor de tensión
#
# EXPLICADO FÁCIL:
# La corriente que entra a un cruce es la que sale; y al dar la vuelta a un circuito,
# las subidas y las bajadas de voltaje se compensan.
#
# FÓRMULAS / SINTAXIS:
#   ΣI(entran) = ΣI(salen)
#   ΣV(malla) = 0
#   V2 = V·R2/(R1+R2)
#   I1 = I·R2/(R1+R2)

V, R1, R2 = 12, 1000, 2000
V2 = V*R2/(R1+R2)
print("Divisor de tensión V2 =", V2, "V")
I = 9
R1, R2 = 6, 3
I1 = I*R2/(R1+R2)
I2 = I-I1
print("Divisor de corriente: I1 =", I1, "A, I2 =", I2, "A")

# --- RESULTADO ESPERADO ---
# Divisor de tensión V2 = 8.0 V
# Divisor de corriente: I1 = 3.0 A, I2 = 6.0 A
