# Libros y artes del Campus (edición 2)

- `build_books.py`: genera los libros PDF de cada curso a partir de `web/<clave>.html` (PAGE y FIG).
  Uso: `python3 tools/books/build_books.py --all` (o una o varias claves). Deja los PDF en `tools/books/out/`;
  cópialos a `web/assets/books/`. Requiere `pip install weasyprint` y las fuentes Red Hat Display, Text y Mono
  instaladas en el sistema. El libro de Inglés no se genera aquí: se conserva el actual.
- `book.css`: diseño de los libros (identidad DD, tamaño A4).
- `make_art.py`: dibuja las ilustraciones de los cursos (`web/assets/images/course-cards/`) y las variantes
  para la cabecera de cada curso. Después, `python3 tools/sync_course_artwork.py --build`.
