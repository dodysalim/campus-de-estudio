# Python · PY1 · Condicionales: if, elif y else
#
# EXPLICADO FÁCIL:
# Un condicional es una bifurcación en el camino: si llueve, llevo paraguas; si no,
# llevo gorra. La computadora evalúa una pregunta que se responde con verdadero o
# falso y elige un camino. Python usa la sangría (los espacios al inicio de línea)
# para saber qué instrucciones pertenecen a cada camino.
#
# FÓRMULAS / SINTAXIS:
#   if cond:
#   elif cond:
#   else:
#   == compara, = asigna
#   sangría de 4 espacios

nota = 15
if nota >= 18:
    print("Excelente")
elif nota >= 14:
    print("Aprobado")
else:
    print("Reprobado")
edad = 20
print("Mayor de edad" if edad >= 18 else "Menor")

# --- RESULTADO ESPERADO ---
# Aprobado
# Mayor de edad
