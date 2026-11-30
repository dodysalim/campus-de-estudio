# Python · PY3 · Pruebas y buenas prácticas
#
# EXPLICADO FÁCIL:
# Probar el código es como probar el freno de un auto antes de salir a la carretera.
# Una prueba automática te avisa de inmediato si algo que antes funcionaba se rompió
# al modificar otra parte.
#
# FÓRMULAS / SINTAXIS:
#   assert condición
#   def test_nombre():
#   pytest
#   PEP 8
#   funciones cortas

def es_par(n):
    return n % 2 == 0

def test_es_par():
    assert es_par(4) is True
    assert es_par(7) is False
    assert es_par(0) is True

test_es_par()
print("Todas las pruebas pasaron")

# --- RESULTADO ESPERADO ---
# Todas las pruebas pasaron
