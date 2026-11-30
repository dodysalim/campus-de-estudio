# Informe histórico de revisión — Campus_de_Estudio_v2

> **Vigencia:** este informe registra una revisión realizada el 24 de octubre de 2026 y una actualización v8 del 26 de octubre. Describe esa versión anterior, sus rutas locales y sus resultados de prueba; no es una guía de uso ni un informe completo de la arquitectura reorganizada después. Para la documentación vigente, comienza en [`docs/README.md`](README.md) y el [README del proyecto](../README.md).

Fecha de la revisión: 24-oct-2026. Carpeta: `C:\Users\DODY DUEÑAS\Documents\Campus_de_Estudio_v2`.

**Leyenda:** ✅ probado y correcto · 🔧 corregido (y vuelto a probar) · ⚠️ corregido pero no probado · ⏳ pendiente · ❌ no se pudo probar.

**Cómo se probó.** Con un navegador Chromium automatizado (Playwright) abriendo los HTML por `file://`, igual que con doble clic en Windows. No se probó en Chrome/Edge de Windows ni en un celular real (ver sección 7).

---

## 0. Estado de partida

- No encontré informes escritos de Codex en la carpeta. Solo había dos carpetas de respaldo: `_backup_Campus_de_Estudio_v2_20261024_200310` y `_backup_Campus_de_Estudio_v2_20261024_201958`.
- Comparé la carpeta con el paquete original que entregué (`COMPLETO.zip`). Codex había modificado 14 archivos de código (cursos C, Java, Google Sheets y Frontend; cuaderno, `.py` y `.html` de cada uno), el `README` del curso de C, un archivo `.js`, renombró un `.cpp` a `.cmake`, añadió los 43 PDF y un ZIP a la edición Web, y editó los dos `index.html`.
- Revisé el contenido de esos cambios de Codex (diff): son razonables. Los fragmentos que no son ejecutables (CMake, JSX, Apps Script, diagnóstico de Java) ahora se muestran como texto en lugar de ejecutarse. Los acepté sin cambios. **No ejecuté esos cuadernos de nuevo** (⚠️).

## 1. Funciones probadas

Todas sobre la edición Web ya corregida (la PC quedó idéntica, ver sección 4).

| Prueba | Resultado |
|---|---|
| Página principal: carga, 46 tarjetas de curso, cada enlace de curso apunta a un archivo existente | ✅ (tras corregir el error de la sección 2.2) |
| Los 43 cursos/páginas de estudio se abren sin errores de JavaScript | ✅ 43 de 43 |
| Navegación página de curso → bloque → tema, para **todos los temas** (1175 temas) | ✅ ninguno vacío |
| Lección interactiva de **todos los temas**: se recorre hasta la pantalla final | ✅ 1175 de 1175 |
| Pregunta de práctica de cada tema: al responder aparece la retroalimentación | ✅ |
| Fórmulas matemáticas (KaTeX) en los 1175 temas: sin errores de renderizado | ✅ 0 errores |
| Texto con marcas de renderizado sin resolver (`$$`, `@@M`, `[object`) | 🔧 había 20 casos de `$$`; ahora 0 (sección 2.3). Quedan solo palabras legítimas "undefined"/"NaN" dentro de explicaciones de JavaScript/pandas/Tableau |
| Guardado de progreso: completar una lección guarda XP/racha en `localStorage` y **sobrevive a recargar** | ✅ |
| Buscador dentro de un curso y botón «Continuar donde quedé» | ✅ |
| Simulacro UG: elegir tamaño (Corto 20 / Estándar 40 / Largo 80), temporizador que baja, responder, terminar, nota sobre 10, tabla por bloque, revisión de las 20 respuestas, guarda progreso | ✅ |
| Integridad de los bancos de preguntas (4 opciones, índice de respuesta válido, sin opciones repetidas, con explicación) en 1175 temas | ✅ salvo 3 observaciones menores (sección 3) |
| Inglés: la app abre sin errores, 179 unidades, **3023 audios referenciados y los 3023 existen** (ninguno <1 KB), un mp3 se carga y se puede reproducir | ✅ (no se escuchó la calidad del audio) |
| Diseño móvil (375 px de ancho): sin desbordamiento horizontal en índice, curso, tema, lección, simulacro, inglés y un tema con fórmulas | ✅ |
| Funcionamiento sin Internet | ✅ con una salvedad: ver sección 6 |
| 43 PDF por edición: empiezan con `%PDF-` y pesan >50 KB | ✅ (se verificó que son archivos PDF válidos; solo se miró visualmente una muestra de páginas) |
| Enlaces locales de los HTML de ambas ediciones (310 por edición) | ✅ ninguno roto (las 44 «rotas» que marca un detector simple son plantillas de JavaScript, no enlaces) |
| Cuadernos: 41 `.ipynb` válidos (JSON correcto, ≥10 celdas), 41 `.html` de curso, 566 `.py` sin errores de sintaxis | ✅ |

