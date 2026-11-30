# Economía · EC2 · Producción y costos de la empresa
#
# EXPLICADO FÁCIL:
# Más trabajadores producen más, pero al final se estorban entre sí: rendimientos
# decrecientes.
#
# FÓRMULAS / SINTAXIS:
#   CT = CF + CV
#   CMg = ΔCT/ΔQ
#   CMe = CT/Q
#   beneficio máximo: IMg = CMg

import numpy as np
Q = np.arange(1,8)
CF = 50; CV = 10*Q + 2*Q**2
CT = CF + CV
CMe = CT/Q; CMg = np.diff(np.r_[CF, CT])
for q,a,m in zip(Q,CMe,CMg): print(f"Q={q}: CMe={a:6.2f}  CMg={m:6.2f}")

# --- RESULTADO ESPERADO ---
# Q=1: CMe= 62.00  CMg= 12.00
# Q=2: CMe= 39.00  CMg= 16.00
# Q=3: CMe= 32.67  CMg= 20.00
# Q=4: CMe= 30.50  CMg= 24.00
# Q=5: CMe= 30.00  CMg= 28.00
# Q=6: CMe= 30.33  CMg= 32.00
# Q=7: CMe= 31.14  CMg= 36.00
