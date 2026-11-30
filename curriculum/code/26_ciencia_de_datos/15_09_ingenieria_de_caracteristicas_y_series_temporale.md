**Ciencia de Datos · 15**

# 15.9 · Ingeniería de características y series temporales

### Explicado fácil
Ingeniería de características es darle al modelo pistas útiles: de una fecha sacas el día de la semana y si es feriado. En series de tiempo, el pasado predice el futuro: las ventas de diciembre se parecen a las del diciembre anterior. Nunca uses datos del futuro para entrenar.

### Explicación completa
Crear variables útiles: extraer mes y día de la semana de una fecha, ratios (deuda/ingreso), agregados por cliente. Series temporales: datos ordenados en el tiempo con tendencia, estacionalidad y ruido; se pronostican con ARIMA, Prophet o modelos de ML con variables de rezago. Nunca mezcles el futuro en el entrenamiento: divide por fecha.

### Fórmulas y reglas

- Rezago: y(t−1), y(t−7)
- Media móvil


### Ejemplo

```
Para predecir ventas diarias, agrega: día de la semana, feriado sí/no, ventas de ayer y de hace 7 días.
```

### Pregunta de práctica
Al validar un modelo de series temporales, los datos se deben dividir:
- A) Al azar
- B) Por fecha: entrenar con el pasado y probar con el futuro
- C) Por orden alfabético
- D) No se dividen

<details><summary>Ver respuesta</summary>

**B**. Evita usar información futura.

</details>