## 2. Errores encontrados y correcciones

Antes de tocar nada hice una copia en `_backup_fase_final_20261024` (ver sección 10).

### 2.1 Edición PC con las páginas viejas — 🔧
Las 44 páginas de la edición PC eran la versión anterior, **sin los capítulos nuevos** (la web los tenía y la PC no). Era un error mío de empaquetado. Las reemplacé por las de la edición Web.

### 2.2 `index.html` de la edición Web roto — 🔧
Tenía el marcador `__COUNTS__` sin reemplazar y lanzaba el error de JavaScript `__COUNTS__ is not defined`. Lo sustituí por los conteos reales. Probado: ya no hay error.

### 2.3 Importes en dólares mal renderizados — 🔧 (afectaba también a los PDF)
Un importe como `$\$300$` rompía el convertidor de Markdown y producía textos como «$$300enefectivo:Debe*M…». Lo corregí en el convertidor (`mdmath.py`) y reconstruí páginas web y los 7 PDF afectados: Contabilidad, Finanzas, Matemáticas, Física, Investigación de Operaciones, Producción y Termodinámica. Probado: en el texto de los PDF ahora se lee «Compra de un escritorio por $300 en efectivo…», «Préstamo de $10 000 al 12 %…», etc.

### 2.4 Bloques de código en los libros PDF — 🔧
Los bloques de código de los capítulos nuevos salían como texto corrido. Ahora se ven como bloque de código con fondo. Probado visualmente en Bash y Machine Learning.

### 2.5 Número de unidades de Inglés — 🔧
Codex había escrito «136 unidades del recorrido principal»; la versión anterior decía «104» y «179». La app tiene **179 unidades** (114 de A0 a C2, más profesional/técnico/operaciones/datos/IA, habilidades y vocabulario). No pude confirmar a qué corresponde «136», así que puse **179**, que sí se puede comprobar en la app.

### 2.6 Explicación de respuesta demasiado corta — 🔧 (menor)
En Ciencia de Datos, tema 16.8, la explicación era solo «CI.». Ahora explica qué es la integración continua.

## 3. Calidad académica

Revisé de forma **automática y parcial**; no revisé a mano la solución de cada ejercicio de los 1175 temas.

- Bancos de preguntas: de 1175 temas, todos con 4 opciones y respuesta válida. Observaciones: 3 explicaciones cortas en Matemáticas (B.7, 5.5, 6.6) que no son errores; una pregunta muy breve en Teoría de Conjuntos (TC3.2, «ℝ es…», correcta); un tema de Lenguaje (L4.4) con opciones que solo difieren en mayúsculas (es intencional, evalúa mayúsculas).
- Ejemplos y lenguaje: comprobé que los ejemplos de código de Python, R, SQL, Java, JavaScript, C++, Go y Bash contienen sintaxis del lenguaje correspondiente. Los pocos que no (listas de revisión, arquitectura, CMake, Docker) son temas conceptuales. Revisé los números de un ejemplo de R (`pnorm`, `qnorm`, `dbinom`, `pbinom`) y son correctos.
- Cuadernos: en la verificación de mi entorno, la salida guardada coincide con la salida real en 425 de 436 ejemplos. Los 11 restantes dependen del entorno (red, Maven/Gradle, servidores, tiempos) y están documentados como tales.
- ⏳ **Temas sin ejercicios propuestos:** 108 de Matemáticas y los 71 de Ciencia de Datos (versión «Datos») no tienen ejercicios con respuesta (sí tienen explicación, ejemplo y pregunta de examen). No inventé ejercicios sin poder revisarlos.
- ⏳ Cuatro materias siguen con texto automático y no reescrito a mano: Inglés, Lenguaje, Fundamentos de ciencia de datos y Simulacro.

