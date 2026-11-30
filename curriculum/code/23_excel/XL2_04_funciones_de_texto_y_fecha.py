# Excel · XL2 · Funciones de texto y fecha
#
# EXPLICADO FÁCIL:
# Datos sucios son lo normal: nombres con espacios sobrantes, fechas como texto,
# códigos pegados. Estas funciones los arreglan.
#
# FÓRMULAS / SINTAXIS:
#   =ESPACIOS()
#   =IZQUIERDA()
#   =UNIRCADENAS()
#   =DIAS(fin;inicio)
#   =SIFECHA()

from datetime import date
nombre = "  maria  lópez "
print("=NOMPROPIO(ESPACIOS(A2)) →", " ".join(nombre.split()).title())
codigo = "EC-2026-0457"
print("=EXTRAE(A3;4;4) →", codigo[3:7], "   =DERECHA(A3;4) →", codigo[-4:])
print("=DIAS(B2;A2) →", (date(2026, 12, 25) - date(2026, 10, 19)).days, "días hasta Navidad")

# --- RESULTADO ESPERADO ---
# =NOMPROPIO(ESPACIOS(A2)) → Maria López
# =EXTRAE(A3;4;4) → 2026    =DERECHA(A3;4) → 0457
# =DIAS(B2;A2) → 67 días hasta Navidad
