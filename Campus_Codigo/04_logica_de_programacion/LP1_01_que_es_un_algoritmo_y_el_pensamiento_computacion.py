# Lógica de Programación · LP1 · Qué es un algoritmo y el pensamiento computacional
#
# EXPLICADO FÁCIL:
# Una receta de cocina es un algoritmo: pasos claros, en orden, que siempre llevan al
# mismo plato. Programar es escribir recetas para que la computadora las siga.
#
# FÓRMULAS / SINTAXIS:
#   entrada → proceso → salida
#   finito
#   no ambiguo
#   descomposición

pasos = ["Poner agua a hervir", "Agregar el arroz", "Esperar 15 minutos", "Apagar y servir"]
for i, p in enumerate(pasos, 1): print(f"{i}. {p}")
print("→ Un algoritmo son pasos claros, en orden y finitos.")

# --- RESULTADO ESPERADO ---
# 1. Poner agua a hervir
# 2. Agregar el arroz
# 3. Esperar 15 minutos
# 4. Apagar y servir
# → Un algoritmo son pasos claros, en orden y finitos.
