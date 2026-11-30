# Reparación de Computadoras · PC2 · La fuente de poder y el cálculo de potencia
#
# EXPLICADO FÁCIL:
# Si la fuente es débil o mala, todo falla de forma extraña. Se elige por potencia,
# calidad y conectores.
#
# FÓRMULAS / SINTAXIS:
#   P_fuente ≥ 1,3·ΣP
#   eficiencia = P_salida/P_entrada

cpu, gpu, placa, discos, ventiladores = 105, 200, 60, 2*8, 4*3
total = cpu+gpu+placa+discos+ventiladores
print("Consumo estimado:", total, "W")
print("Fuente recomendada (×1.3):", round(total*1.3), "W → compra de", 650 if total*1.3<650 else 750, "W")
salida, eficiencia = 400, 0.88
print("Con 88 % de eficiencia, de la pared toma", round(salida/eficiencia), "W")

# --- RESULTADO ESPERADO ---
# Consumo estimado: 393 W
# Fuente recomendada (×1.3): 511 W → compra de 650 W
# Con 88 % de eficiencia, de la pared toma 455 W
