**Power BI · PB5**

# PB5.3 · Microsoft Fabric, Lakehouse y Direct Lake

### Explicado fácil
Fabric es el supermercado de datos de Microsoft: en un solo lugar tienes almacenamiento, transformación, ciencia de datos e informes. Direct Lake lee los datos del lago directamente a velocidad de importación.

### Desarrollo
**Microsoft Fabric** unifica: **OneLake** (un único lago de datos), **Lakehouse** (archivos y tablas Delta), **Warehouse** (SQL), **Data Factory** (pipelines), notebooks con Spark, Real-Time Intelligence y Power BI.

**Direct Lake** carga columnas directamente de tablas Delta en OneLake, con velocidad cercana a «Importar» sin copiar todo. **Arquitectura medallón:** Bronce (datos crudos) → Plata (limpios) → Oro (listos para análisis). Los *shortcuts* referencian datos sin copiarlos.

### Fórmulas y reglas

```
OneLake
Lakehouse
Delta
Direct Lake
Data Factory
arquitectura medallón
shortcuts
```


### Otro ejemplo

```
Bronce: archivos CSV/JSON tal como llegan
   ↓ limpieza y tipos (Spark / Dataflow)
Plata: tablas Delta depuradas y unidas
   ↓ agregaciones y modelo estrella
Oro: tablas listas → modelo semántico Direct Lake → informes
```

### Ejercicios
1. ¿Qué es OneLake?
2. ¿Qué es la arquitectura medallón?
3. ¿Qué ventaja da Direct Lake?

<details><summary>Ver respuestas</summary>

1. El lago de datos único de Fabric
2. Capas bronce, plata y oro de calidad creciente
3. Rendimiento tipo importación sin copiar los datos

</details>

### Pregunta de práctica
¿Qué formato de tabla usa el Lakehouse de Fabric?
- A) PDF
- B) CSV
- C) Delta
- D) XML

<details><summary>Ver respuesta</summary>

**C**. Delta Lake sobre OneLake.

</details>
