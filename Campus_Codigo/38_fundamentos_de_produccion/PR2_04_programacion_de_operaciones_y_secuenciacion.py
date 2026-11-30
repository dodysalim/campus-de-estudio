# Fundamentos de Producción · PR2 · Programación de operaciones y secuenciación
#
# EXPLICADO FÁCIL:
# Con varias órdenes y una máquina, el orden en que las hagas cambia cuánto esperan
# los clientes.
#
# FÓRMULAS / SINTAXIS:
#   SPT
#   EDD
#   makespan
#   Johnson
#   Gantt

trabajos = {"A":(5,6),"B":(2,15),"C":(8,20),"D":(3,9)}  # (tiempo, entrega)
for nombre, key in (("SPT",lambda x:x[1][0]),("EDD",lambda x:x[1][1])):
    ord_ = sorted(trabajos.items(), key=key)
    t=0; flujo=0; tard=0
    for n,(p,d) in ord_:
        t+=p; flujo+=t; tard+=max(0,t-d)
    print(nombre, [n for n,_ in ord_], " flujo medio:", flujo/len(ord_), " retraso total:", tard)

# --- RESULTADO ESPERADO ---
# SPT ['B', 'D', 'A', 'C']  flujo medio: 8.75  retraso total: 4
# EDD ['A', 'D', 'B', 'C']  flujo medio: 10.25  retraso total: 0
