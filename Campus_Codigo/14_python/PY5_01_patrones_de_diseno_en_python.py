# Python · PY5 · Patrones de diseño en Python
#
# EXPLICADO FÁCIL:
# Los patrones son recetas probadas para problemas que se repiten, como los planos
# tipo de una escalera. Un senior no los usa por moda sino porque reconoce el
# problema.
#
# FÓRMULAS / SINTAXIS:
#   Strategy
#   Factory
#   Observer
#   Decorator
#   Adapter
#   SOLID
#   composición sobre herencia
#   duck typing

from typing import Callable

descuentos: dict[str, Callable[[float], float]] = {
    "ninguno": lambda p: p,
    "estudiante": lambda p: p * 0.9,
    "black_friday": lambda p: p * 0.7,
}

def precio_final(precio: float, estrategia: str) -> float:
    return round(descuentos[estrategia](precio), 2)

class Notificador:
    def __init__(self):
        self._suscriptores = []
    def suscribir(self, fn):
        self._suscriptores.append(fn)
    def emitir(self, evento):
        for fn in self._suscriptores:
            fn(evento)

n = Notificador()
n.suscribir(lambda e: print("Correo:", e))
n.suscribir(lambda e: print("Registro:", e))
n.emitir("pedido creado")
print(precio_final(100, "estudiante"))

# --- RESULTADO ESPERADO ---
# Correo: pedido creado
# Registro: pedido creado
# 90.0
