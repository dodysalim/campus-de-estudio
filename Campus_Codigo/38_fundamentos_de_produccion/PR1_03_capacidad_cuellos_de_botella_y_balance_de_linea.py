# Fundamentos de Producción · PR1 · Capacidad, cuellos de botella y balance de línea
#
# EXPLICADO FÁCIL:
# Una cadena es tan rápida como su eslabón más lento. Ese eslabón es el cuello de
# botella.
#
# FÓRMULAS / SINTAXIS:
#   ciclo = disponible/demanda
#   estaciones = ΣT/ciclo
#   eficiencia
#   Ley de Little L = λW

import math
tareas = [0.5, 0.8, 0.4, 0.6, 0.6]  # minutos
disp, dem = 450, 600
ciclo = disp/dem
n = math.ceil(sum(tareas)/ciclo)
print("tiempo de ciclo:", ciclo, "min  estaciones mínimas:", n, " eficiencia:", round(sum(tareas)/(n*ciclo)*100,1), "%")
est = [4.0, 6.0, 5.0]   # min/unidad por estación
print("cuello de botella:", max(est), "min → capacidad", round(60/max(est),1), "u/h")
print("WIP (Little) con 10 u/h y 0,5 h de flujo:", 10*0.5)

# --- RESULTADO ESPERADO ---
# tiempo de ciclo: 0.75 min  estaciones mínimas: 4  eficiencia: 96.7 %
# cuello de botella: 6.0 min → capacidad 10.0 u/h
# WIP (Little) con 10 u/h y 0,5 h de flujo: 5.0
