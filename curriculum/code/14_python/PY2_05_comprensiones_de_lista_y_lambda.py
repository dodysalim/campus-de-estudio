# Python · PY2 · Comprensiones de lista y lambda
#
# EXPLICADO FÁCIL:
# Una comprensión es una forma corta de armar una lista nueva a partir de otra, como
# pasar toda la fruta por una licuadora en una sola línea. Una lambda es una mini
# función sin nombre para usar una sola vez.
#
# FÓRMULAS / SINTAXIS:
#   [x*2 for x in lista]
#   [x for x in lista if x > 0]
#   lambda x: x + 1
#   sorted(lista, key=...)

nums = [1, 2, 3, 4, 5, 6]
cuadrados = [n ** 2 for n in nums]
pares = [n for n in nums if n % 2 == 0]
print(cuadrados)
print(pares)
palabras = ["pera", "uva", "manzana"]
print(sorted(palabras, key=lambda p: len(p)))
print({p: len(p) for p in palabras})

# --- RESULTADO ESPERADO ---
# [1, 4, 9, 16, 25, 36]
# [2, 4, 6]
# ['uva', 'pera', 'manzana']
# {'pera': 4, 'uva': 3, 'manzana': 7}
