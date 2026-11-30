# Excel · XL2 · Funciones lógicas: SI, Y, O y SI.ERROR
#
# EXPLICADO FÁCIL:
# SI es la pregunta de Excel: «si pasa esto, haz aquello, y si no, lo otro».
#
# FÓRMULAS / SINTAXIS:
#   =SI(B2>=14;"Aprobado";"No")
#   =SI(Y(a;b);…)
#   =SI.ERROR(x;"")
#   =SI.CONJUNTO()

notas = [18, 12, 9, 14]
for i, n in enumerate(notas, 2):
    r = "Aprobado" if n >= 14 else ("Supletorio" if n >= 10 else "Reprobado")
    print(f'=SI(B{i}>=14;"Aprobado";SI(B{i}>=10;"Supletorio";"Reprobado"))  →', r)
print("=SI.ERROR(10/0;\"sin dato\") → sin dato")

# --- RESULTADO ESPERADO ---
# =SI(B2>=14;"Aprobado";SI(B2>=10;"Supletorio";"Reprobado"))  → Aprobado
# =SI(B3>=14;"Aprobado";SI(B3>=10;"Supletorio";"Reprobado"))  → Supletorio
# =SI(B4>=14;"Aprobado";SI(B4>=10;"Supletorio";"Reprobado"))  → Reprobado
# =SI(B5>=14;"Aprobado";SI(B5>=10;"Supletorio";"Reprobado"))  → Aprobado
# =SI.ERROR(10/0;"sin dato") → sin dato
