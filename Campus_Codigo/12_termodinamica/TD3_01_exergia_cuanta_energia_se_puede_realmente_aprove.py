# Termodinámica · TD3 · Exergía: cuánta energía se puede realmente aprovechar
#
# EXPLICADO FÁCIL:
# Un balde de agua tibia contiene energía, pero casi nada de esa energía puede mover
# una turbina. La exergía mide la energía útil, la que realmente puede producir
# trabajo.
#
# FÓRMULAS / SINTAXIS:
#   Ex_Q = Q(1 − T₀/T)
#   X_dest = T₀ S_gen
#   η_II = Ex_útil/Ex_entrada

T0 = 298.15
Q = 1000.0
for T in (400, 600, 1200):
    print(f"1000 kJ de calor a {T} K → exergía {Q*(1-T0/T):.0f} kJ")
Sgen = 3.2   # kJ/K
print("exergía destruida:", round(T0*Sgen), "kJ")

# --- RESULTADO ESPERADO ---
# 1000 kJ de calor a 400 K → exergía 255 kJ
# 1000 kJ de calor a 600 K → exergía 503 kJ
# 1000 kJ de calor a 1200 K → exergía 752 kJ
# exergía destruida: 954 kJ
