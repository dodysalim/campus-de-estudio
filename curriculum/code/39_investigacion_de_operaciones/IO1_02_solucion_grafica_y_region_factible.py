# Investigación de Operaciones · IO1 · Solución gráfica y región factible
#
# EXPLICADO FÁCIL:
# Con dos productos, dibujas las restricciones y la mejor solución siempre está en una
# esquina de la zona permitida.
#
# FÓRMULAS / SINTAXIS:
#   región factible convexa
#   óptimo en un vértice
#   isoutilidad

import itertools, numpy as np
# vértices de la región: 2x+y<=100, x+2y<=80, x,y>=0
res = [(2,1,100),(1,2,80),(1,0,0),(0,1,0)]
pts = []
for (a1,b1,c1),(a2,b2,c2) in itertools.combinations(res,2):
    M = np.array([[a1,b1],[a2,b2]],float)
    if abs(np.linalg.det(M))>1e-9:
        x,y = np.linalg.solve(M,[c1,c2])
        if x>=-1e-9 and y>=-1e-9 and 2*x+y<=100+1e-9 and x+2*y<=80+1e-9: pts.append((round(float(x),2),round(float(y),2)))
for p in sorted(set(pts)): print("vértice", p, "→ Z =", round(40*p[0]+30*p[1],1))

# --- RESULTADO ESPERADO ---
# vértice (0.0, 0.0) → Z = 0.0
# vértice (0.0, 40.0) → Z = 1200.0
# vértice (40.0, 20.0) → Z = 2200.0
# vértice (50.0, 0.0) → Z = 2000.0
