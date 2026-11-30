# Campus de Estudio

Proyecto educativo completo: sitio web estático, cursos con código fuente, instalador Android y documentación.

## Accesos rápidos

- **Web:** abre [`index.html`](index.html) o visita [el repositorio](https://github.com/dodysalim/campus-de-estudio).
- **APK Android:** [descargar Campus de Estudio v3](android/Campus_de_Estudio_Android_v3.apk).
- **Código fuente de los cursos:** [ver los 46 cursos](Campus_Codigo/README.md) o descargar [`Campus_Codigo.zip`](Campus_Codigo.zip).
- **Documentación del proyecto:** [instrucciones originales](docs/LEEME.txt) e [informe](docs/INFORME_FINAL_CAMPUS.md).

## Estructura

```text
index.html                  Inicio y entrada al sitio publicado con Pages
*.html                      Cursos, agenda, simulacro y traductor
Libro_*.pdf                 Libros de apoyo
audio/                      Recursos de audio
katex_fonts/                Fuentes para fórmulas matemáticas
course.css                  Estilos compartidos de los cursos
course-runtime.js           Motor compartido de lecciones y evaluaciones
campus-storage.js           Interfaz segura para progreso local
Campus_Codigo/              Fuente editable de los cursos (46 materias)
android/                    Instalador APK para Android
docs/                       Instrucciones e informe del proyecto
tests/                      Pruebas de navegador y validación de cursos
tools/                      Validadores del proyecto
```

## Ejecutar la web

La web no necesita compilación ni instalación de dependencias. Abre `index.html` en un navegador moderno. Para probarla mediante un servidor local, ejecuta desde esta carpeta:

```bash
python -m http.server 8000
```

Después visita <http://localhost:8000>. Se recomienda un servidor local para probar funciones de voz y permisos del navegador. El traductor necesita Internet y permiso de micrófono. El progreso de estudio se guarda en el almacenamiento local del navegador.

## Instalar la aplicación Android

Descarga el APK desde [`android/Campus_de_Estudio_Android_v3.apk`](android/Campus_de_Estudio_Android_v3.apk), ábrelo en el dispositivo y confirma la instalación. Android puede pedir autorización para instalar aplicaciones descargadas fuera de Play Store. La app solicita permiso de micrófono para las funciones de voz.

## Publicar la web con GitHub Pages

1. Abre **Settings → Pages** en este repositorio.
2. En **Build and deployment**, selecciona **Deploy from a branch**.
3. Elige la rama **main** y la carpeta **/(root)**, y guarda.
4. GitHub mostrará la URL del sitio en esa pantalla cuando termine el despliegue.

`.nojekyll` está incluido para que Pages publique los recursos estáticos directamente. El sitio necesita conservar la estructura y los nombres de archivo de esta carpeta.

## Pruebas

La arquitectura y sus límites están documentados en [`ARCHITECTURE.md`](ARCHITECTURE.md). Ejecuta `npm test` para validar los enlaces y recursos locales, revisar la APK y correr las pruebas de la capa de almacenamiento. `python -m compileall -q Campus_Codigo` verifica la sintaxis de los scripts fuente. Las pruebas de navegador más detalladas están en [`tests/`](tests/README.md) y requieren Playwright y Chromium.

## Código fuente

El directorio [`Campus_Codigo/`](Campus_Codigo/README.md) conserva los 46 cursos editables con notebooks, ejemplos y materiales por tema. Consulta su README para las herramientas y dependencias opcionales de cada curso.

## Límites y distribución

El ZIP monolítico de distribución no se incluye porque supera el límite de 100 MB por archivo de GitHub; su contenido está organizado en los directorios del repositorio y el ZIP de cursos más pequeño permanece disponible.

El proyecto contiene materiales educativos en PDF y archivos de terceros. Revisa los derechos de cada recurso antes de redistribuirlo. No se ha agregado una licencia general porque no se proporcionó una autorización para relicenciar todos los materiales.
