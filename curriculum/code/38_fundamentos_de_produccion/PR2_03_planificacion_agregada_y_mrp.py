# Fundamentos de Producción · PR2 · Planificación agregada y MRP
#
# EXPLICADO FÁCIL:
# Para armar un auto necesitas saber cuántos tornillos, ruedas y motores pedir y
# cuándo.
#
# FÓRMULAS / SINTAXIS:
#   necesidades netas = brutas − inventario − recepciones
#   BOM
#   lead time
#   MRP II

brutas = [0, 30, 0, 50, 20, 0]
onhand = 40; lead = 1
neto = []; inv = onhand
for b in brutas:
    n = max(0, b - inv); inv = max(0, inv - b)
    neto.append(n)
print("necesidades netas:", neto)
ordenes = neto[lead:] + [0]*lead
print("órdenes planificadas (desfasadas 1 periodo):", ordenes)

# --- RESULTADO ESPERADO ---
# necesidades netas: [0, 0, 0, 40, 20, 0]
# órdenes planificadas (desfasadas 1 periodo): [0, 0, 40, 20, 0, 0]
