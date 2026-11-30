# Finanzas · FI1 · Valoración de bonos y tasas de interés
#
# EXPLICADO FÁCIL:
# Un bono es un préstamo que tú le haces a una empresa o gobierno: te paga cupones y
# te devuelve el capital al vencimiento.
#
# FÓRMULAS / SINTAXIS:
#   P = Σ C/(1+y)^t + N/(1+y)^n
#   precio ↓ cuando y ↑
#   duración

def precio(N, cup, y, n):
    return sum(N*cup/(1+y)**t for t in range(1,n+1)) + N/(1+y)**n
for y in (0.04, 0.06, 0.08):
    print(f"YTM {y:.0%}: precio = {precio(1000,0.06,y,5):.2f}")

# --- RESULTADO ESPERADO ---
# YTM 4%: precio = 1089.04
# YTM 6%: precio = 1000.00
# YTM 8%: precio = 920.15
