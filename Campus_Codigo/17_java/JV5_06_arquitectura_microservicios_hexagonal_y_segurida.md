**Java · JV5**

# JV5.6 · Arquitectura: microservicios, hexagonal y seguridad

### Explicado fácil
Un sistema grande se organiza como una ciudad: barrios independientes (servicios) con calles claras (APIs). La arquitectura hexagonal pone las reglas de negocio en el centro y deja la tecnología (base de datos, web) en los bordes, intercambiable.

### Desarrollo
**Monolito modular vs microservicios.** Los microservicios dan independencia de despliegue y escalado, pero añaden complejidad (red, consistencia, observabilidad); se justifican por el tamaño del equipo y del dominio, no por moda. **Arquitectura hexagonal** (puertos y adaptadores) y Clean Architecture aíslan el dominio.

**Comunicación:** REST, gRPC o mensajería (Kafka, RabbitMQ). **Resiliencia:** *timeouts*, reintentos, *circuit breaker*. **Seguridad:** OAuth2/JWT. **Observabilidad:** OpenTelemetry. **Despliegue:** Docker y Kubernetes.

#### 💬 Conversación de estudio: «Java en empresas»

**Arquitecta Sonia:** En un proyecto real aplicamos SOLID y código limpio, y patrones como Strategy o Factory cuando ayudan.

**Dev Rubén:** ¿Con qué construimos la API?

**Sonia:** Con Spring Boot: controladores, servicios y repositorios. Y probamos con JUnit 5 y Mockito.

**Rubén:** ¿Y el rendimiento?

**Sonia:** Hay que entender la JVM, el recolector de basura y medir antes de ajustar.

### Fórmulas y reglas

```java
monolito modular
microservicios
hexagonal
Kafka
circuit breaker
OAuth2
OpenTelemetry
Docker
Kubernetes
```


### Otro ejemplo

```
Preguntas de un diseño senior:
☐ ¿Qué problema de negocio resuelve y cómo se mide el éxito?
☐ ¿Monolito modular o microservicios? ¿Por qué?
☐ ¿Qué pasa si un servicio falla o responde lento?
☐ ¿Cómo se versiona la API y se migran los datos?
☐ ¿Cómo se autentica, autoriza y se protegen los datos?
☐ ¿Cómo se observa, se despliega y se revierte?
```

### Ejercicios
1. ¿Cuándo conviene un monolito modular?
2. ¿Qué es la arquitectura hexagonal?
3. ¿Qué herramienta estandariza trazas y métricas?

<details><summary>Ver respuestas</summary>

1. Cuando el equipo y el dominio aún no justifican la complejidad de microservicios
2. Aislar el dominio de la tecnología mediante puertos y adaptadores
3. OpenTelemetry

</details>

### Pregunta de práctica
¿Para qué sirve un circuit breaker?
- A) Para crear hilos
- B) Para cifrar datos
- C) Para evitar saturar a un servicio que está fallando
- D) Para compilar

<details><summary>Ver respuesta</summary>

**C**. Corta las llamadas a un servicio caído y le da tiempo a recuperarse.

</details>
