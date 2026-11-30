# Campus de Estudio · Repositorio de código

Todos los ejemplos de los libros y de la app, como archivos que puedes abrir, ejecutar y modificar.

**Cada curso trae tres formas de estudiarlo:** (1) un **cuaderno Jupyter `.ipynb`** con todos los temas explicados, el código ejecutable y sus resultados; (2) el mismo cuaderno ya compilado en **`.html`** (ábrelo con doble clic en el navegador: fórmulas en LaTeX, código y resultados, sin internet), y un **script `.py` del curso completo**; (3) **un archivo por tema** (`.py`, `.js`, `.sql`, `.java`, `.cpp`, `.go`, `.R`, `.sh`, o `.md` para los apuntes), con el resultado esperado al final.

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
0. **Cuadernos:** `pip install jupyterlab` y luego `jupyter lab` dentro de esta carpeta; abre el `.ipynb` del curso y ejecuta las celdas en orden (Shift+Enter). Los ejemplos en otros lenguajes (Java, C++, Go, JavaScript, R, Bash) se ejecutan con la función `ejecutar()` de la primera celda y necesitan ese lenguaje instalado; SQL usa SQLite, que ya viene con Python.
1. Instala Python 3.10+ y, para los ejemplos de datos/IA: `pip install -r requirements.txt`.
2. Abre esta carpeta en VS Code (`code .`).
3. Abre cualquier archivo y ejecútalo (Python: `python archivo.py`; JavaScript: `node archivo.js`; Go: `go run archivo.go`; C++: `g++ archivo.cpp -o prog && ./prog`; Java: `javac Clase.java && java Clase`; R: `Rscript archivo.R`).
4. Al final de cada archivo está el **RESULTADO ESPERADO** para comparar con lo que tú obtienes.
5. Cambia los números, rompe el código y vuelve a ejecutar: así se aprende.

Los temas de Matemáticas, Física, Comunicación y Literatura son apuntes en `.md` (con fórmulas, ejemplos y ejercicios resueltos).

Guarda tus avances con git: `git add . && git commit -m "mi avance"`.
