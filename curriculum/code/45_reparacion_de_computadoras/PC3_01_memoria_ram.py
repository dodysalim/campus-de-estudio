# Reparación de Computadoras · PC3 · Memoria RAM
#
# EXPLICADO FÁCIL:
# La RAM es la mesa de trabajo del procesador: más RAM, más cosas abiertas a la vez;
# pero una RAM defectuosa hace fallar todo.
#
# FÓRMULAS / SINTAXIS:
#   Ancho de banda = MT/s × 8 bytes × canales

mts = 3200
bw1 = mts*8/1000       # GB/s, un canal de 64 bits
print("DDR4-3200, un canal:", bw1, "GB/s")
print("Doble canal:", bw1*2, "GB/s")
print("Con 4 módulos de 8 GB:", 4*8, "GB")

# --- RESULTADO ESPERADO ---
# DDR4-3200, un canal: 25.6 GB/s
# Doble canal: 51.2 GB/s
# Con 4 módulos de 8 GB: 32 GB
