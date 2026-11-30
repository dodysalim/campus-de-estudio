# Termodinámica · TD3 · Combustión y balance de energía
#
# EXPLICADO FÁCIL:
# Quemar un combustible es una reacción con oxígeno que libera calor. Hay que saber
# cuánto aire se necesita y cuánta energía se obtiene.
#
# FÓRMULAS / SINTAXIS:
#   CH₄ + 2(O₂ + 3,76N₂) → CO₂ + 2H₂O + 7,52N₂
#   AF = m_aire/m_comb
#   η_caldera = Q_útil/(ṁ PCI)

M = {"C":12.011,"H":1.008,"O":15.999,"N":14.007}
m_aire_mol = 2*(32 + 3.76*28.0134)
m_CH4 = 12.011 + 4*1.008
print("relación aire–combustible teórica:", round(m_aire_mol/m_CH4,2), "kg aire/kg CH4")
PCI, m_dot = 50.0e3, 0.02        # kJ/kg, kg/s
Q_total = PCI*m_dot
print("potencia térmica:", Q_total, "kW   con η = 88 % →", round(0.88*Q_total), "kW útiles")
print("CO₂ emitido:", round(m_dot*44.01/m_CH4*3600,1), "kg/h")

# --- RESULTADO ESPERADO ---
# relación aire–combustible teórica: 17.12 kg aire/kg CH4
# potencia térmica: 1000.0 kW   con η = 88 % → 880 kW útiles
# CO₂ emitido: 197.5 kg/h
