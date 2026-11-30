# Reparación de Computadoras · PC5 · El servicio profesional: presupuesto y atención al cliente
#
# EXPLICADO FÁCIL:
# Reparar bien no basta: hay que explicar, cotizar con claridad y dejar constancia de
# lo que se hizo.
#
# FÓRMULAS / SINTAXIS:
#   Presupuesto = Σ piezas + horas × tarifa + traslado
#   margen

piezas = {"SSD 480 GB": 38, "Pasta térmica": 4, "Cable SATA": 3}
horas, tarifa = 1.5, 12
sub = sum(piezas.values()) + horas*tarifa
print("Piezas:", sum(piezas.values()), "USD")
print("Mano de obra:", horas*tarifa, "USD")
print("Total:", sub, "USD")
nuevo = 250
print("Conviene reparar" if sub < nuevo*0.5 else "Comparar con un equipo nuevo", "(nuevo ≈", nuevo, "USD)")

# --- RESULTADO ESPERADO ---
# Piezas: 45 USD
# Mano de obra: 18.0 USD
# Total: 63.0 USD
# Conviene reparar (nuevo ≈ 250 USD)
