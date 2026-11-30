**Ciencia de Datos · 14**

# 14.10 · Orquestación con Airflow

### Explicado fácil
Airflow es el director de orquesta: decide qué tarea va primero, espera a que termine, sigue con la siguiente y avisa si algo falla. Cada tarea es un músico que debe entrar en el momento justo.

### Explicación completa
Un orquestador programa y vigila pipelines con dependencias. En Airflow se define un DAG (grafo acíclico dirigido) de tareas: extraer → transformar → cargar → notificar. Si una falla, reintenta y alerta.


### Ejemplo

```
DAG diario a las 2:00: extraer_api >> limpiar >> cargar_warehouse >> enviar_reporte
```

### Pregunta de práctica
En Airflow, un flujo de tareas con dependencias se define como un:
- A) Notebook
- B) DAG
- C) Dashboard
- D) Commit

<details><summary>Ver respuesta</summary>

**B**. Directed Acyclic Graph.

</details>
