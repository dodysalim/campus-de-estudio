# Excel · XL2 · Validación de datos y formato condicional
#
# EXPLICADO FÁCIL:
# Evita errores desde el origen (que no escriban «mil» en vez de 1000) y resalta lo
# importante con colores.
#
# FÓRMULAS / SINTAXIS:
#   Datos > Validación
#   Inicio > Formato condicional
#   lista desplegable
#   fórmula personalizada

ventas = [120, 80, 200, 95]
meta = 100
for v in ventas: print(v, "→", "VERDE: cumple" if v >= meta else "ROJO: bajo meta")
print("Regla de formato condicional: =B2<$F$1 (rojo si está bajo la meta)")

# --- RESULTADO ESPERADO ---
# 120 → VERDE: cumple
# 80 → ROJO: bajo meta
# 200 → VERDE: cumple
# 95 → ROJO: bajo meta
# Regla de formato condicional: =B2<$F$1 (rojo si está bajo la meta)
