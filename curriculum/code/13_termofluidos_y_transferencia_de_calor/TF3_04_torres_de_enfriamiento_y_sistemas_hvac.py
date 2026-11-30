# Termofluidos y Transferencia de Calor · TF3 · Torres de enfriamiento y sistemas HVAC
#
# EXPLICADO FÁCIL:
# Las torres enfrían agua dejando que una parte se evapore, como cuando el sudor te
# enfría. Los sistemas HVAC combinan todo: calor, humedad, aire y energía.
#
# FÓRMULAS / SINTAXIS:
#   rango = T_ent − T_sal
#   aproximación = T_sal − T_bh
#   Q = ṁ cp rango
#   carga = suma de ganancias
#   kW/TR

m, cp = 25.0, 4.18       # kg/s de agua
T_ent, T_sal, T_bh = 35.0, 29.0, 25.0
rango, aprox = T_ent-T_sal, T_sal-T_bh
Q = m*cp*rango
evap = m*rango/7*0.01
print(f"rango = {rango} K  aproximación = {aprox} K  calor rechazado = {Q:.0f} kW")
print(f"agua evaporada ≈ {evap*3600:.0f} kg/h")
print("capacidad:", round(Q/3.517,1), "TR")

# --- RESULTADO ESPERADO ---
# rango = 6.0 K  aproximación = 4.0 K  calor rechazado = 627 kW
# agua evaporada ≈ 771 kg/h
# capacidad: 178.3 TR
