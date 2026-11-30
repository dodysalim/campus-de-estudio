# Contribuir al Campus

Gracias por ayudar a mantener el material. Este repositorio sirve una web estática desde su raíz y conserva enlaces relativos; los cambios deben funcionar desde `http://localhost` y desde GitHub Pages.

## Preparar el entorno

Para la web no se necesita `npm install` ni compilar archivos. Usa Python para servirla localmente:

```bash
python -m http.server 8000
```

Abre <http://localhost:8000>. Las comprobaciones rápidas requieren Node.js 20 o superior y Python 3.12 o superior.

## Flujo recomendado

1. Crea una rama para el cambio.
2. Mantén cada cambio acotado: contenido, comportamiento o documentación.
3. Ejecuta `npm test` y `python -m compileall -q Campus_Codigo`.
4. Para cambios de interacción, ejecuta también las pruebas de navegador indicadas en [`tests/README.md`](tests/README.md).
5. Actualiza el README o la guía correspondiente si cambian los pasos de uso, instalación o publicación.

GitHub Actions repite las comprobaciones rápidas al enviar cambios a `main` o abrir una solicitud de cambio.

## Cambiar el sitio

- La portada es `index.html`; los nombres de archivo y las rutas entre páginas forman parte de la publicación. Evita moverlos sin actualizar todos sus enlaces.
- Los 48 cursos usan `course-runtime.js`, `course.css` y `campus-storage.js`. Cambia ahí la lógica o el estilo común; no copies el bloque común a otra página.
- Cada página de curso declara sus datos (`PAGE`, `DATA` y, cuando aplica, `FIG`). Conserva el orden de carga: adaptador de almacenamiento, datos del curso y motor compartido.
- Agenda, Inglés y traductor tienen flujos propios; revisa sus rutas de almacenamiento y sus permisos cuando los modifiques.
- El progreso del usuario es local. No agregues secretos, tokens ni información sensible a `localStorage` ni al repositorio.

## Añadir un curso

1. Usa una página existente como referencia y respeta el contrato de datos que espera `course-runtime.js`.
2. Conserva las etiquetas de idioma, codificación, viewport y los recursos relativos.
3. Comprueba navegación, búsqueda, ejercicios, guardado de progreso y vista móvil.
4. Si también agregas la materia a `Campus_Codigo/`, crea su README de curso y actualiza el índice, el ZIP y el validador, que comprueba actualmente 46 carpetas.

No hay un generador de páginas en este repositorio: las páginas de curso y sus datos se mantienen como archivos estáticos.

## Cambiar los cursos fuente

Cada materia de [`Campus_Codigo/`](Campus_Codigo/README.md) tiene un README con su índice y archivos. Mantén las instrucciones específicas de herramientas y compiladores en esa guía. Los ejemplos educativos no reemplazan el código de la web ni el proyecto Android nativo.

## Convenciones

- Escribe documentación orientada a tareas, con comandos completos y rutas existentes.
- Mantén la interfaz y los mensajes en español, con nombres y comportamiento consistentes.
- Usa `CampusStorage` para persistir datos JSON del sitio; no añadas acceso directo a `localStorage` desde una página nueva.
- Mantén separados el contenido, la presentación, el comportamiento compartido y la persistencia.
- No agregues una licencia global a materiales cuyos derechos no estén confirmados.
