**Machine Learning Engineering (MLOps) · ME1**

# ME1.1 · De ML de laboratorio a ML en producción

### Explicado fácil
Hacer un buen platillo en casa es una cosa; servir 1 000 comidas iguales cada noche en un restaurante es otra. Eso es la ingeniería de ML.

### Desarrollo
Un modelo es **una parte pequeña** de un sistema de ML: datos → características → entrenamiento → validación → despliegue → monitoreo → reentrenamiento. Problemas típicos de pasar del laboratorio a producción: cuadernos desordenados, resultados no reproducibles, **desajuste entre entrenamiento y servicio** (*training-serving skew*), datos que cambian (**deriva**) y falta de monitoreo. **MLOps** aplica prácticas de ingeniería (versionado, pruebas, automatización) para que el sistema sea confiable y repetible.

### Fórmulas y reglas

```
datos → entrenamiento → validación → despliegue → monitoreo → reentrenamiento
MLOps
skew
deriva
```


### Otro ejemplo

```
Ciclo de vida de un modelo en producción:
1. Recolectar y validar datos
2. Crear y almacenar características
3. Entrenar y registrar experimentos
4. Validar (métricas + pruebas)
5. Empaquetar y desplegar (API / lote / streaming)
6. Monitorear (calidad, deriva, latencia, costo)
7. Reentrenar cuando haga falta
```

### Ejercicios
1. ¿Qué es MLOps?
2. ¿Qué es la deriva de datos?
3. ¿Qué parte es el modelo dentro del sistema?

<details><summary>Ver respuestas</summary>

1. Aplicar prácticas de DevOps al ciclo de vida de ML
2. Cambio de las distribuciones con el tiempo
3. Una parte pequeña

</details>

### Pregunta de práctica
¿Qué es el training-serving skew?
- A) Un error de GPU
- B) Un tipo de modelo
- C) Un gráfico
- D) Diferencias entre cómo se preparan los datos al entrenar y al servir

<details><summary>Ver respuesta</summary>

**D**. Produce predicciones distintas en producción.

</details>
