# Campus de Estudio

Plataforma educativa estática en español que reúne cursos, ejercicios, libros y herramientas de estudio en una sola página. La página de inicio es `index.html` y enlaza los cursos y recursos incluidos en esta carpeta.

## Contenido

- Cursos de matemáticas, física, lenguaje, inglés y ciencia de datos.
- Lecciones de programación y tecnología.
- Libros de apoyo en PDF.
- Agenda, simulacro de admisión y traductor de voz.
- Archivos de audio y fuentes KaTeX usados por el material.

## Abrir en tu computadora

Puedes abrir `index.html` directamente en un navegador moderno. Para una experiencia más consistente, sirve esta carpeta con un servidor web local. Por ejemplo, con Python instalado:

```bash
python -m http.server 8000
```

Luego visita <http://localhost:8000>.

## Publicar con GitHub Pages

1. Sube el contenido de esta carpeta a la rama principal de un repositorio de GitHub.
2. En el repositorio, abre **Settings → Pages**.
3. En **Build and deployment**, selecciona **Deploy from a branch**, la rama principal y la carpeta **/(root)**.
4. Guarda los cambios y espera a que GitHub Pages termine la publicación. La URL aparecerá en esa misma sección.

El archivo `.nojekyll` permite que GitHub Pages sirva correctamente los recursos estáticos, incluidos los archivos que empiezan con guion bajo.

## Notas

- No requiere instalación de dependencias ni proceso de compilación: es un sitio estático.
- El progreso de estudio se guarda en el almacenamiento local del navegador y no se sincroniza automáticamente entre dispositivos.
- El traductor de voz requiere conexión a Internet y permisos de micrófono; su disponibilidad depende del navegador.
- Conserva las rutas y nombres de los archivos al publicar: las páginas enlazan entre sí mediante rutas relativas.
- No se incluye una licencia de reutilización. Antes de redistribuir los materiales, verifica los derechos de los textos, imágenes, audios y libros incluidos.
