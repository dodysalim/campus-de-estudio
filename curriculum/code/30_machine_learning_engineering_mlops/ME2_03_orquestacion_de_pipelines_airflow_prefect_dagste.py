# Machine Learning Engineering (MLOps) · ME2 · Orquestación de pipelines: Airflow, Prefect, Dagster
#
# EXPLICADO FÁCIL:
# Como el director de una orquesta: indica quién toca, cuándo y en qué orden, y qué
# hacer si alguien falla.
#
# FÓRMULAS / SINTAXIS:
#   DAG
#   tareas
#   dependencias
#   reintentos
#   backfill
#   idempotencia
#   Airflow / Prefect / Dagster

# Esquema de un DAG (Airflow)
extraer >> validar >> transformar >> entrenar >> evaluar
evaluar >> [registrar_modelo, notificar]
# programación: @daily · reintentos: 3 · alerta si falla
