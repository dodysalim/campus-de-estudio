**Ciencia de Datos · 13**

# 13.15 · Segmentación, cohortes, embudos y retención

### Explicado fácil
Segmentar es agrupar clientes parecidos, como ordenar frutas por tipo. Un embudo muestra cuántos pasan cada etapa: de 100 que entran a la tienda, 30 toman algo y 10 compran. Las cohortes siguen a grupos que empezaron juntos para ver cuántos siguen meses después.

### Explicación completa
Segmentación: agrupar clientes parecidos (RFM: recencia, frecuencia, monto). Cohortes: seguir a grupos que empezaron en el mismo período. Embudo: cuántos pasan de cada etapa a la siguiente (visita → carrito → compra). Retención: porcentaje que sigue activo con el tiempo.

### Fórmulas y reglas

$$\displaystyle \text{Tasa de paso } = \text{usuarios etapa } n + 1 / \text{usuarios etapa } n$$


### Ejemplo

```
Embudo: 10 000 visitas → 2000 carrito → 500 compras. Paso carrito→compra: 25%.
```

### Pregunta de práctica
En un embudo con 800 usuarios en el carrito y 200 compras, la conversión de esa etapa es:
- A) 4%
- B) 25%
- C) 40%
- D) 75%

<details><summary>Ver respuesta</summary>

**B**. 200/800 = 25%.

</details>
