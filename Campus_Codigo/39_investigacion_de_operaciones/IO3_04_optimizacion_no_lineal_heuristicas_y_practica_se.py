# Investigación de Operaciones · IO3 · Optimización no lineal, heurísticas y práctica senior
#
# EXPLICADO FÁCIL:
# Cuando el problema es demasiado grande o no lineal para resolverlo exacto, se busca
# una muy buena solución con métodos inteligentes.
#
# FÓRMULAS / SINTAXIS:
#   KKT
#   convexidad
#   Bellman
#   recocido simulado
#   algoritmos genéticos
#   frente de Pareto

from scipy.optimize import minimize
f = lambda x: (x[0]-3)**2 + (x[1]+1)**2 + x[0]*x[1]
r = minimize(f, [0,0], constraints={"type":"ineq","fun":lambda x: 4 - x[0]-x[1]})
print("mínimo con restricción x+y<=4:", [round(float(v),3) for v in r.x], " f =", round(float(r.fun),3))
# Programación dinámica: mochila 0/1
v=[60,100,120]; w=[10,20,30]; W=50
dp=[0]*(W+1)
for i in range(3):
    for cap in range(W, w[i]-1, -1): dp[cap]=max(dp[cap], dp[cap-w[i]]+v[i])
print("mochila por programación dinámica:", dp[W])

# --- RESULTADO ESPERADO ---
# mínimo con restricción x+y<=4: [4.667, -3.333]  f = -7.333
# mochila por programación dinámica: 220
