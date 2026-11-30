# Soldadura · SO5 · Costos y productividad
#
# EXPLICADO FÁCIL:
# Soldar también es un negocio: material, tiempo, gas y energía. Saber costear evita
# perder plata.
#
# FÓRMULAS / SINTAXIS:
#   kg aporte = kg depositados / eficiencia
#   costo = kg·precio + horas·tarifa

area = 40          # mm² de sección del cordón
L = 1000           # mm
rho = 7.85e-6      # kg/mm³
kg_dep = area*L*rho
print("Metal depositado por metro:", round(kg_dep,3), "kg")
for nombre, ef in [("SMAW",0.60),("FCAW",0.85),("MIG",0.95)]:
    print(nombre, "necesita", round(kg_dep/ef,3), "kg de consumible")

# --- RESULTADO ESPERADO ---
# Metal depositado por metro: 0.314 kg
# SMAW necesita 0.523 kg de consumible
# FCAW necesita 0.369 kg de consumible
# MIG necesita 0.331 kg de consumible
