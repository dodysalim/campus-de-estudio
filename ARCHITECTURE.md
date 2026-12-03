# Arquitectura

Campus de Estudio es una aplicación web estática. No necesita un servidor de aplicación, un paso de compilación ni dependencias de Node para funcionar. El repositorio también contiene un flujo separado para resumir la estructura de sus cursos.

## Mapa del sistema

```text
web/*.html
  -> cursos y herramientas de estudio
  -> runtime compartido y adaptador de almacenamiento
  -> localStorage del navegador

metadata PAGE de los cursos
  -> src/campus_analytics/catalog.py
  -> data/processed/course_catalog.csv y .json
  -> notebook y reportes descriptivos

curriculum/code/ -> material educativo editable
android/          -> APK compilada, sin proyecto Android nativo
```

## Aplicación web

| Componente | Responsabilidad |
|---|---|
| `web/*.html` | Portada, herramientas y 48 páginas de curso con su contenido. Las páginas permanecen juntas para conservar sus rutas relativas. |
| `web/assets/js/course-runtime.js` | Navegación por bloques y temas, búsqueda, ejercicios y conexión con el progreso de los cursos. |
| `web/assets/js/campus-storage.js` | Lectura, escritura y borrado de valores JSON en el almacenamiento del navegador; maneja errores y almacenamiento no disponible. |
| `web/assets/css/course.css` | Estilos compartidos y responsivos de las páginas de curso. |
| `web/assets/fonts/katex_fonts/` | Fuentes locales para las expresiones matemáticas. |
| `index.html` | Redirección desde la raíz del repositorio hacia `web/` para GitHub Pages. |

Cada curso declara sus datos en constantes JavaScript, normalmente `PAGE` y, en algunas páginas, `DATA` o `FIG`. El adaptador de almacenamiento se carga antes del código que lo usa; el runtime se carga después de los datos del curso. Así, el contenido queda separado de la lógica común y el acceso a `localStorage` se mantiene detrás de una interfaz pequeña.

La portada, agenda, inglés y traductor tienen interacciones específicas. Conservan sus propios flujos y pueden reutilizar el adaptador cuando guardan datos.

## Responsabilidades y SOLID

SOLID sirve como guía para separar responsabilidades; la web no usa una jerarquía de clases orientada a objetos.

- **Responsabilidad única:** contenido, runtime, estilos, almacenamiento y generación del catálogo tienen funciones distintas.
- **Abierto para extensión:** se puede agregar una página de curso que use el contrato de datos compartido sin copiar el runtime.
- **Sustitución de Liskov:** no hay subtipos en esta capa; las páginas siguen el contrato de datos que consume el runtime.
- **Segregación de interfaces:** `CampusStorage` expone operaciones pequeñas para obtener, guardar y borrar JSON.
- **Inversión de dependencias:** el runtime usa el adaptador, no accede directamente a `window.localStorage`.

El progreso se almacena localmente en el navegador y no se sincroniza entre dispositivos. No se deben guardar secretos ni datos personales sensibles en `localStorage`.

## Flujo de análisis curricular

`src/campus_analytics/catalog.py` lee el objeto `PAGE` de las páginas de curso y produce una fila por curso. Resume identificadores, procedencia, bloques, temas, preguntas, ejercicios e indicadores declarados. No copia el texto de las lecciones ni las respuestas.

El generador usa la biblioteca estándar de Python, ordena los registros de forma determinista y ofrece `--build` para generar los archivos y `--check` para detectar si los archivos comprometidos están desactualizados. El notebook usa las dependencias opcionales pandas y matplotlib. Los conteos describen la estructura publicada; no son mediciones de estudiantes, aprendizaje ni calidad pedagógica. Consulta `data/README.md` para el diccionario y las limitaciones.

## Desarrollo y publicación

Desde la raíz, inicia `python -m http.server 8000` y abre <http://localhost:8000/web/>. La página `index.html` de la raíz redirige a la aplicación. GitHub Pages puede servirla desde la raíz de `main` sin cambiar esa configuración.

`curriculum/code/` contiene ejemplos educativos independientes del runtime web. `android/` solo contiene la APK; este repositorio no tiene el proyecto Gradle ni el código nativo necesario para reconstruirla.


## Patrones de diseño en el código

La aplicación mantiene una arquitectura sencilla porque se publica como archivos estáticos:

- **Adapter:** `web/assets/js/campus-storage.js` convierte el almacenamiento del navegador en una interfaz segura con `getJson`, `setJson` y `remove`. El resto de la aplicación no repite la serialización JSON ni el manejo de excepciones.
- **Factory:** `createJsonStorage(storage)` recibe una dependencia de almacenamiento y construye el adaptador JSON. La creación queda separada del uso y puede recibir otra implementación del mismo contrato.
- **Configuración por datos:** cada curso declara el contenido en `PAGE` y `DATA`; el runtime compartido genera las vistas de temas y ejercicios con esos datos. Para extender el catálogo se agrega contenido de curso y se reutiliza el runtime.
- **Recursos locales:** cada portada de curso declara una ilustración SVG guardada en `web/assets/images/courses/`; no depende de servicios externos de imágenes.

Estos patrones complementan SOLID: separar almacenamiento y contenido apoya responsabilidad única; el adaptador limita las dependencias; y el runtime usa la interfaz de persistencia en lugar de acceder a `window.localStorage` directamente.
