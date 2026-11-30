# Fundamentos de Producción · PR3 · Lean manufacturing y Six Sigma
#
# EXPLICADO FÁCIL:
# Lean elimina desperdicios; Six Sigma reduce la variación. Juntos hacen procesos
# rápidos y confiables.
#
# FÓRMULAS / SINTAXIS:
#   OEE = D × R × C
#   DPMO = defectos/(unidades·oportunidades)·10⁶
#   DMAIC
#   kanban

disp, rend, cal = 0.90, 0.95, 0.98
print("OEE =", round(disp*rend*cal,3))
def_, un, op = 45, 5000, 4
dpmo = def_/(un*op)*1e6
print("DPMO =", dpmo)
from scipy.stats import norm
print("nivel sigma ≈", round(float(norm.ppf(1-dpmo/1e6))+1.5,2))

# --- RESULTADO ESPERADO ---
# OEE = 0.838
# DPMO = 2250.0
# nivel sigma ≈ 4.34
