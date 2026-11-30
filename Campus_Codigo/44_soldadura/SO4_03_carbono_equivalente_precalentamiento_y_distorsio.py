# Soldadura · SO4 · Carbono equivalente, precalentamiento y distorsión
#
# EXPLICADO FÁCIL:
# Cuanto más duro y grueso es el acero, más rápido se enfría y más se agrieta.
# Precalentar frena el enfriamiento.
#
# FÓRMULAS / SINTAXIS:
#   CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15

C, Mn, Cr, Mo, V, Ni, Cu = 0.20, 1.00, 0.10, 0.05, 0.0, 0.10, 0.20
CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15
print("CE =", round(CE,3))
print("Soldabilidad:", "buena" if CE < 0.35 else "requiere cuidado (precalentamiento)" if CE <= 0.50 else "crítica")

# --- RESULTADO ESPERADO ---
# CE = 0.417
# Soldabilidad: requiere cuidado (precalentamiento)
