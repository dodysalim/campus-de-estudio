# Refrigeración y Aire Acondicionado · RF2 · Compresores
#
# EXPLICADO FÁCIL:
# El compresor es el corazón: aspira vapor frío a baja presión y lo expulsa caliente y
# a alta presión.
#
# FÓRMULAS / SINTAXIS:
#   r = P_descarga(abs)/P_succión(abs)
#   compresor inverter: velocidad variable

Pd, Ps = 10.2, 2.0     # bar abs (R-134a, condensando ≈ 40 °C, evaporando ≈ -10 °C)
print("Relación de compresión:", round(Pd/Ps,2))
Pd, Ps = 10.2, 1.2
print("Con baja presión de succión (fuga/obstrucción):", round(Pd/Ps,2))

# --- RESULTADO ESPERADO ---
# Relación de compresión: 5.1
# Con baja presión de succión (fuga/obstrucción): 8.5
