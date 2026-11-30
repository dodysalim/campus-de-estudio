# Python · PY4 · Type hints y dataclasses
#
# EXPLICADO FÁCIL:
# Los type hints son etiquetas que dicen qué tipo de dato espera cada función, como
# las etiquetas de los frascos de una cocina profesional: no cambian el contenido,
# pero evitan confusiones a todo el equipo. Una dataclass es una ficha de datos que
# Python rellena casi sola.
#
# FÓRMULAS / SINTAXIS:
#   def f(x: int) -> str
#   list[int]
#   dict[str, float]
#   X | None
#   @dataclass
#   field(default_factory=list)
#   mypy

from dataclasses import dataclass, field

@dataclass
class Producto:
    nombre: str
    precio: float
    etiquetas: list[str] = field(default_factory=list)

    def con_iva(self, tasa: float = 0.15) -> float:
        return round(self.precio * (1 + tasa), 2)

p = Producto("Laptop", 800, ["tech"])
print(p)
print(p.con_iva())
print(p == Producto("Laptop", 800, ["tech"]))

# --- RESULTADO ESPERADO ---
# Producto(nombre='Laptop', precio=800, etiquetas=['tech'])
# 920.0
# True
