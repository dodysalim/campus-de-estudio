# Ecuaciones Diferenciales · ED2 · Sistemas de EDO y diagramas de fase
#
# EXPLICADO FÁCIL:
# Dos poblaciones que se afectan entre sí (depredadores y presas) se describen con un
# sistema de ecuaciones. El diagrama de fase muestra el destino de todas las posibles
# condiciones iniciales.
#
# FÓRMULAS / SINTAXIS:
#   x′ = Ax
#   x = Σcᵢvᵢe^(λᵢt)
#   Re(λ) < 0 estable
#   jacobiana
#   solve_ivp

import numpy as np
from scipy.integrate import solve_ivp
A = np.array([[0,1],[-2,-3]])
print("autovalores:", np.linalg.eigvals(A), "→ estable (ambos negativos)")
# modelo SIR
def sir(t, y, b=0.4, g=0.1):
    S,I,R = y; return [-b*S*I, b*S*I - g*I, g*I]
r = solve_ivp(sir, [0,100], [0.99,0.01,0.0], t_eval=[0,20,40,60,100])
for t,(S,I,R) in zip(r.t, r.y.T): print(f"t={t:5.0f}  S={S:.2f}  I={I:.2f}  R={R:.2f}")

# --- RESULTADO ESPERADO ---
# autovalores: [-1.+0.j -2.+0.j] → estable (ambos negativos)
# t=    0  S=0.99  I=0.01  R=0.00
# t=   20  S=0.22  I=0.41  R=0.37
# t=   40  S=0.03  I=0.10  R=0.87
# t=   60  S=0.02  I=0.02  R=0.96
# t=  100  S=0.02  I=0.00  R=0.98
