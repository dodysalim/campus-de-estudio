# Machine Learning Engineering (MLOps) · ME2 · Seguimiento de experimentos y registro de modelos
#
# EXPLICADO FÁCIL:
# Si no anotas qué ingredientes y tiempos usaste, nunca repetirás el mejor pastel.
# MLflow es tu libreta de cocina.
#
# FÓRMULAS / SINTAXIS:
#   MLflow
#   parámetros
#   métricas
#   artefactos
#   model registry
#   staging / producción

import json, time
registro = []
for lr in (0.01, 0.1):
    registro.append({"run": len(registro)+1, "params": {"lr": lr}, "metricas": {"auc": round(0.80 + lr, 3)}})
mejor = max(registro, key=lambda r: r["metricas"]["auc"])
print(json.dumps(mejor))

# --- RESULTADO ESPERADO ---
# {"run": 2, "params": {"lr": 0.1}, "metricas": {"auc": 0.9}}
