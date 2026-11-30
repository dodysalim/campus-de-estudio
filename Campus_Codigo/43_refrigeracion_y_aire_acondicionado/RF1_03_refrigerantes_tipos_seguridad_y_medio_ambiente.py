# Refrigeración y Aire Acondicionado · RF1 · Refrigerantes: tipos, seguridad y medio ambiente
#
# EXPLICADO FÁCIL:
# Cada refrigerante es un compromiso entre eficiencia, seguridad y daño al ambiente.
# No se pueden mezclar ni sustituir al azar.
#
# FÓRMULAS / SINTAXIS:
#   Seguridad: A1
#   A2L
#   A3
#   B
#   ODP y GWP
#   no ventear: recuperar

refrigerantes = {
  "R-134a": ("A1", 1430), "R-410A": ("A1", 2088), "R-32": ("A2L", 675),
  "R-290": ("A3", 3), "R-600a": ("A3", 3), "R-404A": ("A1", 3922)}
for n, (clase, gwp) in refrigerantes.items():
    print(f"{n:7s} seguridad {clase:4s}  GWP ≈ {gwp}")

# --- RESULTADO ESPERADO ---
# R-134a  seguridad A1    GWP ≈ 1430
# R-410A  seguridad A1    GWP ≈ 2088
# R-32    seguridad A2L   GWP ≈ 675
# R-290   seguridad A3    GWP ≈ 3
# R-600a  seguridad A3    GWP ≈ 3
# R-404A  seguridad A1    GWP ≈ 3922
