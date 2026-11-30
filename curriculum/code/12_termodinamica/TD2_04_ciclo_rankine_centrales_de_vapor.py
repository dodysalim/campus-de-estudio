# Termodinámica · TD2 · Ciclo Rankine: centrales de vapor
#
# EXPLICADO FÁCIL:
# Una central térmica hierve agua, el vapor mueve una turbina, se condensa y una bomba
# la devuelve a la caldera: un ciclo cerrado que usa el agua una y otra vez.
#
# FÓRMULAS / SINTAXIS:
#   η = (w_turb − w_bomba)/q_caldera
#   recalentamiento
#   regeneración
#   cogeneración
#   ciclo combinado

# Entalpías (kJ/kg) de tablas de vapor para P_caldera = 8 MPa, T = 500 °C, P_cond = 10 kPa
h1, h2 = 191.8, 199.9        # salida del condensador, salida de la bomba
h3, h4 = 3399.5, 2129.9      # entrada y salida de la turbina
wt, wb = h3-h4, h2-h1
qin = h3-h2
print("trabajo turbina:", round(wt,1), " bomba:", round(wb,1), "kJ/kg")
print("eficiencia del ciclo:", round((wt-wb)/qin*100,1), "%")

# --- RESULTADO ESPERADO ---
# trabajo turbina: 1269.6  bomba: 8.1 kJ/kg
# eficiencia del ciclo: 39.4 %
