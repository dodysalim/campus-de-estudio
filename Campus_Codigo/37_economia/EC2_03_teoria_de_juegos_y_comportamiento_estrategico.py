# Economía · EC2 · Teoría de juegos y comportamiento estratégico
#
# EXPLICADO FÁCIL:
# Cuando mis decisiones dependen de lo que hagas tú y las tuyas de lo que haga yo,
# estamos en un juego.
#
# FÓRMULAS / SINTAXIS:
#   equilibrio de Nash
#   dilema del prisionero
#   Cournot
#   fallas de mercado

import numpy as np
A = np.array([[-1,-10],[0,-5]])   # pagos fila (cooperar, traicionar)
B = np.array([[-1,0],[-10,-5]])   # pagos columna
for i in range(2):
    for j in range(2):
        if A[i,j]==A[:,j].max() and B[i,j]==B[i,:].max(): print("equilibrio de Nash en (", ["cooperar","traicionar"][i], ",", ["cooperar","traicionar"][j], ")")

# --- RESULTADO ESPERADO ---
# equilibrio de Nash en ( traicionar , traicionar )
