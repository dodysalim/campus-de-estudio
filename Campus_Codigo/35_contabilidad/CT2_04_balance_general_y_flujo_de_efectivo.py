# Contabilidad · CT2 · Balance general y flujo de efectivo
#
# EXPLICADO FÁCIL:
# El balance es la foto de un día: qué tienes y qué debes. El flujo de efectivo
# explica de dónde vino y a dónde fue el dinero.
#
# FÓRMULAS / SINTAXIS:
#   Activo = Pasivo + Patrimonio
#   flujo = operación + inversión + financiamiento
#   capital de trabajo = AC − PC

utilidad, dep = 12000, 3000
d_cxc, d_inv, d_cxp = 5000, 2000, 1500      # aumento de cuentas por cobrar, inventarios, cuentas por pagar
fo = utilidad + dep - d_cxc - d_inv + d_cxp
fi = -8000; ff = 4000
print("flujo operativo:", fo, " inversión:", fi, " financiamiento:", ff, " variación de caja:", fo+fi+ff)
print("capital de trabajo:", 30000-18000)

# --- RESULTADO ESPERADO ---
# flujo operativo: 9500  inversión: -8000  financiamiento: 4000  variación de caja: 5500
# capital de trabajo: 12000
