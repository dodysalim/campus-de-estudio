# Python · PY1 · Bucles: for y while
#
# EXPLICADO FÁCIL:
# Un bucle repite una tarea sin que tengas que escribirla muchas veces: es como decir
# 'da 10 vueltas a la pista'. for se usa cuando sabes cuántas veces repetir; while
# cuando repites hasta que algo cambie, como 'sigue echando agua hasta que el vaso
# esté lleno'.
#
# FÓRMULAS / SINTAXIS:
#   for i in range(5):
#   for x in lista:
#   while cond:
#   break
#   continue

for i in range(1, 6):
    print(i, end=" ")
print()
total = 0
n = 1
while n <= 5:
    total += n
    n += 1
print("Suma 1..5 =", total)
for fruta in ["pera", "manzana", "uva"]:
    print("Me gusta la", fruta)

# --- RESULTADO ESPERADO ---
# 1 2 3 4 5
# Suma 1..5 = 15
# Me gusta la pera
# Me gusta la manzana
# Me gusta la uva
