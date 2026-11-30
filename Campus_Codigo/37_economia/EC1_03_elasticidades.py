# Economía · EC1 · Elasticidades
#
# EXPLICADO FÁCIL:
# Si sube el precio del pan casi no cambias tu consumo (inelástico); si sube el de un
# restaurante caro, dejas de ir (elástico).
#
# FÓRMULAS / SINTAXIS:
#   Ed = %ΔQ/%ΔP
#   ingreso = P·Q
#   elasticidad ingreso
#   cruzada

def elas(p0,q0,p1,q1):
    pm,qm = (p0+p1)/2,(q0+q1)/2
    return ((q1-q0)/qm)/((p1-p0)/pm)
E = elas(10,100,12,85)
print("elasticidad (punto medio):", round(E,2), "→", "elástica" if abs(E)>1 else "inelástica")
print("ingreso antes:", 10*100, " después:", 12*85)

# --- RESULTADO ESPERADO ---
# elasticidad (punto medio): -0.89 → inelástica
# ingreso antes: 1000  después: 1020
