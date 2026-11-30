# Arquitectura del Campus

El proyecto conserva una publicación estática: los archivos HTML se sirven directamente desde la raíz y no necesitan un proceso de compilación.

## Límites y responsabilidades

- Cada página de curso conserva su contenido y configuración (`PAGE`, `DATA` y `FIG`).
- `course-runtime.js` contiene el comportamiento compartido de navegación, búsqueda, lecciones, evaluaciones y progreso de los 48 cursos.
- `course.css` contiene la presentación común de esos cursos. Las páginas especializadas mantienen sus estilos propios cuando su experiencia es distinta.
- `campus-storage.js` es el adaptador único para leer y guardar JSON en el almacenamiento del navegador. Las pantallas consumen esa interfaz y no manejan directamente las excepciones de `localStorage`.
- `index.html` es la portada publicada; `agenda.html`, `ingles.html` y `traductor.html` mantienen sus flujos especializados.
- `Campus_Codigo/`, `android/` y `docs/` agrupan los cursos fuente, la APK y la documentación.

## Decisiones de diseño

- **Responsabilidad única:** el contenido, la presentación, el motor de cursos y la persistencia están en archivos separados.
- **Abierto para extensión:** los cursos comparten el motor y declaran materias y temas como datos; se pueden añadir cursos sin copiar su lógica de interfaz.
- **Inversión de dependencias:** las pantallas usan `CampusStorage` como interfaz y no dependen de los detalles de serialización o de los errores del navegador.
- **Sustitución y contratos:** el adaptador devuelve valores alternativos cuando el almacenamiento está vacío, bloqueado o contiene JSON inválido; las pantallas siguen funcionando sin guardar progreso.
- **Compatibilidad:** se preservan las rutas y los nombres de los HTML, libros, audio, fuentes y enlaces relativos para no romper la publicación ni los marcadores existentes.

## Datos del usuario

El progreso queda en `localStorage`, aislado por navegador y dispositivo. No se envía a un servidor ni se sincroniza entre dispositivos. No guardar contraseñas, tokens ni información sensible en este almacenamiento.

## Comprobaciones

`python tools/validate_site.py` revisa los enlaces y los recursos locales, el contrato de los archivos compartidos, la cantidad de cursos y la integridad de la APK. `node --test tests/campus-storage.test.cjs` prueba la capa de persistencia sin dependencias externas. GitHub Actions ejecuta además una comprobación de sintaxis de los archivos Python de los cursos.
