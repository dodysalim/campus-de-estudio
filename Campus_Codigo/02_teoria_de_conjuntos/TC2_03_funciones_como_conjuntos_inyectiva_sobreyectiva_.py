# Teoría de Conjuntos · TC2 · Funciones como conjuntos: inyectiva, sobreyectiva y biyectiva
#
# EXPLICADO FÁCIL:
# Una función es una regla que a cada entrada le asigna una sola salida, como cada
# estudiante con un solo número de cédula.
#
# FÓRMULAS / SINTAXIS:
#   f: A → B
#   inyectiva
#   sobreyectiva
#   biyectiva
#   g∘f

A = {1, 2, 3}; B = {"a", "b", "c"}
f = {1: "a", 2: "b", 3: "c"}
inyectiva = len(set(f.values())) == len(f)
sobre = set(f.values()) == B
print("inyectiva:", inyectiva, " sobreyectiva:", sobre, " biyectiva:", inyectiva and sobre)
g = {1: "a", 2: "a", 3: "b"}
print("g inyectiva:", len(set(g.values())) == len(g), " sobreyectiva:", set(g.values()) == B)

# --- RESULTADO ESPERADO ---
# inyectiva: True  sobreyectiva: True  biyectiva: True
# g inyectiva: False  sobreyectiva: False
