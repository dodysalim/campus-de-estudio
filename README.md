# Campus de Estudio

Plataforma educativa estática en español, con cursos interactivos, libros en PDF, ejercicios, herramientas de estudio, código fuente de 46 cursos y una aplicación Android.

## Accesos rápidos

- [Abrir el sitio desde el repositorio](index.html)
- [Descargar la APK para Android](android/Campus_de_Estudio_Android_v3.apk)
- [Explorar los 46 cursos fuente](Campus_Codigo/README.md)
- [Descargar el código de los cursos](Campus_Codigo.zip)
- [Leer la guía de arquitectura](ARCHITECTURE.md)
- [Consultar la documentación](docs/README.md)
- [Abrir el repositorio en GitHub](https://github.com/dodysalim/campus-de-estudio)

La URL de GitHub Pages, una vez activada la publicación, será `https://dodysalim.github.io/campus-de-estudio/`. Consulta [Publicar el sitio](#publicar-el-sitio-con-github-pages) para configurarla.

## Qué incluye

- Cursos de matemáticas, física, lenguaje, inglés, ciencia de datos, programación, análisis y oficios técnicos.
- Lecciones, ejercicios, cuestionarios, búsqueda dentro de los cursos, progreso local y simulacro de admisión.
- Agenda de estudio, traductor de voz y libros en PDF.
- Material de código fuente con notebooks, HTML, scripts y archivos por tema.
- APK Android v3.

## Estructura del repositorio

```text
index.html, *.html           Sitio, cursos y herramientas
course.css                   Estilos compartidos de los cursos
course-runtime.js            Motor común de los 48 cursos
campus-storage.js            Guardado local y seguro del progreso
Libro_*.pdf, audio/           Libros y recursos de audio
katex_fonts/                 Fuentes locales para fórmulas
Campus_Codigo/                Fuente editable de 46 cursos
Campus_Codigo.zip             ZIP de los cursos fuente
android/                      APK para Android
docs/                         Guías e informe histórico
tests/                        Pruebas automatizadas
tools/                        Validación estática
.github/workflows/            Comprobaciones automáticas en GitHub
```

`index.html` se mantiene en la raíz para que GitHub Pages pueda servir el sitio desde la raíz de `main`. Las páginas y los recursos conservan sus rutas relativas.

## Ejecutar el sitio en una computadora

No necesitas instalar dependencias para usar la web. Puedes abrir `index.html` en Chrome o Edge. Para probar micrófono, almacenamiento y navegación con un origen local, inicia un servidor desde la carpeta raíz del repositorio:

```bash
python -m http.server 8000
```

Abre <http://localhost:8000>. Detén el servidor con `Ctrl+C`.

La web no necesita un backend ni un proceso de compilación. Las fuentes de Google son opcionales; sin Internet se usan fuentes de reserva. El traductor y algunas funciones de voz sí requieren Internet y permisos del navegador.

## Instalar la aplicación Android

1. Descarga [Campus_de_Estudio_Android_v3.apk](android/Campus_de_Estudio_Android_v3.apk) en el dispositivo.
2. Abre el APK y sigue el instalador de Android. Si se solicita, habilita temporalmente la instalación desde esa fuente.
3. Concede permiso de micrófono solo si vas a usar las funciones de voz.

Android puede mostrar avisos distintos según la versión y el fabricante. La carpeta `android/` contiene el APK; este repositorio no incluye el proyecto Android nativo ni los archivos Gradle necesarios para reconstruirlo.

## Consultar y ejecutar el código fuente

El README de [`Campus_Codigo/`](Campus_Codigo/README.md) enumera las materias, los archivos y los requisitos. Los HTML de curso se pueden abrir en el navegador. Para notebooks, Python y ejemplos de análisis de datos, usa el entorno descrito allí y en cada curso. JavaScript, Go, C++, Java, R y otros ejemplos necesitan sus respectivos intérpretes o compiladores.

El código educativo de `Campus_Codigo/` es independiente del motor que ejecuta la web y no representa el código fuente nativo de la APK.

## Pruebas y calidad

Desde la raíz del repositorio:

```bash
npm test
python -m compileall -q Campus_Codigo
```

`npm test` ejecuta pruebas unitarias de almacenamiento y valida páginas, enlaces y recursos locales, estructura de los cursos e integridad de la APK. No es necesario ejecutar `npm install`: el proyecto no usa paquetes de Node para estas comprobaciones. La estructura del sitio y los archivos Python también se revisan en GitHub Actions.

Las pruebas de navegador más amplias requieren Playwright y Chromium. Consulta [`tests/README.md`](tests/README.md) para instalarlas y ejecutarlas.

## Publicar el sitio con GitHub Pages

1. Abre [Settings → Pages](https://github.com/dodysalim/campus-de-estudio/settings/pages) en el repositorio.
2. En **Build and deployment**, selecciona **Deploy from a branch**.
3. Selecciona la rama **main** y la carpeta **/(root)**; pulsa **Save**.
4. Espera a que GitHub publique el sitio. La URL aparece en esa misma pantalla.

La APK y los cursos fuente están en el repositorio y se pueden descargar aunque Pages no esté activado. `.nojekyll` permite publicar los recursos estáticos directamente.

## Descargas y límites de tamaño

El APK incluido pesa aproximadamente 82,3 MiB. GitHub acepta archivos de hasta 100 MiB en Git normal, aunque advierte sobre archivos mayores de 50 MiB; consulta [la política oficial de archivos grandes](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github). El ZIP combinado histórico (`Campus_de_Estudio_FINAL.zip`, unos 188 MB) no se almacena en el repositorio porque excede ese límite. Sus componentes están organizados por separado aquí; el ZIP más pequeño `Campus_Codigo.zip` sí está incluido.

## Progreso y privacidad

El progreso se guarda en `localStorage` del navegador, por curso y en este dispositivo. No hay cuenta de usuario, servidor de progreso ni sincronización entre dispositivos. Si borras los datos del sitio o desinstalas la app, puedes perder el progreso guardado. No almacenes contraseñas, tokens ni información sensible ahí.

El traductor puede enviar el texto introducido a servicios externos para traducirlo. No escribas datos sensibles en esa herramienta.

## Documentación y distribución

- [`ARCHITECTURE.md`](ARCHITECTURE.md): módulos, responsabilidades, almacenamiento y principios de diseño.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): cómo proponer cambios y añadir contenido.
- [`docs/README.md`](docs/README.md): índice de guías e informe histórico.
- [`tests/README.md`](tests/README.md): pruebas locales y requisitos.

No se incluye una licencia general. Antes de redistribuir PDFs, audios, fuentes u otros materiales, comprueba sus derechos y licencias.
