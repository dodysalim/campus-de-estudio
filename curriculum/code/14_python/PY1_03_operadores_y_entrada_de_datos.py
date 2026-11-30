# Python · PY1 · Operadores y entrada de datos
#
# EXPLICADO FÁCIL:
# Los operadores son los signos de la calculadora: más, menos, por, entre. Python
# además puede preguntar cosas al usuario con input(), como un camarero que toma tu
# pedido. Lo que el usuario escribe llega siempre como texto, aunque sean números, así
# que hay que convertirlo.
#
# FÓRMULAS / SINTAXIS:
#   7 // 2 = 3
#   7 % 2 = 1
#   2 ** 3 = 8
#   f"Hola {nombre}"
#   and / or / not

a = 17
b = 5
print(a + b, a - b, a * b)
print(a / b, a // b, a % b, a ** 2)
print(a > b and b > 10)
nombre = "Luis"
print(f"Hola {nombre}, tienes {a} años")

# --- RESULTADO ESPERADO ---
# 22 12 85
# 3.4 3 2 289
# False
# Hola Luis, tienes 17 años
