# Mecánica de Fluidos · MF3 · Régimen laminar y turbulento: número de Reynolds
#
# EXPLICADO FÁCIL:
# El humo de una vela sube liso al principio (laminar) y luego se agita en remolinos
# (turbulento). El número de Reynolds dice en qué régimen está.
#
# FÓRMULAS / SINTAXIS:
#   Re = ρvD/μ
#   laminar < 2300
#   turbulento > 4000
#   f = 64/Re (laminar)

rho, mu = 1000, 1.0e-3
D = 0.05
for v in (0.02, 0.5):
    Re = rho*v*D/mu
    print(f"v={v} m/s → Re={Re:.0f} →", "laminar" if Re<2300 else "turbulento" if Re>4000 else "transición")

# --- RESULTADO ESPERADO ---
# v=0.02 m/s → Re=1000 → laminar
# v=0.5 m/s → Re=25000 → turbulento
