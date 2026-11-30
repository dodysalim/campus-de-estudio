# Mecánica de Fluidos · MF3 · Flujo externo: arrastre, sustentación y capa límite
#
# EXPLICADO FÁCIL:
# Sacar la mano por la ventanilla de un auto en marcha: sientes el aire empujarla
# (arrastre). Una capa muy fina de aire pegada a la superficie decide casi todo.
#
# FÓRMULAS / SINTAXIS:
#   F_D = ½ρv²C_D A
#   F_L = ½ρv²C_L A
#   Re_x = ρvx/μ
#   velocidad terminal

rho, v = 1.2, 30.0      # aire, 30 m/s (108 km/h)
Cd, A = 0.30, 2.2
FD = 0.5*rho*v**2*Cd*A
print("arrastre:", round(FD,1), "N")
print("potencia para vencerlo:", round(FD*v/1000,2), "kW")
print("a 60 m/s el arrastre se multiplica por", (60/30)**2)

# --- RESULTADO ESPERADO ---
# arrastre: 356.4 N
# potencia para vencerlo: 10.69 kW
# a 60 m/s el arrastre se multiplica por 4.0
