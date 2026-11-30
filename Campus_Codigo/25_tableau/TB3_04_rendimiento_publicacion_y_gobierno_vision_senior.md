**Tableau · TB3**

# TB3.4 · Rendimiento, publicación y gobierno (visión senior)

### Explicado fácil
Un tablero lento no se usa. Un senior lo diseña rápido, seguro y mantenible.

### Desarrollo
**Rendimiento:** usar extractos y agregarlos, filtrar en el origen, limitar las marcas, evitar demasiados filtros y hojas por dashboard, preferir cálculos numéricos a los de texto, cuidar los LOD y cálculos de tabla costosos. Diagnóstico: **Grabador de rendimiento**. **Gobierno:** orígenes de datos certificados, permisos por proyecto, **seguridad a nivel de fila**, programación de actualizaciones y, para analítica avanzada, integración con Python (**TabPy**).

#### 💬 Conversación de estudio: «Tableau senior»

**Analista Mateo:** Las expresiones LOD, como FIXED, calculan a un nivel distinto al de la vista, por ejemplo la venta total por cliente.

**Colega Julia:** ¿Y rankings?

**Mateo:** Con cálculos de tabla: rank, acumulados y porcentaje del total. Y antes de publicar reviso el rendimiento y la calidad de los datos.

### Fórmulas y reglas

```
extracto
grabador de rendimiento
seguridad por fila
orígenes certificados
TabPy
```


### Otro ejemplo

```
Lista de rendimiento:
• Extracto agregado en lugar de conexión en vivo grande
• ≤ 3–5 hojas pesadas por dashboard
• Filtros de contexto con propósito
• Campos numéricos y booleanos, no cadenas, en cálculos
• Probar con el Grabador de rendimiento
• Publicar origen de datos certificado y compartirlo
```

### Ejercicios
1. ¿Para qué sirve la seguridad a nivel de fila?
2. ¿Qué es un origen de datos certificado?
3. ¿Qué herramienta mide el rendimiento?

<details><summary>Ver respuestas</summary>

1. Para que cada usuario vea solo sus datos
2. Un origen aprobado y confiable para toda la organización
3. El Grabador de rendimiento

</details>

### Pregunta de práctica
Para acelerar un dashboard lento conviene…
- A) Usar solo texto
- B) Usar extractos y reducir marcas y filtros
- C) Quitar la seguridad
- D) Añadir más gráficos

<details><summary>Ver respuesta</summary>

**B**. Menos datos y menos complejidad.

</details>
