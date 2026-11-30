# Termodinámica · TD2 · Segunda ley, máquinas térmicas y Carnot
#
# EXPLICADO FÁCIL:
# El calor fluye solo de caliente a frío por sí mismo. Un motor aprovecha esa 'caída'
# de calor para producir trabajo, pero nunca puede convertirlo todo.
#
# FÓRMULAS / SINTAXIS:
#   η = 1 − Q_L/Q_H
#   η_Carnot = 1 − T_L/T_H
#   COP_R = Q_L/W
#   COP_BC = Q_H/W

TH, TL = 600+273.15, 300+273.15
eta = 1 - TL/TH
print("eficiencia máxima (Carnot):", round(eta*100,1), "%")
QH = 1000
print("trabajo máximo:", round(eta*QH,1), "kJ  calor rechazado mínimo:", round(QH*(1-eta),1), "kJ")
print("COP de un refrigerador Carnot (−10 °C a 35 °C):", round(263.15/(308.15-263.15),2))

# --- RESULTADO ESPERADO ---
# eficiencia máxima (Carnot): 34.4 %
# trabajo máximo: 343.6 kJ  calor rechazado mínimo: 656.4 kJ
# COP de un refrigerador Carnot (−10 °C a 35 °C): 5.85
