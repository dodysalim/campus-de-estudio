# Economía · EC3 · PIB, inflación y desempleo
#
# EXPLICADO FÁCIL:
# El PIB es el valor de todo lo producido en un país en un año; la inflación es qué
# tan rápido suben los precios; el desempleo, cuánta gente quiere trabajar y no puede.
#
# FÓRMULAS / SINTAXIS:
#   PIB = C + I + G + X − M
#   inflación = ΔIPC/IPC
#   PIB real = nominal/deflactor

C, I, G, X, M = 700, 200, 150, 120, 140
print("PIB =", C+I+G+X-M)
ipc = [100, 103, 107, 111]
print("inflación anual:", [round((b/a-1)*100,2) for a,b in zip(ipc,ipc[1:])])
nom, defl = 1200, 1.20
print("PIB real:", nom/defl)

# --- RESULTADO ESPERADO ---
# PIB = 1030
# inflación anual: [3.0, 3.88, 3.74]
# PIB real: 1000.0
