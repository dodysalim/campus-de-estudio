# Contabilidad · CT1 · IVA, retenciones y documentos tributarios en Ecuador
#
# EXPLICADO FÁCIL:
# Cuando vendes, cobras IVA que no es tuyo: lo guardas para entregarlo al SRI. Cuando
# compras, el IVA pagado puede restarse del que debes entregar.
#
# FÓRMULAS / SINTAXIS:
#   IVA por pagar = IVA ventas − IVA compras
#   retención en la fuente
#   factura electrónica
#   RUC
#   declaración mensual

ventas, compras, tarifa = 10000, 6000, 0.15
iva_v, iva_c = ventas*tarifa, compras*tarifa
print("IVA en ventas:", iva_v, " IVA en compras (crédito):", iva_c)
print("IVA por pagar al SRI:", iva_v - iva_c)
print("margen bruto antes de impuestos:", ventas - compras)

# --- RESULTADO ESPERADO ---
# IVA en ventas: 1500.0  IVA en compras (crédito): 900.0
# IVA por pagar al SRI: 600.0
# margen bruto antes de impuestos: 4000
