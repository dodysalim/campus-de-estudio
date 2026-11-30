# Python · PY2 · Tuplas y conjuntos
#
# EXPLICADO FÁCIL:
# Una tupla es una lista que se cierra con candado: una vez creada no se cambia, como
# las coordenadas de tu casa. Un conjunto es como un saco de bolas distintas: no
# importa el orden y si metes la misma bola dos veces solo queda una.
#
# FÓRMULAS / SINTAXIS:
#   tupla = (1, 2)
#   conjunto = {1, 2, 3}
#   a | b unión
#   a & b intersección
#   a - b diferencia
#   set(lista)

punto = (2, 5)
x, y = punto
print(x, y)
numeros = [1, 2, 2, 3, 3, 3]
unicos = set(numeros)
print(unicos)
a = {1, 2, 3}
b = {2, 3, 4}
print(a | b, a & b, a - b)

# --- RESULTADO ESPERADO ---
# 2 5
# {1, 2, 3}
# {1, 2, 3, 4} {2, 3} {1}