## 4. Edición PC frente a Web

- Antes: 44 de 47 páginas diferían (sección 2.1 y 2.2).
- Ahora: **las 46 páginas HTML y el `index.html` son idénticos** en ambas ediciones (comparado por hash). Las únicas diferencias son archivos propios de la PC: `LEEME.txt` y `counts.json`. Ambas tienen los 43 PDF, el ZIP de código y los 3023 audios.
- No encontré diferencias intencionales entre ambas que justificaran conservar versiones distintas.

## 5. Simulacro del examen de ingreso UG

**Funcionamiento: ✅** (sección 1).
**Contenido: se evalúa Matemáticas, Física y Lenguaje** (26 bloques, 247 temas de banco).

**Temario oficial — verificado y pendiente:**
- ✅ Sitio oficial `admision.ug.edu.ec`: la página de admisión está titulada «Proceso de Admisión 2026 – Ciclo II» (última modificación 21-oct-2026). Dice que las evaluaciones se aplican «conforme al Bloque de conocimientos». No da fechas de evaluación (indica que se publican aparte) ni lista las materias en esa página.
- ✅ Folleto oficial del **Bloque 4** (Ciencias Políticas, Derecho, Sociología, Comunicación): evalúa **Lenguaje, Sociedad y Cultura y Fundamentos de Matemáticas**. El folleto no trae fecha.
- ⚠️ Una fuente **no oficial** (blog de una academia, `alau.org`) describe 6 bloques y dice que Química aparece solo en los bloques 2 y 6. No la tomo como confirmación.
- ⏳ **Pendiente de verificación:** (1) qué bloque corresponde a la carrera del usuario; (2) las materias oficiales de los demás bloques (el folleto del Bloque 1 no pude abrirlo: requiere un permiso de acceso a esa dirección); (3) las fechas de la convocatoria vigente; (4) si Química o Biología aplican a su carrera.
- **No se debe afirmar que Química sea obligatoria ni que el simulacro cubra el temario completo.** El simulacro refleja el esquema Matemáticas-Física-Lenguaje.

## 6. Diseño, navegación, rendimiento y uso sin Internet

- **Dependencias externas:** solo `fonts.googleapis.com` (tipografías). Sin Internet la página funciona con tipografías por defecto. Las fotos de Wikipedia de algunos temas son opcionales y se ocultan si no hay Internet. La voz del botón «🔊 Escuchar» depende de las voces del navegador/sistema (no se probó la voz). El micrófono de Inglés pide permiso al navegador.
- **Tamaño:** 35,9 MB de HTML en total. Las páginas más pesadas son `simulacro.html` (≈4,6 MB) y `matematicas.html` (≈4,2 MB). El simulacro arrastra los capítulos completos de Matemáticas que no usa: se puede aligerar. ⏳ (No medí tiempos de carga reales.)
- La página principal **no tiene filtros ni buscador** (es una lista de tarjetas); el buscador está dentro de cada curso.
- El «recuento de temas respondidos» del índice solo suma Matemáticas, Física, Lenguaje y Datos (diseño original), no los demás cursos.

## 7. Pruebas que no pude realizar

- ❌ **Navegador real de Windows** (Chrome/Edge con doble clic). Usé Chromium automatizado. Instrucciones para probarlo: abrir `Campus_de_Estudio_Web\index.html`.
- ❌ **APK en un celular o emulador Android.** Se reconstruyó y su firma se verifica, pero no se instaló.
- ❌ Safari, Firefox y navegadores móviles reales (solo se simuló un ancho de pantalla de 375 px).
- ❌ Voz sintetizada, micrófono y **calidad auditiva** de los audios (solo se comprobó que existen y que cargan).
- ❌ Imágenes de Wikipedia con Internet.
- ❌ Ejecución de los cuadernos en el equipo del usuario (se verificaron en mi entorno).
- ❌ Revisión manual de la corrección de cada ejercicio de los 41 cursos.
- ❌ Los reproductores de PDF: se verificó el formato y se miraron algunas páginas, no las 43 completas.

