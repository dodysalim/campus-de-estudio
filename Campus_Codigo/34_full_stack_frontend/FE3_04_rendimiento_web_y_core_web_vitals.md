**Full Stack: Frontend · FE3**

# FE3.4 · Rendimiento web y Core Web Vitals

### Explicado fácil
Una página lenta pierde visitantes: cada segundo extra baja las ventas. Se descarga menos, se ejecuta menos y no se bloquea al usuario.

### Desarrollo
**Core Web Vitals:** LCP (carga del contenido principal, $\le 2{,}5$ s), INP (respuesta a interacciones, $\le 200$ ms), CLS (estabilidad visual, $\le 0{,}1$). Técnicas: *code splitting* y carga diferida, imágenes modernas (WebP/AVIF) con tamaños correctos y `loading="lazy"`, reservar espacio para evitar saltos, caché y CDN, SSR/SSG según el caso. **Mide primero** con Lighthouse y datos reales de usuarios.

### Fórmulas y reglas

```
LCP ≤ 2,5 s
INP ≤ 200 ms
CLS ≤ 0,1
code splitting
lazy
CDN
SSR / SSG
Lighthouse
```


### Otro ejemplo

```
Lista de verificación de rendimiento:
☐ Imágenes en WebP/AVIF con width/height definidos (evita saltos)
☐ JS dividido por ruta; lo no crítico se carga diferido
☐ Fuentes con font-display: swap
☐ Cabeceras de caché + CDN
☐ Lighthouse ≥ 90 en móvil
```

### Ejercicios
1. ¿Qué es code splitting?
2. ¿Qué ayuda a evitar saltos de diseño?
3. ¿Con qué se mide?

<details><summary>Ver respuestas</summary>

1. Dividir el JS en partes que se cargan cuando se necesitan
2. Definir ancho y alto de imágenes
3. Lighthouse y DevTools

</details>

### Pregunta de práctica
¿Qué mide CLS?
- A) La estabilidad visual
- B) La velocidad de red
- C) La memoria
- D) El tamaño del archivo

<details><summary>Ver respuesta</summary>

**A**. Cuánto se mueven los elementos al cargar.

</details>
