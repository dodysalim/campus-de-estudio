**Full Stack: Frontend · FE3**

# FE3.6 · Seguridad del frontend y arquitectura senior

### Explicado fácil
El navegador es territorio hostil: cualquiera puede ver y modificar tu código. La seguridad real vive en el servidor, pero el frontend no debe abrir puertas.

### Desarrollo
**XSS:** escapa, usa `textContent`, sanea HTML (DOMPurify) y configura **Content-Security-Policy**. **CSRF:** cookies `SameSite` y tokens. Prefiere cookies `HttpOnly` a `localStorage` para tokens. Dependencias: `npm audit` y versiones fijadas. **Arquitectura senior:** monorepo, librería de componentes y sistema de diseño, internacionalización (i18n), *feature flags*, y decisiones documentadas en **ADR**.

#### 💬 Conversación de estudio: «Frameworks y calidad»

**Arquitecta Silvia:** En React la interfaz se arma con componentes que reciben props y guardan estado.

**Desarrollador Nicolás:** ¿Y cuando el estado crece?

**Silvia:** Usamos gestión de estado, rutas y una librería para datos del servidor con caché. TypeScript agrega tipos y atrapa errores antes de ejecutar.

**Nicolás:** ¿Cómo sabemos que la página es rápida?

**Silvia:** Medimos los Core Web Vitals, como LCP e INP. Y probamos con pruebas unitarias y de extremo a extremo, y cuidamos la seguridad, por ejemplo escapando contenido para evitar XSS.

### Fórmulas y reglas

```
XSS
CSP
SameSite
HttpOnly
DOMPurify
sistema de diseño
i18n
feature flags
ADR
```


### Otro ejemplo

```
Checklist de seguridad del frontend:
☐ Sin innerHTML con datos de usuario
☐ CSP restrictiva activada
☐ Tokens en cookies HttpOnly + SameSite
☐ Sin secretos en el código ni en el bundle
☐ npm audit sin vulnerabilidades altas
☐ Errores sin detalles internos
```

### Ejercicios
1. ¿Qué es un sistema de diseño?
2. ¿Qué hace CSP?
3. ¿Qué son los feature flags?

<details><summary>Ver respuestas</summary>

1. Componentes y reglas compartidas de interfaz
2. Limita desde dónde se puede cargar y ejecutar contenido
3. Interruptores para activar funciones gradualmente

</details>

### Pregunta de práctica
¿Dónde conviene guardar un token de sesión?
- A) Variable global
- B) Cookie HttpOnly
- C) Comentario HTML
- D) localStorage

<details><summary>Ver respuesta</summary>

**B**. JavaScript no puede leerla.

</details>
