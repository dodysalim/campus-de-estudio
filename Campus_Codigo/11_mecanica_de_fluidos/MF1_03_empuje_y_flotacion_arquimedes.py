# Mecánica de Fluidos · MF1 · Empuje y flotación (Arquímedes)
#
# EXPLICADO FÁCIL:
# Un barco de acero flota y un clavo se hunde: no importa el material, importa cuánta
# agua desplazas comparada con tu peso.
#
# FÓRMULAS / SINTAXIS:
#   E = ρ_f·g·V_sum
#   flota si ρ_cuerpo < ρ_fluido
#   equilibrio: W = E

rho_agua, g = 1000, 9.81
m_bloque, V_bloque = 600, 1.0
print("densidad del bloque:", m_bloque/V_bloque, "→", "flota" if m_bloque/V_bloque < rho_agua else "se hunde")
fraccion = (m_bloque/V_bloque)/rho_agua
print(f"fracción sumergida: {fraccion:.0%}")
print("empuje si se sumerge todo:", rho_agua*g*V_bloque, "N  peso:", m_bloque*g, "N")

# --- RESULTADO ESPERADO ---
# densidad del bloque: 600.0 → flota
# fracción sumergida: 60%
# empuje si se sumerge todo: 9810.0 N  peso: 5886.0 N
