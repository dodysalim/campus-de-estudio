# Python · PY5 · Empaquetado, logging y configuración
#
# EXPLICADO FÁCIL:
# Un proyecto profesional no es un archivo suelto: es una carpeta ordenada con
# dependencias declaradas, registros de lo que pasa y configuración separada del
# código, para que funcione igual en tu computadora y en el servidor.
#
# FÓRMULAS / SINTAXIS:
#   pyproject.toml
#   venv / uv / poetry
#   logging.getLogger(__name__)
#   os.environ
#   ruff
#   black
#   pre-commit

import logging, os

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")
log = logging.getLogger("tienda")

modo = os.environ.get("MODO", "desarrollo")
log.info("Iniciando en modo %s", modo)
try:
    1 / 0
except ZeroDivisionError:
    log.error("Error de cálculo", exc_info=False)
log.debug("Este mensaje no se muestra con nivel INFO")
