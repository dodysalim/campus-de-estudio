# Ecuaciones Diferenciales · ED3 · Métodos numéricos: Euler y Runge–Kutta
#
# EXPLICADO FÁCIL:
# Cuando no hay una fórmula, caminas paso a paso: en cada punto miras la pendiente,
# avanzas un poquito y repites. Euler es el paso más simple; Runge–Kutta mira varias
# pendientes y es más preciso.
#
# FÓRMULAS / SINTAXIS:
#   Euler: yₙ₊₁ = yₙ + h f
#   RK4: (h/6)(k₁ + 2k₂ + 2k₃ + k₄)
#   error O(h) vs O(h⁴)
#   stiff → implícitos

import math
f = lambda x,y: y - x**2 + 1    # y(0)=0.5, solución: (x+1)^2 - 0.5 e^x
exacta = lambda x: (x+1)**2 - 0.5*math.exp(x)
def euler(h):
    x,y = 0.0,0.5
    while x < 2-1e-12: y += h*f(x,y); x += h
    return y
def rk4(h):
    x,y = 0.0,0.5
    while x < 2-1e-12:
        k1=f(x,y); k2=f(x+h/2,y+h*k1/2); k3=f(x+h/2,y+h*k2/2); k4=f(x+h,y+h*k3)
        y += h*(k1+2*k2+2*k3+k4)/6; x += h
    return y
print("exacto y(2) =", round(exacta(2),6))
for h in (0.2, 0.1): print(f"h={h}: Euler error {abs(euler(h)-exacta(2)):.5f}  RK4 error {abs(rk4(h)-exacta(2)):.8f}")

# --- RESULTADO ESPERADO ---
# exacto y(2) = 5.305472
# h=0.2: Euler error 0.43969  RK4 error 0.00010895
# h=0.1: Euler error 0.24197  RK4 error 0.00000699
