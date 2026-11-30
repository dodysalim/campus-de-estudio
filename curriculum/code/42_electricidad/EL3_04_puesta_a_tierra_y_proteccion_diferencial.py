# Electricidad · EL3 · Puesta a tierra y protección diferencial
#
# EXPLICADO FÁCIL:
# La tierra da a la corriente de falla un camino fácil para que el disyuntor dispare y
# la carcasa de un aparato nunca quede viva.
#
# FÓRMULAS / SINTAXIS:
#   Diferencial: |I fase − I neutro| ≥ 30 mA → disparo
#   tierra + diferencial + disyuntor

I_fase = 5.00
for I_neutro in (4.99, 4.95):
    fuga = abs(I_fase - I_neutro)*1000
    print(f"fuga = {fuga:.0f} mA → dispara un diferencial de 30 mA: {fuga >= 30}")

# --- RESULTADO ESPERADO ---
# fuga = 10 mA → dispara un diferencial de 30 mA: False
# fuga = 50 mA → dispara un diferencial de 30 mA: True
