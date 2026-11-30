# Fundamentos de Producción · PR1 · Qué es un sistema de producción
#
# EXPLICADO FÁCIL:
# Una fábrica de pan: entra harina, agua y trabajo; sale pan. Producir es transformar
# entradas en salidas que valen más.
#
# FÓRMULAS / SINTAXIS:
#   productividad = salidas/entradas
#   MTS/MTO
#   cadena de valor

salidas, horas, personas = 1200, 160, 5
print("productividad:", salidas/(horas*personas), "unidades por hora-hombre")
print("si sube a 1500 unidades:", 1500/(horas*personas), "→ mejora de", round((1500/1200-1)*100,1), "%")

# --- RESULTADO ESPERADO ---
# productividad: 1.5 unidades por hora-hombre
# si sube a 1500 unidades: 1.875 → mejora de 25.0 %
