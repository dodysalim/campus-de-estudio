**Power BI · PB5**

# PB5.5 · Gobierno, DevOps y herramientas externas

### Explicado fácil
Cuando una empresa tiene cientos de informes, hace falta orden: quién puede publicar, qué datos están certificados y cómo se cambian sin romper nada.

### Desarrollo
**Gobierno:** conjuntos de datos **certificados** y promovidos, etiquetas de confidencialidad, linaje de datos, métricas de uso. **Equipo:** un modelo compartido y muchos informes, convenciones de nombres, documentación y carpeta de medidas. **DevOps:** control de versiones con Git, pipelines de implementación y automatización con **REST API** y PowerShell. Herramientas externas: Tabular Editor (scripts y mejores prácticas) y ALM Toolkit (comparar y desplegar cambios de modelo).

#### 💬 Conversación de estudio: «Power BI en la empresa»

**Arquitecta Lucía:** En la empresa organizamos los informes en espacios de trabajo, con permisos por rol.

**Analista Marco:** ¿Cómo se conectan los datos locales?

**Lucía:** Con un gateway, y se programa la actualización. La seguridad por filas limita lo que ve cada usuario.

**Marco:** ¿Y Fabric?

**Lucía:** Unifica ingestión, almacenamiento en un lakehouse y reportes. Y se versiona con herramientas de DevOps.

### Fórmulas y reglas

```
certificación
linaje
etiquetas de sensibilidad
Tabular Editor
ALM Toolkit
REST API
Git
```


### Otro ejemplo

```
Checklist de gobierno:
☐ Un modelo certificado por tema de negocio
☐ Nombres: [Medidas], tablas en singular, sin espacios raros
☐ Todo cambio pasa por Git y por Pruebas
☐ Etiquetas de sensibilidad aplicadas
☐ Monitoreo de uso y de actualizaciones fallidas
```

### Ejercicios
1. ¿Qué es un conjunto de datos certificado?
2. ¿Qué muestra el linaje?
3. ¿Qué permite la REST API?

<details><summary>Ver respuestas</summary>

1. Uno validado y recomendado oficialmente por la organización
2. De dónde vienen los datos y qué los usa
3. Automatizar tareas del servicio

</details>

### Pregunta de práctica
¿Qué herramienta compara y fusiona modelos de datos?
- A) Excel
- B) ALM Toolkit
- C) Word
- D) Paint

<details><summary>Ver respuesta</summary>

**B**. ALM Toolkit compara esquemas de modelos tabulares.

</details>
