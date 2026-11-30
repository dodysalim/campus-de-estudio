# Aplicación Android

## Archivo disponible

- [`Campus_de_Estudio_Android_v3.apk`](Campus_de_Estudio_Android_v3.apk): instalador compilado de la aplicación.

La APK puede descargarse desde GitHub o desde la sección de descargas del sitio, una vez que Pages esté publicado.

## Instalar

1. Descarga el APK en el dispositivo Android.
2. Ábrelo desde Descargas o desde el gestor de archivos.
3. Si Android lo solicita, autoriza la instalación desde la aplicación que abrió el archivo. El nombre y la ubicación del ajuste varían según la versión de Android y el fabricante.
4. Si usarás dictado o funciones de voz, concede el permiso de micrófono cuando la aplicación lo solicite.

Descarga la APK desde el repositorio oficial del proyecto. Android puede impedir una actualización si la firma no coincide con la aplicación ya instalada; desinstalar una app puede borrar sus datos locales.

## Alcance del repositorio

Este directorio contiene solo el APK. No incluye código Android nativo, proyecto Gradle, configuración de firma ni instrucciones para reconstruir el paquete. `Campus_Codigo/` contiene material educativo de cursos y no es el código fuente de esta aplicación.

La presencia de `AndroidManifest.xml` y la integridad ZIP del APK se comprueban con `python tools/validate_site.py`. Esas comprobaciones no equivalen a instalarla ni probarla en un dispositivo Android real.
