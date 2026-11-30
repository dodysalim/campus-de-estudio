# Código fuente educativo del Campus

Este directorio reúne el material editable de **46 cursos**: notebooks, HTML de referencia, scripts y archivos por tema. El sitio de la plataforma está en la raíz del repositorio. Estos cursos **no** son el código fuente nativo de la APK Android.

En cada carpeta encontrarás un README con su índice de temas y requisitos. Para volver al proyecto, consulta el [README principal](../README.md); para descargar estos cursos, usa [`Campus_Codigo.zip`](../Campus_Codigo.zip).

Según la materia, el contenido está disponible como notebook Jupyter, referencia HTML, script del curso y archivos por tema. Los READMEs individuales indican qué formatos existen en cada curso y qué herramientas requiere. Los ejemplos no se ejecutan todos desde Python: Java, C++, Go, JavaScript, R y Bash necesitan sus respectivos intérpretes o compiladores.

- **01 · Notación Matemática** → carpeta `01_notacion_matematica/` (16 temas)
- **02 · Teoría de Conjuntos** → carpeta `02_teoria_de_conjuntos/` (12 temas)
- **03 · Lógica Matemática** → carpeta `03_logica_matematica/` (12 temas)
- **04 · Lógica de Programación** → carpeta `04_logica_de_programacion/` (13 temas)
- **05 · Matemáticas** → carpeta `05_matematicas/` (164 temas)
- **06 · Álgebra Lineal** → carpeta `06_algebra_lineal/` (13 temas)
- **07 · Cálculo Multivariable** → carpeta `07_calculo_multivariable/` (12 temas)
- **08 · Ecuaciones Diferenciales** → carpeta `08_ecuaciones_diferenciales/` (13 temas)
- **09 · Estadística** → carpeta `09_estadistica/` (16 temas)
- **10 · Física** → carpeta `10_fisica/` (52 temas)
- **11 · Mecánica de Fluidos** → carpeta `11_mecanica_de_fluidos/` (13 temas)
- **12 · Termodinámica** → carpeta `12_termodinamica/` (13 temas)
- **13 · Termofluidos y Transferencia de Calor** → carpeta `13_termofluidos_y_transferencia_de_calor/` (13 temas)
- **14 · Python** → carpeta `14_python/` (31 temas)
- **15 · R y RStudio** → carpeta `15_r_y_rstudio/` (25 temas)
- **16 · SQL** → carpeta `16_sql/` (28 temas)
- **17 · Java** → carpeta `17_java/` (28 temas)
- **18 · JavaScript** → carpeta `18_javascript/` (26 temas)
- **19 · C++** → carpeta `19_c/` (24 temas)
- **20 · Go** → carpeta `20_go/` (22 temas)
- **21 · Bash, Linux y Git** → carpeta `21_bash_linux_y_git/` (24 temas)
- **22 · Power BI** → carpeta `22_power_bi/` (26 temas)
- **23 · Excel** → carpeta `23_excel/` (16 temas)
- **24 · Google Sheets** → carpeta `24_google_sheets/` (13 temas)
- **25 · Tableau** → carpeta `25_tableau/` (13 temas)
- **26 · Ciencia de Datos** → carpeta `26_ciencia_de_datos/` (71 temas)
- **27 · Fundamentos de Ciencia de Datos** → carpeta `27_fundamentos_de_ciencia_de_datos/` (12 temas)
- **28 · Análisis de Datos** → carpeta `28_analisis_de_datos/` (12 temas)
- **29 · Machine Learning** → carpeta `29_machine_learning/` (13 temas)
- **30 · Machine Learning Engineering (MLOps)** → carpeta `30_machine_learning_engineering_mlops/` (11 temas)
- **31 · IA Generativa** → carpeta `31_ia_generativa/` (12 temas)
- **32 · Automatización e Ingeniería con IA** → carpeta `32_automatizacion_e_ingenieria_con_ia/` (12 temas)
- **33 · Full Stack: Backend** → carpeta `33_full_stack_backend/` (12 temas)
- **34 · Full Stack: Frontend** → carpeta `34_full_stack_frontend/` (14 temas)
- **35 · Contabilidad** → carpeta `35_contabilidad/` (12 temas)
- **36 · Finanzas** → carpeta `36_finanzas/` (10 temas)
- **37 · Economía** → carpeta `37_economia/` (11 temas)
- **38 · Fundamentos de Producción** → carpeta `38_fundamentos_de_produccion/` (11 temas)
- **39 · Investigación de Operaciones** → carpeta `39_investigacion_de_operaciones/` (10 temas)
- **40 · Comunicación Profesional** → carpeta `40_comunicacion_profesional/` (14 temas)
- **41 · Literatura** → carpeta `41_literatura/` (14 temas)
- **42 · Electricidad** → carpeta `42_electricidad/` (18 temas)
- **43 · Refrigeración y Aire Acondicionado** → carpeta `43_refrigeracion_y_aire_acondicionado/` (15 temas)
- **44 · Soldadura** → carpeta `44_soldadura/` (15 temas)
- **45 · Reparación de Computadoras** → carpeta `45_reparacion_de_computadoras/` (15 temas)
- **46 · Gramática Inglesa por Niveles A0–C2** → carpeta `46_gramatica_inglesa_por_niveles_a0c2/` (31 temas)

## Cómo usarlo

El sitio se puede abrir sin instalar herramientas. Los pasos siguientes son para ejecutar los notebooks y ejemplos de código fuente.

1. Instala Python 3.10 o superior.
2. Crea un entorno virtual desde esta carpeta:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

   **macOS o Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

   Las dependencias de `requirements.txt` son para notebooks y ejemplos que las necesitan; no son requisito para leer los HTML ni los apuntes Markdown.
3. Para abrir notebooks, ejecuta `jupyter lab` desde esta carpeta, abre el `.ipynb` del curso y ejecuta las celdas en orden con `Shift+Enter`.
4. Para ejecutar archivos individuales, usa el intérprete correspondiente: `python archivo.py`, `node archivo.js`, `go run archivo.go`, `Rscript archivo.R`, `javac Clase.java` seguido de `java Clase`, o un compilador C/C++ instalado.
5. Algunos notebooks llaman Java, C++, Go, JavaScript, R o Bash desde Python; instala el lenguaje correspondiente. Los ejemplos SQL usan SQLite desde Python.
6. Compara el resultado con la sección **RESULTADO ESPERADO** cuando esté disponible. Cambia los datos y vuelve a ejecutar para practicar.

Los temas de Matemáticas, Física, Comunicación y Literatura son apuntes en `.md` (con fórmulas, ejemplos y ejercicios resueltos).

No incluyas el entorno `.venv`, cachés, credenciales ni datos personales en los cambios que compartas.
