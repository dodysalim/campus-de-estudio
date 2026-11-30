# Electricidad · EL3 · Instalación residencial: circuitos, conductores y protecciones
#
# EXPLICADO FÁCIL:
# Una casa se divide en circuitos, cada uno con su cable del grosor justo y su
# disyuntor: el disyuntor protege al cable, no al aparato.
#
# FÓRMULAS / SINTAXIS:
#   I = P/V
#   I(diseño) ≤ I(disyuntor) ≤ ampacidad del cable
#   12 AWG → 20 A
#   14 AWG → 15 A

cargas = {"iluminación": 600, "tomas sala": 1500, "ducha": 4400}   # W
V = 120
for n, P in cargas.items():
    I = P/V
    print(f"{n:12s}: {I:5.1f} A")
print("Ducha de 4400 W a 240 V:", round(4400/240,1), "A → circuito propio, con conductor y disyuntor dimensionados con margen según la norma")

# --- RESULTADO ESPERADO ---
# iluminación :   5.0 A
# tomas sala  :  12.5 A
# ducha       :  36.7 A
# Ducha de 4400 W a 240 V: 18.3 A → circuito propio, con conductor y disyuntor dimensionados con margen según la norma
