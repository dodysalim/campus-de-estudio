# Cálculo Multivariable · CM2 · Coordenadas polares, cilíndricas y esféricas; integrales triples
#
# EXPLICADO FÁCIL:
# Para integrar sobre un círculo o una esfera, usar x e y es incómodo. Cambiar a radio
# y ángulo hace el cálculo mucho más simple.
#
# FÓRMULAS / SINTAXIS:
#   polares: dA = r dr dθ
#   cilíndricas: dV = r dz dr dθ
#   esféricas: dV = ρ² sen φ dρ dφ dθ
#   Jacobiano

import sympy as sp
r,th,ph,rho,R = sp.symbols("r theta phi rho R", positive=True)
A = sp.integrate(sp.integrate(r, (r,0,3)), (th,0,2*sp.pi)); print("área del círculo r=3:", A)
V = sp.integrate(rho**2*sp.sin(ph), (rho,0,R), (ph,0,sp.pi), (th,0,2*sp.pi)); print("volumen de la esfera:", V)
Gauss = sp.integrate(sp.exp(-r**2)*r, (r,0,sp.oo))*2*sp.pi; print("∬e^(−x²−y²) dA =", Gauss)

# --- RESULTADO ESPERADO ---
# área del círculo r=3: 9*pi
# volumen de la esfera: 4*pi*R**3/3
# ∬e^(−x²−y²) dA = pi
