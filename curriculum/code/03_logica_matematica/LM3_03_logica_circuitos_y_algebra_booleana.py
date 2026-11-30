# Lógica Matemática · LM3 · Lógica, circuitos y álgebra booleana
#
# EXPLICADO FÁCIL:
# Dentro de tu computador hay interruptores que son 0 y 1; la lógica dice cómo
# combinarlos.
#
# FÓRMULAS / SINTAXIS:
#   AND
#   OR
#   NOT
#   XOR
#   NAND universal
#   semisumador

from itertools import product
print("a b | suma acarreo (semisumador)")
for a, b in product([0, 1], repeat=2):
    print(f"{a} {b} |  {a ^ b}     {a & b}")
nand = lambda a, b: 1 - (a & b)
print("NOT con NAND:", [nand(a, a) for a in (0, 1)], " AND con NAND:", [nand(nand(a, b), nand(a, b)) for a, b in product([0, 1], repeat=2)])

# --- RESULTADO ESPERADO ---
# a b | suma acarreo (semisumador)
# 0 0 |  0     0
# 0 1 |  1     0
# 1 0 |  1     0
# 1 1 |  0     1
# NOT con NAND: [1, 0]  AND con NAND: [0, 0, 0, 1]
