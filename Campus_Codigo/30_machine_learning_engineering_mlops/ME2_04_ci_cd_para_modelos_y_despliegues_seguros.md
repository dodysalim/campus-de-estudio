**Machine Learning Engineering (MLOps) · ME2**

# ME2.4 · CI/CD para modelos y despliegues seguros

### Explicado fácil
Antes de poner un modelo nuevo al público, lo pruebas con unos pocos clientes y, si algo sale mal, vuelves rápido al anterior.

### Desarrollo
**CI:** pruebas, linters y validaciones en cada cambio. **CD:** construir imagen, registrar modelo, desplegar y verificar. Estrategias seguras:

| Estrategia | Idea |
|---|---|
| **Sombra** (*shadow*) | El modelo nuevo predice pero no decide |
| **Canary** | Un pequeño % del tráfico |
| **A/B** | Comparar con métricas de negocio |
| **Azul/verde** | Dos entornos y cambio instantáneo |

Define **criterios de promoción** antes (por ejemplo, F1 ≥ el modelo actual y latencia p95 < 200 ms) y ten siempre un *rollback* rápido.

#### 💬 Conversación de estudio: «Seguir y desplegar»

**Ingeniera Rosa:** Cada experimento se registra con sus parámetros, métricas y versión de datos.

**Dev Esteban:** ¿Y cuando el modelo está listo?

**Rosa:** Se guarda en un registro de modelos y se sirve como API. El entrenamiento se orquesta con Airflow, Prefect o Dagster, y se despliega con CI/CD y un despliegue gradual con vuelta atrás.

### Fórmulas y reglas

```
CI / CD
shadow
canary
A/B
azul/verde
rollback
criterios de promoción
```


### Otro ejemplo

```
Pipeline CI/CD de un modelo:
1. Commit → pruebas + lint
2. Entrenar con datos recientes
3. Comparar con el modelo en producción
4. Si mejora: registrar y desplegar en modo sombra
5. Canary 5 % → 25 % → 100 %
6. Monitoreo y rollback automático
```

### Ejercicios
1. ¿Qué es canary?
2. ¿Qué es rollback?
3. ¿Qué se verifica antes de promover?

<details><summary>Ver respuestas</summary>

1. Enviar un pequeño porcentaje de tráfico al modelo nuevo
2. Volver a la versión anterior
3. Rendimiento, sesgo, latencia y costo

</details>

### Pregunta de práctica
¿Qué es un despliegue en sombra?
- A) Una prueba unitaria
- B) Un despliegue nocturno
- C) El modelo nuevo predice sin influir en las decisiones
- D) Un respaldo

<details><summary>Ver respuesta</summary>

**C**. Permite comparar sin riesgo.

</details>
