# Python · PY4 · Pruebas automáticas con unittest y mocks
#
# EXPLICADO FÁCIL:
# Probar código es como ensayar una obra antes del estreno. Un mock es un actor
# suplente: finge ser la base de datos o internet para que puedas ensayar sin depender
# de ellos.
#
# FÓRMULAS / SINTAXIS:
#   unittest.TestCase
#   assertEqual
#   assertRaises
#   mock.patch
#   Arrange–Act–Assert
#   coverage

import unittest
from unittest.mock import Mock

def dividir(a, b):
    if b == 0:
        raise ValueError("divisor cero")
    return a / b

def total_con_envio(servicio, valor):
    return valor + servicio.costo_envio()

class Pruebas(unittest.TestCase):
    def test_dividir(self):
        self.assertEqual(dividir(10, 4), 2.5)
    def test_error(self):
        with self.assertRaises(ValueError):
            dividir(1, 0)
    def test_con_mock(self):
        falso = Mock()
        falso.costo_envio.return_value = 5
        self.assertEqual(total_con_envio(falso, 100), 105)

r = unittest.main(argv=["x"], exit=False, verbosity=0).result
print("Pruebas ejecutadas:", r.testsRun, "| fallos:", len(r.failures) + len(r.errors))

# --- RESULTADO ESPERADO ---
# Pruebas ejecutadas: 3 | fallos: 0
