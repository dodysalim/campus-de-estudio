# Electricidad · EL1 · Circuitos serie y paralelo
#
# EXPLICADO FÁCIL:
# En serie, todo está en una sola fila: si se corta uno, se apaga todo (como las luces
# viejas de Navidad). En paralelo, cada aparato tiene su propio camino: la casa
# funciona así.
#
# FÓRMULAS / SINTAXIS:
#   Serie: Rt = ΣR, I igual
#   Paralelo: 1/Rt = Σ(1/R), V igual

R1, R2, R3 = 10, 20, 30
print("Serie:", R1+R2+R3, "Ω")
rp = 1/(1/R1+1/R2+1/R3)
print("Paralelo:", round(rp,3), "Ω")
V = 12
print("Corriente total en paralelo:", round(V/rp,2), "A")
print("Corriente en serie:", round(V/(R1+R2+R3),2), "A")

# --- RESULTADO ESPERADO ---
# Serie: 60 Ω
# Paralelo: 5.455 Ω
# Corriente total en paralelo: 2.2 A
# Corriente en serie: 0.2 A
