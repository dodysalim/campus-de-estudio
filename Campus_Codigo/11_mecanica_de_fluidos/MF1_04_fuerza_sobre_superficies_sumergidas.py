# Mecánica de Fluidos · MF1 · Fuerza sobre superficies sumergidas
#
# EXPLICADO FÁCIL:
# Una compuerta de una represa soporta el empuje del agua. Como la presión crece con
# la profundidad, la fuerza no actúa en el centro, sino más abajo.
#
# FÓRMULAS / SINTAXIS:
#   F = ρ g h_c A
#   y_cp = y_c + I_c/(y_c A)
#   I_c(rect) = b h³/12

rho, g = 1000, 9.81
b, h, prof_sup = 2.0, 3.0, 1.0      # ancho, alto de la compuerta; profundidad de su borde superior
A = b*h; hc = prof_sup + h/2
F = rho*g*hc*A
Ic = b*h**3/12
ycp = hc + Ic/(hc*A)
print("fuerza:", round(F/1000,1), "kN")
print("centro de presión a", round(ycp,3), "m de profundidad (centroide:", hc, "m)")

# --- RESULTADO ESPERADO ---
# fuerza: 147.2 kN
# centro de presión a 2.8 m de profundidad (centroide: 2.5 m)
