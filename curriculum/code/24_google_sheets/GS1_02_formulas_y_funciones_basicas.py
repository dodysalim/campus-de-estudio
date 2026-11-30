# Google Sheets · GS1 · Fórmulas y funciones básicas
#
# EXPLICADO FÁCIL:
# Igual que en Excel: empiezas con = y usas funciones como SUMA o PROMEDIO.
#
# FÓRMULAS / SINTAXIS:
#   =SUMA(B2:B6)
#   =PROMEDIO()
#   =SI()
#   $B$2
#   rangos con nombre

v = [120, 80, 150, 95, 200]
print("=SUMA(B2:B6)     →", sum(v))
print("=PROMEDIO(B2:B6) →", sum(v)/len(v))
print("=SI(B2>100,\"alto\",\"bajo\") →", ["alto" if x > 100 else "bajo" for x in v])

# --- RESULTADO ESPERADO ---
# =SUMA(B2:B6)     → 645
# =PROMEDIO(B2:B6) → 129.0
# =SI(B2>100,"alto","bajo") → ['alto', 'bajo', 'alto', 'bajo', 'alto']
