# Full Stack: Backend · BE3 · Pruebas de backend y calidad
#
# EXPLICADO FÁCIL:
# Las pruebas son la red de seguridad: te dejan cambiar el código sin miedo a romper
# lo que ya funcionaba.
#
# FÓRMULAS / SINTAXIS:
#   pirámide de pruebas
#   pytest / Jest
#   Testcontainers
#   mocks
#   contratos
#   carga (k6)
#   CI

def test_crear_pedido_rechaza_total_negativo(cliente_api):
    r = cliente_api.post('/pedidos', json={'total': -5})
    assert r.status_code == 422

def test_crear_pedido_guarda_y_devuelve_id(cliente_api, bd):
    r = cliente_api.post('/pedidos', json={'total': 25})
    assert r.status_code == 201
    assert bd.contar('pedidos') == 1
