**Power BI · PB4**

# PB4.5 · Rendimiento y buenas prácticas del modelo

### Explicado fácil
Un informe lento cansa a cualquiera. Los motivos casi siempre son: tablas demasiado anchas, columnas que no se usan, medidas pesadas o demasiados visuales en una página.

### Desarrollo
**Importar** es el modo más rápido; **DirectQuery** da datos en vivo con más carga en la fuente; el **modo compuesto** combina ambos. Para reducir el modelo: eliminar columnas no usadas, evitar alta cardinalidad (hora con segundos, GUID), usar tipos numéricos y **agregaciones**.

Herramientas: Analizador de rendimiento, **DAX Studio** (tiempos de consultas), **Tabular Editor** (editar y automatizar el modelo). Proceso: medir → localizar el cuello de botella → corregir → medir otra vez.

#### 💬 Conversación de estudio: «Power BI avanzado»

**Analista Daniel:** Mi medida de ventas da un valor raro en la matriz.

**Mentora Lucía:** Revisa el contexto de filtro: cada celda filtra distinto. ¿Y las relaciones?

**Daniel:** Una a muchos, con dirección de filtro simple.

**Lucía:** Bien. Para comparar con el año anterior usa inteligencia de tiempo sobre una tabla de fechas completa. Y para rendimiento: esquema en estrella, menos columnas y Power Query con plegado de consultas.

### Fórmulas y reglas

```
importación
DirectQuery
agregaciones
Analizador de rendimiento
DAX Studio
Tabular Editor
cardinalidad
```


### Otro ejemplo

```
Lista de revisión de rendimiento:
☐ Quitar columnas y filas que no se usan
☐ Separar fecha y hora; evitar GUID en el modelo
☐ Estrella en lugar de una tabla gigante
☐ Medidas en lugar de columnas calculadas
☐ Medir con el Analizador de rendimiento y DAX Studio
☐ Máx. 8-10 visuales por página
```

### Ejercicios
1. ¿Qué herramienta mide el tiempo de cada visual?
2. ¿Qué es una columna de alta cardinalidad?
3. ¿Qué prefiere el rendimiento: medidas o columnas calculadas?

<details><summary>Ver respuestas</summary>

1. El Analizador de rendimiento
2. Una con muchísimos valores distintos
3. Medidas

</details>

### Pregunta de práctica
¿Qué modo de almacenamiento suele ser el más rápido?
- A) DirectQuery
- B) Dual
- C) Live
- D) Importación

<details><summary>Ver respuesta</summary>

**D**. Importación carga los datos en memoria comprimidos.

</details>
