**JavaScript · JS5**

# JS5.6 · Arquitectura frontend y backend

### Explicado fácil
A medida que crece, una aplicación necesita planos: dónde va la lógica, dónde el estado y cómo se comunican las piezas.

### Desarrollo
**Frontend.** Componentes (React, Vue, Svelte); estado local vs global vs de servidor (TanStack Query); enrutamiento; renderizado en cliente, en servidor (**SSR**) y estático (**SSG**) con Next.js o Nuxt; accesibilidad (ARIA, teclado).

**Backend.** Capas (rutas $\to$ servicios $\to$ repositorios); API REST o GraphQL; validación en el borde; colas de tareas; caché (Redis); observabilidad (logs, métricas, trazas); Docker para despliegue.

**Criterio.** Documentar decisiones (ADR), elegir un monorepo si compartes código, y dejar que los requisitos, no la moda, decidan la tecnología.

#### 💬 Conversación de estudio: «JavaScript profesional»

**Arquitecta Mónica:** TypeScript añade tipos y atrapa errores antes de ejecutar. Node.js ejecuta JavaScript en el servidor.

**Dev Iván:** ¿Qué riesgos de seguridad debo cuidar?

**Mónica:** XSS, si insertas contenido sin escapar; CSRF, con tokens y cookies SameSite; CORS bien configurado; y dependencias actualizadas.

**Iván:** ¿Y las pruebas?

**Mónica:** Vitest o Jest para unidades, y Playwright para recorrer la aplicación como un usuario.

### Fórmulas y reglas

```javascript
componentes
SSR / SSG
TanStack Query
REST / GraphQL
Redis
Docker
ADR
monorepo
```


### Otro ejemplo

```
Arquitectura de ejemplo:
Navegador (React) → API (Node/Fastify)
   rutas → servicios → repositorios → PostgreSQL
   caché: Redis · colas: BullMQ · logs: pino
CI/CD: lint → tests → build → imagen Docker → despliegue
```

### Ejercicios
1. ¿Para qué sirve Redis como caché?
2. ¿Qué es un ADR?
3. ¿Qué ventaja da separar rutas, servicios y repositorios?

<details><summary>Ver respuestas</summary>

1. Para guardar resultados frecuentes en memoria
2. Un registro de una decisión de arquitectura
3. Cada capa tiene una responsabilidad y se prueba por separado

</details>

### Pregunta de práctica
¿Qué significa SSR?
- A) Script de servidor
- B) Estilos simples
- C) Renderizado en el servidor
- D) Servicio seguro

<details><summary>Ver respuesta</summary>

**C**. Server-Side Rendering.

</details>
