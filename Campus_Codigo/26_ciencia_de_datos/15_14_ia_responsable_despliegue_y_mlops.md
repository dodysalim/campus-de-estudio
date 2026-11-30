**Ciencia de Datos · 15**

# 15.14 · IA responsable, despliegue y MLOps

### Explicado fácil
Una IA responsable es justa (no discrimina), explicable (se entiende por qué decide) y supervisada por personas. Desplegar es ponerla a trabajar en el mundo real; MLOps es cuidarla después: vigilar que siga funcionando bien y reentrenarla cuando el mundo cambia.

### Explicación completa
IA responsable: detectar sesgos (que el modelo no discrimine), explicabilidad (SHAP, LIME), privacidad y supervisión humana. Despliegue: exponer el modelo con una API (FastAPI) en un contenedor. MLOps: versionar datos y modelos, registrar experimentos (MLflow), monitorear en producción y reentrenar cuando hay deriva (los datos del mundo real cambian).


### Ejemplo

```
Un modelo de crédito entrenado antes de una crisis económica puede degradarse: se detecta la deriva y se reentrena.
```

### Pregunta de práctica
Cuando la distribución de los datos en producción cambia respecto al entrenamiento, ocurre:
- A) Sobreajuste
- B) Deriva de datos (data drift)
- C) Normalización
- D) Indexación

<details><summary>Ver respuesta</summary>

**B**. Data drift.

</details>
