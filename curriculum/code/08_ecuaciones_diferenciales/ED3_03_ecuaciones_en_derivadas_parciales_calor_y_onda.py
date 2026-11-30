# Ecuaciones Diferenciales · ED3 · Ecuaciones en derivadas parciales: calor y onda
#
# EXPLICADO FÁCIL:
# La temperatura en una barra depende de la posición y del tiempo; una cuerda de
# guitarra vibra en espacio y tiempo. Dos variables: ecuaciones en derivadas
# parciales.
#
# FÓRMULAS / SINTAXIS:
#   u_t = αu_xx
#   u_tt = c²u_xx
#   u_xx + u_yy = 0
#   separación de variables
#   Fourier
#   α Δt/Δx² ≤ 1/2

import numpy as np
L, alpha, nx = 1.0, 0.01, 51
x = np.linspace(0,L,nx); dx = x[1]-x[0]
dt = 0.4*dx**2/alpha
u = np.where((x>0.4)&(x<0.6), 100.0, 0.0)      # pulso de calor inicial
for paso in range(int(5.0/dt)):
    u[1:-1] += alpha*dt/dx**2*(u[2:]-2*u[1:-1]+u[:-2]); u[0]=u[-1]=0
print("temperatura máxima tras 5 s:", round(u.max(),2), "°C  (el pulso de 100 °C se fue repartiendo a lo largo de la barra)")

# --- RESULTADO ESPERADO ---
# temperatura máxima tras 5 s: 22.07 °C  (el pulso de 100 °C se fue repartiendo a lo largo de la barra)
