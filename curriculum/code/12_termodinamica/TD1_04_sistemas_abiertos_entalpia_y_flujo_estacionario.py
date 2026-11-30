# Termodinámica · TD1 · Sistemas abiertos: entalpía y flujo estacionario
#
# EXPLICADO FÁCIL:
# En una turbina, una bomba o un intercambiador entra y sale fluido continuamente. La
# entalpía incluye la energía del fluido y el 'esfuerzo' de empujarlo.
#
# FÓRMULAS / SINTAXIS:
#   h = u + Pv
#   Q̇ − Ẇ = ṁ Δ(h + v²/2 + gz)
#   turbina: Ẇ = ṁ(h₁ − h₂)
#   válvula: h₁ = h₂

cp = 1.005           # kJ/kg·K, aire
m_dot = 5.0          # kg/s
T1, T2 = 900.0, 600.0
W_turb = m_dot*cp*(T1-T2)
print("potencia de la turbina:", round(W_turb), "kW")
Q_cal = m_dot*cp*(500-300)
print("calor para calentar el aire de 300 a 500 K:", round(Q_cal), "kW")

# --- RESULTADO ESPERADO ---
# potencia de la turbina: 1507 kW
# calor para calentar el aire de 300 a 500 K: 1005 kW
