# Termodinámica · TD2 · Ciclos de motores: Otto, Diesel y Brayton
#
# EXPLICADO FÁCIL:
# Un motor de auto repite cuatro pasos: aspirar, comprimir, quemar-expandir y
# expulsar. Cada ciclo ideal modela una de esas máquinas.
#
# FÓRMULAS / SINTAXIS:
#   η_Otto = 1 − 1/r^(γ−1)
#   η_Brayton = 1 − 1/r_p^((γ−1)/γ)

g = 1.4
for r in (8, 10, 12):
    print(f"Otto r={r}: η = {1-1/r**(g-1):.1%}")
for rp in (8, 12, 20):
    print(f"Brayton r_p={rp}: η = {1-1/rp**((g-1)/g):.1%}")

# --- RESULTADO ESPERADO ---
# Otto r=8: η = 56.5%
# Otto r=10: η = 60.2%
# Otto r=12: η = 63.0%
# Brayton r_p=8: η = 44.8%
# Brayton r_p=12: η = 50.8%
# Brayton r_p=20: η = 57.5%
