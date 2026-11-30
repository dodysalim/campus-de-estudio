# Contabilidad · CT3 · Presupuestos y control de gestión
#
# EXPLICADO FÁCIL:
# Un presupuesto es el plan en cifras: cuánto venderás y gastarás. Luego comparas lo
# real con lo planeado y corriges.
#
# FÓRMULAS / SINTAXIS:
#   presupuesto maestro
#   variación = real − presupuesto
#   presupuesto flexible
#   cuadro de mando integral
#   control interno

presup = {"ventas":50000,"costo":30000,"gastos":12000}
real   = {"ventas":46000,"costo":29000,"gastos":13500}
for k in presup:
    v = real[k]-presup[k]; f = "favorable" if (v>0 and k=="ventas") or (v<0 and k!="ventas") else "desfavorable"
    print(f"{k:8s} presupuesto {presup[k]:6d}  real {real[k]:6d}  variación {v:+6d}  {f}")
print("utilidad presupuestada:", presup["ventas"]-presup["costo"]-presup["gastos"], " real:", real["ventas"]-real["costo"]-real["gastos"])

# --- RESULTADO ESPERADO ---
# ventas   presupuesto  50000  real  46000  variación  -4000  desfavorable
# costo    presupuesto  30000  real  29000  variación  -1000  favorable
# gastos   presupuesto  12000  real  13500  variación  +1500  desfavorable
# utilidad presupuestada: 8000  real: 3500
