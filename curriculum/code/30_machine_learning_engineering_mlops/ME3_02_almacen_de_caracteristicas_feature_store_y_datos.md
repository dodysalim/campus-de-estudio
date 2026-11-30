**Machine Learning Engineering (MLOps) · ME3**

# ME3.2 · Almacén de características (feature store) y datos en tiempo real

### Explicado fácil
Una despensa compartida: todos los equipos usan los mismos ingredientes ya preparados, y la cocina de pruebas y la de producción usan exactamente los mismos.

### Desarrollo
Un **feature store** centraliza la definición, el cálculo y el servicio de características, con una tienda *offline* (historial para entrenar) y una *online* (baja latencia). Evita duplicar lógica y el *skew* entre entrenamiento y servicio, y garantiza consultas **point-in-time** (usar solo lo que se sabía en esa fecha, evitando fuga). Herramienta común: Feast. Para datos en tiempo real se usan colas como Kafka.

### Fórmulas y reglas

```
offline / online store
point-in-time
Feast
Kafka
reutilización
```


### Otro ejemplo

```
Consulta punto-en-el-tiempo (idea):
Para cada evento con fecha t, unir solo las características calculadas con datos ≤ t.
Si se usa información posterior a t → fuga del futuro.

Offline: millones de filas para entrenar
Online: lectura en < 10 ms para servir
```

### Ejercicios
1. ¿Qué es el almacén online?
2. ¿Qué herramienta de código abierto es popular?
3. ¿Qué ventaja da centralizar?

<details><summary>Ver respuestas</summary>

1. El que sirve características con baja latencia
2. Feast
3. Reutilización y consistencia

</details>

### Pregunta de práctica
¿Qué problema evita una consulta point-in-time?
- A) Fuga de información del futuro
- B) Falta de memoria
- C) Lentitud de red
- D) Errores de sintaxis

<details><summary>Ver respuesta</summary>

**A**. Solo usa datos disponibles en ese momento.

</details>
