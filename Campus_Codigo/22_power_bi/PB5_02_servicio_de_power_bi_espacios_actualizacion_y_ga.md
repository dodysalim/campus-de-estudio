**Power BI · PB5**

# PB5.2 · Servicio de Power BI: espacios, actualización y gateways

### Explicado fácil
Desktop es donde construyes; el servicio en la nube es donde publicas, compartes y actualizas. Un gateway es el puente seguro entre la nube y tus datos locales.

### Desarrollo
En el Service: modelos semánticos, informes, paneles, **áreas de trabajo** (roles Administrador, Miembro, Colaborador, Lector) y **aplicaciones**. Actualización programada (hasta 8 veces al día en Pro, 48 en Premium) y **actualización incremental** para tablas grandes (solo recarga lo nuevo). El **gateway** conecta fuentes locales. Las canalizaciones de implementación (*pipelines*) separan Desarrollo, Prueba y Producción; con archivos `.pbip` y Git se versiona el proyecto.

### Fórmulas y reglas

```
espacio de trabajo
semantic model
gateway
actualización incremental
Pro / Premium
canalizaciones
.pbip + Git
```


### Otro ejemplo

```
Ciclo de vida recomendado:
1. Desarrollo en Desktop (.pbip en Git)
2. Publicar al espacio de Desarrollo
3. Canalización → Pruebas (validar con usuarios)
4. Canalización → Producción
5. Programar actualización y alertas
6. Publicar como Aplicación
```

### Ejercicios
1. ¿Qué es la actualización incremental?
2. ¿Qué ofrecen las canalizaciones de implementación?
3. ¿Qué formato permite versionar en Git?

<details><summary>Ver respuestas</summary>

1. Refrescar solo los datos nuevos o cambiados
2. Pasar contenido entre desarrollo, pruebas y producción
3. El proyecto .pbip

</details>

### Pregunta de práctica
¿Qué conecta el servicio en la nube con datos locales?
- A) Marcador
- B) Gateway
- C) Segmentador
- D) Dashboard

<details><summary>Ver respuesta</summary>

**B**. El gateway de datos local.

</details>
