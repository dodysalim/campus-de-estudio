# Lógica de Programación · LP1 · Repeticiones: ciclos MIENTRAS y PARA
#
# EXPLICADO FÁCIL:
# Si tienes que escribir tu nombre 100 veces, no lo escribes: dices «repite 100
# veces».
#
# FÓRMULAS / SINTAXIS:
#   MIENTRAS cond
#   PARA i DESDE a HASTA b
#   contador
#   acumulador
#   bucle infinito

suma = 0
for i in range(1, 6): suma += i
print("suma 1..5 =", suma)
n = 1
while n < 100: n *= 2
print("primer potencia de 2 que supera 100:", n)
maximo = None
for x in [4, 9, 2, 7]:
    if maximo is None or x > maximo: maximo = x
print("máximo =", maximo)

# --- RESULTADO ESPERADO ---
# suma 1..5 = 15
# primer potencia de 2 que supera 100: 128
# máximo = 9
