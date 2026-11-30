# Refrigeración y Aire Acondicionado · RF3 · Sobrecalentamiento y subenfriamiento
#
# EXPLICADO FÁCIL:
# Son los dos 'signos vitales' del sistema: te dicen si el refrigerante está bien
# cargado y si el evaporador y el condensador trabajan como deben.
#
# FÓRMULAS / SINTAXIS:
#   SH = T_succión − T_sat(P_baja)
#   SC = T_sat(P_alta) − T_línea líquido

# R-134a: presión absoluta (kPa) y temperatura de saturación (°C), valores de referencia redondeados
TAB = [(200.6,-10),(292.8,0),(414.6,10),(571.7,20),(770.2,30),(1016.6,40),(1318,50)]
def tsat(p_kpa):
    for (p0,t0),(p1,t1) in zip(TAB,TAB[1:]):
        if p0 <= p_kpa <= p1: return t0+(t1-t0)*(p_kpa-p0)/(p1-p0)
    raise ValueError("fuera de la tabla")
p_baja_man = 190          # kPa manométrica
p_alta_man = 900
sat_b = tsat(p_baja_man+101.3)
sat_a = tsat(p_alta_man+101.3)
T_succion, T_liquido = 6.0, 33.0
print("Tsat baja:", round(sat_b,1), "°C   Tsat alta:", round(sat_a,1), "°C")
print("Sobrecalentamiento:", round(T_succion-sat_b,1), "K")
print("Subenfriamiento:", round(sat_a-T_liquido,1), "K")

# --- RESULTADO ESPERADO ---
# Tsat baja: -0.2 °C   Tsat alta: 39.4 °C
# Sobrecalentamiento: 6.2 K
# Subenfriamiento: 6.4 K
