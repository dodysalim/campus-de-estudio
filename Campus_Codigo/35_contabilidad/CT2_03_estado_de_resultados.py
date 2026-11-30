# Contabilidad · CT2 · Estado de resultados
#
# EXPLICADO FÁCIL:
# Es la película del periodo: cuánto vendiste, cuánto te costó, cuánto gastaste en
# operar y cuánto quedó de utilidad.
#
# FÓRMULAS / SINTAXIS:
#   Utilidad bruta = Ventas − CV
#   EBIT
#   EBITDA = EBIT + D&A
#   margen = utilidad/ingresos

ventas, cv, g_adm, g_ven, dep, g_fin = 100000, 60000, 12000, 8000, 3000, 2000
bruta = ventas - cv; ebit = bruta - g_adm - g_ven - dep
antes = ebit - g_fin
print(f"utilidad bruta {bruta}  EBIT {ebit}  EBITDA {ebit+dep}  antes de impuestos {antes}")
print(f"margen bruto {bruta/ventas:.1%}  operativo {ebit/ventas:.1%}  antes de impuestos {antes/ventas:.1%}")

# --- RESULTADO ESPERADO ---
# utilidad bruta 40000  EBIT 17000  EBITDA 20000  antes de impuestos 15000
# margen bruto 40.0%  operativo 17.0%  antes de impuestos 15.0%
