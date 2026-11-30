# Electricidad · EL5 · Energía solar fotovoltaica: dimensionamiento básico
#
# EXPLICADO FÁCIL:
# Un panel convierte la luz en electricidad; cuántos necesitas depende de lo que
# consumes y de las horas de buen sol de tu zona.
#
# FÓRMULAS / SINTAXIS:
#   E(kWh/día) ≈ Wp/1000 × HSP × PR
#   N paneles = E_consumo/(E por panel)

consumo = 8.0     # kWh/día
HSP, PR = 4.5, 0.78
Wp_panel = 550
E_panel = Wp_panel/1000*HSP*PR
n = consumo/E_panel
print("Energía por panel:", round(E_panel,2), "kWh/día")
print("Paneles necesarios:", round(n,1), "→", int(n)+1)

# --- RESULTADO ESPERADO ---
# Energía por panel: 1.93 kWh/día
# Paneles necesarios: 4.1 → 5
