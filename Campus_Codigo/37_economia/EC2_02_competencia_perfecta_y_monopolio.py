# Economía · EC2 · Competencia perfecta y monopolio
#
# EXPLICADO FÁCIL:
# Si hay mil vendedores iguales, nadie manda en el precio. Si hay uno solo, él lo
# fija.
#
# FÓRMULAS / SINTAXIS:
#   competencia: P = CMg
#   monopolio: IMg = CMg, P > CMg
#   pérdida de eficiencia

from sympy import symbols, diff, solve
Q = symbols("Q")
P = 100 - Q; CT = 20 + 10*Q
IT = P*Q; IMg = diff(IT,Q); CMg = diff(CT,Q)
Qm = solve(IMg-CMg, Q)[0]; Pm = P.subs(Q,Qm)
print("monopolio: Q =", Qm, " P =", Pm, " beneficio =", (Pm-10)*Qm-20)
Qc = solve(P-CMg, Q)[0]
print("competencia: Q =", Qc, " P =", P.subs(Q,Qc))

# --- RESULTADO ESPERADO ---
# monopolio: Q = 45  P = 55  beneficio = 2005
# competencia: Q = 90  P = 10
