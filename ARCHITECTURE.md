# Arquitectura

El Campus es una aplicación web estática. Las páginas se sirven directamente desde la raíz del repositorio; no hay servidor de aplicación, compilador ni dependencias de Node en tiempo de ejecución.

## Mapa de componentes

```text
Página de curso (HTML + PAGE/DATA/FIG)
                 │
                 ▼
        course-runtime.js ─────► course.css
                 │
                 ▼
        campus-storage.js
                 │
                 ▼
   localStorage del navegador
```

| Componente | Responsabilidad |
|---|---|
| Páginas HTML | Contenido, datos del curso y estructura que el navegador muestra. |
| `course-runtime.js` | Navegación por bloques y temas, búsqueda, ejercicios, evaluaciones y progreso para 48 cursos. |
| `course.css` | Estilos responsivos comunes de las páginas de curso. |
| `campus-storage.js` | Interfaz JSON para leer, guardar y borrar datos del almacenamiento del navegador con manejo de errores. |
| `index.html` | Portada, enlaces a cursos, descargas y resumen de progreso. |
| `agenda.html`, `ingles.html`, `traductor.html` | Flujos especializados que usan el mismo adaptador de almacenamiento. |
| `Campus_Codigo/` | Material fuente educativo: notebooks, scripts y archivos por tema. No es el código fuente nativo de Android. |
| `android/` | APK compilada para instalar en Android. No incluye el proyecto nativo ni los scripts de compilación. |

## Contrato de una página de curso

Las páginas de curso conservan los datos como constantes JavaScript (`PAGE`, `DATA` y, cuando corresponde, `FIG`). El HTML carga `campus-storage.js` antes de cualquier código que lo use, declara los datos del curso y luego carga `course-runtime.js`. El motor usa el formato de datos de la página para crear la experiencia.

Para modificar la presentación compartida, cambia `course.css`. Para modificar el comportamiento compartido, cambia `course-runtime.js`. La corrección se refleja en todas las páginas que cargan esos recursos. Para editar contenido, cambia los datos del curso correspondiente y conserva el contrato existente.

La portada, la agenda, Inglés y el traductor tienen código propio porque sus interacciones no siguen el formato de lección común. Mantienen los archivos y rutas existentes para no romper enlaces guardados, descargas ni la publicación estática.

## Principios de diseño

SOLID se aplica aquí como guía para dividir responsabilidades; la aplicación no usa una jerarquía de clases orientada a objetos.

| Principio | Aplicación en este proyecto |
|---|---|
| Responsabilidad única | Los datos del curso, el motor compartido, los estilos y el guardado están separados. |
| Abierto para extensión | Se pueden añadir páginas de curso con datos nuevos y el motor común, sin duplicar todo el comportamiento. |
| Sustitución de Liskov | No hay jerarquías de clases ni subtipos en esta capa; el principio no aplica directamente. |
| Segregación de interfaces | Las pantallas usan una interfaz pequeña: `getJson`, `setJson` y `remove`. |
| Inversión de dependencias | Las pantallas dependen de `CampusStorage`; el acceso concreto a `window.localStorage` queda encapsulado en el adaptador. |

## Persistencia y privacidad

El progreso por curso se guarda bajo claves como `study_python`; el resumen general usa `study_summary`. Inglés y la agenda mantienen sus propias claves. El adaptador devuelve valores de reserva si el almacenamiento está bloqueado o el JSON no se puede leer; las pantallas también verifican que los datos tengan una forma utilizable.

| Método | Entrada | Resultado |
|---|---|---|
| `CampusStorage.getJson(key, fallback)` | Clave y valor de reserva | Devuelve el JSON guardado o el valor de reserva si la clave falta, el JSON está dañado o el navegador bloquea el acceso. |
| `CampusStorage.setJson(key, value)` | Clave y valor serializable | Devuelve `true` si se guardó; devuelve `false` si la serialización o el almacenamiento falla. |
| `CampusStorage.remove(key)` | Clave | Devuelve `true` si pudo borrar la clave; devuelve `false` si el navegador bloquea el acceso. |

Las páginas no necesitan capturar excepciones de almacenamiento. Si una pantalla necesita una validación de dominio adicional, debe hacerla antes de pasar el valor al adaptador.

El progreso vive en el navegador y no se transmite ni se sincroniza entre dispositivos. Borrar los datos del sitio o desinstalar la aplicación puede eliminarlo. No guardar secretos ni datos personales sensibles en `localStorage`.

El traductor depende de conexión y servicios externos. Revisa su implementación antes de introducir datos privados.

## Ejecutar y publicar

- Para desarrollo local, sirve la raíz con `python -m http.server 8000` y abre <http://localhost:8000>.
- Para GitHub Pages, conserva `index.html` en la raíz y usa la rama `main` con `/(root)` como origen.
- No se necesita `npm install` para ejecutar la web ni las pruebas rápidas.

## Calidad y límites conocidos

`tools/validate_site.py` verifica enlaces locales, recursos, estructura de las páginas, cursos y APK. `tests/campus-storage.test.cjs` prueba el adaptador sin paquetes externos. GitHub Actions ejecuta estas comprobaciones y valida la sintaxis Python de los cursos. Las pruebas de interacción completas de `tests/01_...` a `tests/06_...` requieren Playwright y Chromium.

El informe de `docs/INFORME_FINAL_CAMPUS.md` registra una revisión anterior y no representa por sí solo el estado actual de esta arquitectura. La carpeta `android/` contiene únicamente el APK; el código educativo de `Campus_Codigo/` no permite reconstruir esa aplicación.
