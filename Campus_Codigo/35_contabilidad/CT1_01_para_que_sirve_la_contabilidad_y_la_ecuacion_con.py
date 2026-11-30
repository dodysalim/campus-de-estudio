# Contabilidad · CT1 · Para qué sirve la contabilidad y la ecuación contable
#
# EXPLICADO FÁCIL:
# La contabilidad es el diario de un negocio: anota qué tiene, qué debe y qué ganó,
# para tomar decisiones y rendir cuentas.
#
# FÓRMULAS / SINTAXIS:
#   Activo = Pasivo + Patrimonio
#   Patrimonio = Capital + Utilidades
#   Utilidad = Ingresos − Gastos
#   NIIF

activo = {"Caja":500,"Bancos":4500,"Inventario":3000,"Equipos":2000}
pasivo = {"Proveedores":2500,"Préstamo":2000}
A, P = sum(activo.values()), sum(pasivo.values())
print("Activo =", A, " Pasivo =", P, " Patrimonio =", A-P)
print("¿cuadra Activo = Pasivo + Patrimonio?", A == P + (A-P))

# --- RESULTADO ESPERADO ---
# Activo = 10000  Pasivo = 4500  Patrimonio = 5500
# ¿cuadra Activo = Pasivo + Patrimonio? True