## 8. Pendientes que requieren intervención

1. ⏳ **`Campus_Codigo.zip` desactualizado** dentro de `Campus_de_Estudio_PC` y `Campus_de_Estudio_Web` (1366 archivos, 6,39 MB). El de la raíz (`Campus_Codigo.zip`, 1367 archivos, 6,58 MB) y la carpeta `Campus_Codigo` ya incluyen los arreglos de Codex. Como pediste no sobrescribir ZIP, no lo toqué. Para sincronizarlos hay que copiar el ZIP de la raíz sobre los dos (con tu permiso).
2. ⏳ Los arreglos de Codex en `Campus_Codigo` (fragmentos no ejecutables) **no están en los archivos fuente con los que se generan los cuadernos**. Si se vuelven a generar, hay que repetirlos o se perderán.
3. ⏳ Verificar el temario y la convocatoria UG de tu carrera (sección 5).
4. ⏳ Reescribir a mano Inglés, Lenguaje, Fundamentos de Ciencia de Datos y Simulacro; y añadir ejercicios a los 179 temas de Matemáticas/Datos que no los tienen.
5. ⏳ Probar el APK en un celular.
6. ⏳ Aligerar `simulacro.html`.

## 9. Cómo iniciar el campus y reproducir las pruebas

**Iniciar (sin instalar nada):** abre `C:\Users\DODY DUEÑAS\Documents\Campus_de_Estudio_v2\Campus_de_Estudio_Web\index.html` en Chrome o Edge. La edición `Campus_de_Estudio_PC` es idéntica.

**Servidor local opcional** (si el navegador bloquea algo con `file://`):
```
cd "C:\Users\DODY DUEÑAS\Documents\Campus_de_Estudio_v2\Campus_de_Estudio_Web"
python -m http.server 8000
```
y abre `http://localhost:8000/index.html`.

**Reproducir las pruebas automáticas** (requiere instalar Playwright; no lo instalé en tu equipo):
```
pip install playwright
playwright install chromium
set CAMPUS_DIR=C:\Users\DODY DUEÑAS\Documents\Campus_de_Estudio_v2\Campus_de_Estudio_Web
python _pruebas\04_integridad_datos_preguntas.py
python _pruebas\01_cursos_temas_lecciones_quiz.py %CAMPUS_DIR% resultado.json
python _pruebas\03_simulacro_ug.py
python _pruebas\02_progreso_movil_dependencias.py
python _pruebas\05_ingles_audio.py
python _pruebas\06_indice_busqueda_navegacion.py
```
Los scripts están en la carpeta `_pruebas`. (El `05` y el `04` leen `CAMPUS_DIR`; el `01` recibe la carpeta y el archivo de salida como argumentos.)

**Pruebas manuales rápidas en Windows (5 minutos):**
1. Abrir `index.html` → entrar a 3 cursos distintos (por ejemplo Python, Contabilidad, Inglés).
2. En Contabilidad, tema 2 «Cuentas, partida doble…»: comprobar que se lee «$300» bien escrito.
3. Completar una lección, cerrar el navegador, volver a abrir: el XP y la racha deben seguir.
4. Simulacro UG → «Corto» → ver bajar el reloj, terminar y ver la nota.
5. Inglés → pulsar un botón de audio.
6. Abrir `Libro_Contabilidad.pdf` y mirar la página con ejemplos de dinero.

## 10. Copias de seguridad

