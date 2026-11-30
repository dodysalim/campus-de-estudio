# Finanzas · FI3 · Capital de trabajo y gestión de la liquidez
#
# EXPLICADO FÁCIL:
# Entre que pagas a tus proveedores y cobras a tus clientes pasa tiempo; ese hueco hay
# que financiarlo.
#
# FÓRMULAS / SINTAXIS:
#   CCE = DI + DC − DP
#   presupuesto de caja
#   factoring

DI, DC, DP = 60, 45, 30
print("ciclo de conversión del efectivo:", DI+DC-DP, "días")
ventas_dia = 500
print("capital inmovilizado ≈", (DI+DC-DP)*ventas_dia*0.7)
for DCx in (45, 30): print(f"si cobramos en {DCx} días: CCE={DI+DCx-DP}")

# --- RESULTADO ESPERADO ---
# ciclo de conversión del efectivo: 75 días
# capital inmovilizado ≈ 26250.0
# si cobramos en 45 días: CCE=75
# si cobramos en 30 días: CCE=60
