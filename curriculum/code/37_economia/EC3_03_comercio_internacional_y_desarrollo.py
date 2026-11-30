# Economía · EC3 · Comercio internacional y desarrollo
#
# EXPLICADO FÁCIL:
# Los países comercian porque cada uno produce mejor algunas cosas; ambos ganan,
# aunque no todos dentro del país ganan igual.
#
# FÓRMULAS / SINTAXIS:
#   ventaja comparativa
#   arancel
#   balanza comercial
#   Gini
#   diversificación

import numpy as np
def gini(x):
    x = np.sort(np.array(x,float)); n=len(x)
    return (2*np.sum((np.arange(1,n+1))*x)/(n*x.sum())) - (n+1)/n
print("Gini sociedad igualitaria:", round(gini([10,10,10,10,10]),3))
print("Gini sociedad desigual:", round(gini([1,1,2,3,50]),3))
X, M = 120, 140
print("balanza comercial:", X-M)

# --- RESULTADO ESPERADO ---
# Gini sociedad igualitaria: 0.0
# Gini sociedad desigual: 0.702
# balanza comercial: -20
