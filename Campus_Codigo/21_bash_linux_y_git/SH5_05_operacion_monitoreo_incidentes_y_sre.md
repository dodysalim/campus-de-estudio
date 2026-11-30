**Bash, Linux y Git · SH5**

# SH5.5 · Operación: monitoreo, incidentes y SRE

### Explicado fácil
Cuando algo falla a las 3 a.m., necesitas saber qué pasó, arreglarlo rápido y aprender para que no se repita. Eso es operar como un senior.

### Desarrollo
**Observabilidad:** métricas (Prometheus + Grafana), logs centralizados (Loki/ELK) y trazas (OpenTelemetry). Las alertas deben basarse en **síntomas del usuario**, no en ruido. **SLI** = medida, **SLO** = objetivo, **SLA** = contrato; el *presupuesto de errores* es $1-\text{SLO}$.

Por ejemplo, con SLO de $99{,}9\,\%$ al mes (≈ 43 800 min) se toleran unos $43{,}8$ min de caída.

**Incidentes:** detectar → mitigar primero → diagnosticar → comunicar → *postmortem sin culpables*. Mantén *runbooks* y respaldos con la regla **3-2-1** (3 copias, 2 medios, 1 fuera del sitio), probando la restauración.

#### 💬 Conversación de estudio: «Del script a la infraestructura»

**Ingeniero Lautaro:** ¿Cómo pasamos del servidor hecho a mano a algo repetible?

**SRE Natalia:** Con contenedores: Docker empaqueta la app con sus dependencias. Luego CI/CD, por ejemplo GitHub Actions, que prueba y construye en cada cambio.

**Lautaro:** ¿Y los servidores?

**Natalia:** Infraestructura como código: Terraform describe lo que existe y Ansible lo configura. Se revisa, se versiona y se repite.

**Lautaro:** ¿Y cuando algo se cae?

**Natalia:** Monitoreo, alertas, un plan de incidentes y un análisis posterior sin culpables para que no se repita.

### Fórmulas y reglas

```bash
Prometheus
Grafana
SLI / SLO
presupuesto de errores
runbook
postmortem sin culpa
respaldo 3-2-1
```


### Otro ejemplo

```
Plantilla de postmortem:
1. Resumen e impacto (quién, cuánto tiempo)
2. Línea de tiempo
3. Causa raíz (los 5 porqués)
4. Qué salió bien / qué salió mal
5. Acciones con responsable y fecha
6. Lecciones aprendidas
```

### Ejercicios
1. ¿Qué es un SLO?
2. ¿Qué hacer primero en un incidente?
3. ¿Qué es un runbook?

<details><summary>Ver respuestas</summary>

1. Un objetivo de nivel de servicio medible
2. Mitigar el impacto
3. Una guía paso a paso para resolver un problema operativo

</details>

### Pregunta de práctica
¿Qué significa la regla de respaldo 3-2-1?
- A) 1 copia diaria
- B) 3 copias, 2 medios distintos, 1 fuera del sitio
- C) Nada
- D) 3 servidores y 2 nubes

<details><summary>Ver respuesta</summary>

**B**. Resiliencia ante fallos.

</details>
