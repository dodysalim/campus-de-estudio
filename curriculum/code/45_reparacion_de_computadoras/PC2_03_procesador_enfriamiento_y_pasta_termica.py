# Reparación de Computadoras · PC2 · Procesador, enfriamiento y pasta térmica
#
# EXPLICADO FÁCIL:
# El procesador genera calor; si no sale, se ralentiza o se apaga para protegerse. La
# pasta térmica llena los huecos microscópicos entre el chip y el disipador.
#
# FÓRMULAS / SINTAXIS:
#   ΔT = T_CPU − T_ambiente
#   R_térmica = ΔT/P

P = 95        # W disipados por el CPU
T_amb = 25
R_bueno, R_polvo = 0.35, 0.80     # K/W del conjunto disipador+aire
print("T con enfriador limpio:", round(T_amb+P*R_bueno), "°C")
print("T con polvo/pasta seca:", round(T_amb+P*R_polvo), "°C → throttling")

# --- RESULTADO ESPERADO ---
# T con enfriador limpio: 58 °C
# T con polvo/pasta seca: 101 °C → throttling