| Carpeta (dentro de `Campus_de_Estudio_v2`) | Contenido |
|---|---|
| `_backup_Campus_de_Estudio_v2_20261024_200310` | Respaldo de Codex: `Campus_Codigo`, `Campus_de_Estudio_PC`, `Campus_de_Estudio_Web` |
| `_backup_Campus_de_Estudio_v2_20261024_201958` | Respaldo de Codex: `Campus_Codigo` |
| `_backup_fase_final_20261024` | **Mío**, antes de esta revisión: `PC` y `Web` (todos los HTML anteriores + los 7 PDF reemplazados de cada edición) y `_archivos_nuevos_aplicados` (los archivos corregidos que apliqué) |
| `COMPLETO.zip`, `Campus_Codigo.zip`, `Campus_de_Estudio_Android.apk` | Intactos |

No eliminé ni sobrescribí ZIP, APK, recursos ni respaldos. Lo único que reemplacé fueron páginas HTML y 7 PDF, todos con respaldo previo.


---

## Actualización v8 (26-oct-2026)

**Qué se agregó**
- Cursos nuevos: Electricidad (18 temas), Refrigeración y Aire Acondicionado (15), Soldadura (15) y Reparación de Computadoras (15), de lo básico a lo avanzado, con seguridad en cada bloque. Son **material de estudio**: la práctica real y la certificación se hacen con un instructor o institución autorizada.
- Gramática Inglesa por Niveles A0–C2 (31 temas, explicados en español, con ejemplos y práctica).
- **Examen escrito**: preguntas por escrito, sin opciones de respuesta y sin botón de retroceso (aviso de abandono, repetir falladas, "mi respuesta también era correcta"). Probado de forma automática en las 48 páginas de curso: acepta la respuesta correcta y detecta respuestas absurdas. Es una corrección automática aproximada: puede equivocarse con respuestas muy distintas en palabras.
- **Preguntas "nuevas al azar"**: son los ejercicios ya existentes, mezclados al azar; no son preguntas inventadas nuevas. También se repartió mejor la posición de la respuesta correcta en las preguntas de opción múltiple (antes en 25 cursos era siempre la A).
- **Conversaciones de estudio** (diálogos entre dos o más personas): una por bloque en los libros ya existentes (173 en total entre todos los cursos). Algunas son breves.
- Libros PDF regenerados (48) y repositorio de código con 46 cursos.
- APK 3.0 con todo lo anterior y el traductor con lectura en voz alta mediante el motor de voz de Android.

**Qué NO está confirmado**
- La APK no se ha probado en un teléfono después de esta versión; sólo se verificó que el archivo está bien firmado y estructurado. Si no abre o hay un error, mándame la captura.
- El traductor depende de un servicio de traducción en Internet no oficial; no se pudo probar desde el entorno de trabajo.
- El Inglés (app aparte) no tiene todavía el examen escrito.
- Los ejemplos de código nuevos se ejecutaron y sus resultados se revisaron; los cálculos técnicos (electricidad, refrigeración, soldadura) son ilustrativos y no sustituyen normas ni a un profesional.

---

## Estado del repositorio reorganizado (30-nov-2026)

Esta sección registra comprobaciones realizadas después de integrar el sitio, los cursos fuente, la APK y la arquitectura compartida en un solo repositorio. No sustituye la revisión académica histórica anterior.

- El repositorio contiene 53 páginas HTML; 48 cursos cargan `course-runtime.js` y `course.css` compartidos.
- `Campus_Codigo/` contiene 46 carpetas de curso y el APK está en `android/`.
- `npm test` pasó: cinco pruebas unitarias de `CampusStorage` y la validación estática de páginas, rutas, recursos, cursos y estructura ZIP del APK.
- `python -m compileall -q Campus_Codigo` terminó correctamente para los scripts Python del material.
- Chrome cargó correctamente nueve páginas representativas después de extraer los recursos compartidos.
- No se ejecutó el conjunto Playwright completo durante esta reorganización porque Playwright no estaba instalado. Las instrucciones vigentes están en [`tests/README.md`](../tests/README.md).
- La validación de estructura del APK no equivale a instalarlo ni probarlo en un teléfono Android. El repositorio tampoco contiene el proyecto Android nativo para reconstruirlo.
- La comprobación de estas páginas y archivos no revisa manualmente la corrección de cada ejercicio ni confirma la vigencia del temario de admisión.
