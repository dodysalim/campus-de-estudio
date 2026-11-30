# Soldadura · SO2 · Electrodo revestido (SMAW)
#
# EXPLICADO FÁCIL:
# El proceso más simple y portátil: una varilla con revestimiento que genera el arco,
# el gas protector y la escoria.
#
# FÓRMULAS / SINTAXIS:
#   E7018: 70 ksi, todas las posiciones, bajo hidrógeno
#   I ≈ 30–40 A por mm de diámetro

d = 3.2   # mm, diámetro del electrodo
print("Rango aproximado para", d, "mm:", int(30*d), "a", int(40*d), "A (verifica la tabla del fabricante)")
ksi = 70
print("E7018 → resistencia mínima:", ksi, "ksi =", round(ksi*6.89476), "MPa")
print("Código E6011: resistencia", 60, "ksi =", round(60*6.89476), "MPa")

# --- RESULTADO ESPERADO ---
# Rango aproximado para 3.2 mm: 96 a 128 A (verifica la tabla del fabricante)
# E7018 → resistencia mínima: 70 ksi = 483 MPa
# Código E6011: resistencia 60 ksi = 414 MPa
