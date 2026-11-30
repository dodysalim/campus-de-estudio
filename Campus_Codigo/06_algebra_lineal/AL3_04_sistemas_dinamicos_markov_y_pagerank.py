# Álgebra Lineal · AL3 · Sistemas dinámicos, Markov y PageRank
#
# EXPLICADO FÁCIL:
# Una población que cambia año a año, o un usuario que salta de página en página, se
# describen multiplicando por una matriz una y otra vez. El destino lo marca el
# autovalor dominante.
#
# FÓRMULAS / SINTAXIS:
#   xₖ = Aᵏx₀
#   estado estacionario: Pπ = π (λ=1)
#   PageRank
#   estable si |λ| < 1

import numpy as np
P = np.array([[0.9,0.5],[0.1,0.5]])     # columnas suman 1: soleado/lluvioso
val, vec = np.linalg.eig(P)
i = np.argmax(val.real); pi = (vec[:,i]/vec[:,i].sum()).real
print("estado estacionario:", pi.round(3), " (λ =", round(val[i].real,3),")")
L = np.array([[0,1,1,0],[0,0,1,1],[1,0,0,1],[0,0,0,0]],float).T
L[:, 3] = 0.25; L = L/L.sum(0)
M = 0.85*L + 0.15/4*np.ones((4,4)); r = np.ones(4)/4
for _ in range(100): r = M@r
print("PageRank de 4 páginas:", r.round(3))

# --- RESULTADO ESPERADO ---
# estado estacionario: [0.833 0.167]  (λ = 1.0 )
# PageRank de 4 páginas: [0.221 0.196 0.279 0.304]
