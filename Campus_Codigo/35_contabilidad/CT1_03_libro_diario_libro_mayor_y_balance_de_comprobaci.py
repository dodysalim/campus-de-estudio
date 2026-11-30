# Contabilidad · CT1 · Libro diario, libro mayor y balance de comprobación
#
# EXPLICADO FÁCIL:
# El diario anota todo en orden cronológico; el mayor agrupa por cuenta; el balance de
# comprobación verifica que todo cuadre antes de preparar los estados.
#
# FÓRMULAS / SINTAXIS:
#   diario → mayor → balance de comprobación → ajustes → estados financieros → cierre

from collections import defaultdict
diario = [("Caja","Capital",5000),("Equipos","Caja",1200),("Inventario","Proveedores",1800),("Caja","Ventas",900),("Costo de ventas","Inventario",500)]
mayor = defaultdict(float)
for d,h,v in diario: mayor[d]+=v; mayor[h]-=v
deudor = sum(v for v in mayor.values() if v>0); acreedor = -sum(v for v in mayor.values() if v<0)
for c,v in mayor.items(): print(f"{c:16s} {v:8.0f}")
print("Σ deudores =", deudor, " Σ acreedores =", acreedor, "→ cuadra" if deudor==acreedor else "→ error")

# --- RESULTADO ESPERADO ---
# Caja                 4700
# Capital             -5000
# Equipos              1200
# Inventario           1300
# Proveedores         -1800
# Ventas               -900
# Costo de ventas       500
# Σ deudores = 7700.0  Σ acreedores = 7700.0 → cuadra
