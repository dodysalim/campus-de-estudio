# Refrigeración y Aire Acondicionado · RF5 · Electricidad del sistema: compresor, capacitores y relés
#
# EXPLICADO FÁCIL:
# El compresor monofásico necesita un 'empujón' al arrancar: el capacitor y el relé se
# lo dan.
#
# FÓRMULAS / SINTAXIS:
#   R(S–R) = R(C–S) + R(C–R)
#   I(medida) ≤ RLA
#   capacitor ±5–10 %

Rcs, Rcr = 3.2, 1.4
print("R(S–R) esperada:", round(Rcs+Rcr,2), "Ω")
RLA, I = 6.8, 7.9
print("Corriente medida / RLA:", round(I/RLA,2))
C_placa, C_med = 35, 29
print("Capacitor desviado:", round((C_placa-C_med)/C_placa*100,1), "% → cambiar" if (C_placa-C_med)/C_placa>0.10 else "% → aceptable")

# --- RESULTADO ESPERADO ---
# R(S–R) esperada: 4.6 Ω
# Corriente medida / RLA: 1.16
# Capacitor desviado: 17.1 % → cambiar
