# Finanzas · FI3 · Valoración de empresas: flujos descontados
#
# EXPLICADO FÁCIL:
# Una empresa vale lo que genera de dinero hacia el futuro, traído a hoy.
#
# FÓRMULAS / SINTAXIS:
#   VT = FCL(1+g)/(WACC−g)
#   EV = ΣFCL/(1+w)^t + VT/(1+w)^n
#   patrimonio = EV − deuda neta

fcl = [100, 110, 121, 133, 146]
w, g = 0.10, 0.03
vp = sum(f/(1+w)**(t+1) for t,f in enumerate(fcl))
vt = fcl[-1]*(1+g)/(w-g)
vpvt = vt/(1+w)**len(fcl)
ev = vp+vpvt
print(f"VP flujos {vp:.1f}  VP valor terminal {vpvt:.1f}  EV {ev:.1f}  (VT = {vpvt/ev:.0%} del valor)")
print("patrimonio con deuda neta 300:", round(ev-300,1))

# --- RESULTADO ESPERADO ---
# VP flujos 454.2  VP valor terminal 1333.9  EV 1788.1  (VT = 75% del valor)
# patrimonio con deuda neta 300: 1488.1
