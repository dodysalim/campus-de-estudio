# Lógica de Programación · LP2 · Funciones y descomposición de problemas
#
# EXPLICADO FÁCIL:
# Una función es una mini-máquina: le das datos, hace su trabajo y te devuelve un
# resultado. Así divides un problema grande en partes manejables.
#
# FÓRMULAS / SINTAXIS:
#   función nombre(parámetros) → retorno
#   DRY
#   alcance local

def promedio(lista): return sum(lista) / len(lista)
def es_aprobado(n): return n >= 14
def reporte(notas):
    p = promedio(notas)
    return f"promedio {p:.1f} → " + ("aprobado" if es_aprobado(p) else "no aprobado")
print(reporte([14, 16, 18]))
print(reporte([8, 10, 12]))

# --- RESULTADO ESPERADO ---
# promedio 16.0 → aprobado
# promedio 10.0 → no aprobado
