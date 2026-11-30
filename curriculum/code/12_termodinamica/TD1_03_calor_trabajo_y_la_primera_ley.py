# Termodinámica · TD1 · Calor, trabajo y la primera ley
#
# EXPLICADO FÁCIL:
# La energía no se crea ni se destruye: si calientas una olla cerrada y no se mueve,
# todo el calor se convierte en energía interna (más temperatura).
#
# FÓRMULAS / SINTAXIS:
#   ΔU = Q − W
#   Q = m c ΔT
#   Q_latente = m h_fg
#   ciclo: Q_neto = W_neto

m, c = 2.0, 4.18      # kg de agua, kJ/kg·K
Q = m*c*(80-20)
print("calor para calentar de 20 a 80 °C:", round(Q,1), "kJ")
print("calor para evaporar 2 kg:", 2*2257, "kJ")
Q_in, W_out = 500, 180
print("cambio de energía interna:", Q_in - W_out, "kJ")

# --- RESULTADO ESPERADO ---
# calor para calentar de 20 a 80 °C: 501.6 kJ
# calor para evaporar 2 kg: 4514 kJ
# cambio de energía interna: 320 kJ
