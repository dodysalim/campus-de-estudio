# Contabilidad · CT2 · Ajustes: devengados, diferidos y depreciación
#
# EXPLICADO FÁCIL:
# Pagar un seguro anual en enero no significa que sea gasto de enero: se reparte mes a
# mes. Los ajustes ponen cada ingreso y gasto en el periodo que le corresponde.
#
# FÓRMULAS / SINTAXIS:
#   Depreciación = (costo − residual)/vida útil
#   gasto diferido
#   ingreso diferido
#   devengado
#   provisión

costo, residual, vida = 12000, 2000, 5
dep = (costo-residual)/vida
print("depreciación anual:", dep, " mensual:", round(dep/12,2))
for año in range(1,6): print(f"año {año}: depreciación acumulada {dep*año:.0f}  valor en libros {costo-dep*año:.0f}")
seguro, meses_usados = 1200, 4
print("seguro: gasto del periodo =", seguro/12*meses_usados, " pendiente (activo diferido) =", seguro - seguro/12*meses_usados)

# --- RESULTADO ESPERADO ---
# depreciación anual: 2000.0  mensual: 166.67
# año 1: depreciación acumulada 2000  valor en libros 10000
# año 2: depreciación acumulada 4000  valor en libros 8000
# año 3: depreciación acumulada 6000  valor en libros 6000
# año 4: depreciación acumulada 8000  valor en libros 4000
# año 5: depreciación acumulada 10000  valor en libros 2000
# seguro: gasto del periodo = 400.0  pendiente (activo diferido) = 800.0
