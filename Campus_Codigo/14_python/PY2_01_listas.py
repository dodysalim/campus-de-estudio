# Python · PY2 · Listas
#
# EXPLICADO FÁCIL:
# Una lista es como una canasta con fruta ordenada: puedes ver qué hay en cada
# posición, agregar más fruta o sacar alguna. La primera posición es la 0, no la 1,
# igual que un edificio donde la planta baja es el piso 0.
#
# FÓRMULAS / SINTAXIS:
#   lista[0] primero
#   lista[-1] último
#   lista[1:3] rebanada
#   append(x)
#   remove(x)
#   pop()
#   sort()
#   len(lista)

frutas = ["pera", "manzana", "uva"]
frutas.append("mango")
print(frutas)
print(frutas[0], frutas[-1], len(frutas))
print(frutas[1:3])
frutas.remove("uva")
frutas.sort()
print(frutas)
numeros = [4, 1, 7]
print(sum(numeros), max(numeros), min(numeros))

# --- RESULTADO ESPERADO ---
# ['pera', 'manzana', 'uva', 'mango']
# pera mango 4
# ['manzana', 'uva']
# ['mango', 'manzana', 'pera']
# 12 7 1
