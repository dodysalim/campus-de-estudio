**Power BI · PB3**

# PB3.5 · Buenas prácticas y rendimiento

### Explicado fácil
Un informe lento frustra. Casi siempre se arregla con un buen modelo, pocas columnas y medidas simples, como un auto que corre mejor con el motor limpio y sin peso extra.

### Desarrollo
Rendimiento: esquema en estrella; **quitar** columnas y filas que no se usan; preferir **medidas** a columnas calculadas; tipos de datos adecuados; **reducir la cardinalidad** (evitar textos únicos largos, fechas con segundos); ocultar claves técnicas; limitar los visuales por página.

Herramientas: **Analizador de rendimiento** (Desktop), **DAX Studio** y **Tabular Editor**. Regla: primero mide, luego optimiza.

### Fórmulas y reglas

```
Esquema en estrella
quitar lo que no se usa
medidas > columnas calculadas
Analizador de rendimiento
DAX Studio
Tabular Editor
```


### Otro ejemplo

```
Lista de verificación antes de publicar:
☐ El modelo es una estrella con relaciones uno a varios
☐ Sin columnas innecesarias ni filas vacías
☐ Medidas en una tabla propia, con formato correcto
☐ Máximo 7 visuales por página
☐ Analizador de rendimiento revisado
☐ Probado en el celular y con RLS
```

### Ejercicios
1. ¿Por qué quitar columnas que no se usan?
2. ¿Qué es DAX Studio?
3. ¿Qué ventaja tiene una tabla de medidas?

<details><summary>Ver respuestas</summary>

1. Reduce el tamaño del modelo y mejora la velocidad
2. Una herramienta externa para analizar y optimizar consultas DAX
3. Organiza y facilita encontrar las medidas

</details>

### Pregunta de práctica
¿Qué herramienta de Desktop mide cuánto tarda cada visual?
- A) Analizador de rendimiento
- B) Power Query
- C) Informe de paginación
- D) Editor de temas

<details><summary>Ver respuesta</summary>

**A**. El Analizador de rendimiento muestra tiempos por visual.

</details>
