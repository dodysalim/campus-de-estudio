# Automatización e Ingeniería con IA · AU2 · Procesos orientados a eventos y colas
#
# EXPLICADO FÁCIL:
# En vez de preguntar cada minuto '¿llegó algo?', los sistemas se avisan solos y las
# tareas esperan su turno en una fila.
#
# FÓRMULAS / SINTAXIS:
#   cola
#   productor / consumidor
#   ack
#   dead-letter
#   idempotencia
#   Celery
#   Kafka

from collections import deque
cola = deque(["pedido-1","pedido-2","pedido-3"]); hechos = set(); fallidos = []
while cola:
    m = cola.popleft()
    if m in hechos: continue
    if m == "pedido-2": fallidos.append(m); continue
    hechos.add(m)
print("procesados:", sorted(hechos), "| cola de fallidos:", fallidos)

# --- RESULTADO ESPERADO ---
# procesados: ['pedido-1', 'pedido-3'] | cola de fallidos: ['pedido-2']
