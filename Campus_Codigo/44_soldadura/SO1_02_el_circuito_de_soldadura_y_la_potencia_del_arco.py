# Soldadura · SO1 · El circuito de soldadura y la potencia del arco
#
# EXPLICADO FÁCIL:
# La máquina entrega corriente por un circuito cerrado: electrodo, arco, pieza y cable
# de masa. El arco concentra tanta energía que funde el metal.
#
# FÓRMULAS / SINTAXIS:
#   P = V·I
#   ciclo de trabajo = minutos de soldadura / 10 min

V, I = 24, 180
P = V*I
print("Potencia del arco:", P, "W =", P/1000, "kW")
ciclo = 0.60
print("Con ciclo del", int(ciclo*100), "%:", ciclo*10, "min soldando y", (1-ciclo)*10, "min de descanso cada 10 min")

# --- RESULTADO ESPERADO ---
# Potencia del arco: 4320 W = 4.32 kW
# Con ciclo del 60 %: 6.0 min soldando y 4.0 min de descanso cada 10 min
