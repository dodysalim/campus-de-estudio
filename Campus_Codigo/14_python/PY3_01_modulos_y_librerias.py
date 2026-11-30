# Python · PY3 · Módulos y librerías
#
# EXPLICADO FÁCIL:
# Una librería es una caja de herramientas que alguien más ya armó. En lugar de
# fabricar un martillo, lo importas. Python trae miles listos y puedes instalar más
# con pip.
#
# FÓRMULAS / SINTAXIS:
#   import math
#   from math import sqrt
#   import pandas as pd
#   pip install paquete
#   python -m venv .venv

import math
from datetime import date
import json
print(math.sqrt(49), math.pi)
print(date(2026, 10, 19).strftime("%d/%m/%Y"))
datos = {"a": 1, "b": [2, 3]}
texto = json.dumps(datos)
print(texto)
print(json.loads(texto)["b"])

# --- RESULTADO ESPERADO ---
# 7.0 3.141592653589793
# 19/10/2026
# {"a": 1, "b": [2, 3]}
# [2, 3]
