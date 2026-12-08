# SonarCloud · Primera revisión / Initial review

## Español

- Rama: `main`. Análisis base: `a2aa532c`. SonarCloud informó 421 mil líneas de código, 15 alertas de seguridad (D), aproximadamente 9,4 mil de fiabilidad (E), 11 mil de mantenibilidad (A) y 57,7 % de duplicación. Quality Gate todavía no calculado.
- Se revisaron las 15 alertas de seguridad: una sal fija en una lección de contraseñas, dependencias sin bloqueo, siete advertencias de semilla y seis advertencias de IP privada.
- Correcciones: sal aleatoria por contraseña y PBKDF2-HMAC-SHA-256 con 600 000 iteraciones; semillas explícitas en los ejemplos de división, silueta y PCA. Las direcciones privadas del ejemplo de redes RFC 1918 se mantienen porque son datos didácticos y no se conectan a ningún host. No se modificaron estados de alertas ni se excluyó el material educativo.
- Cinco lecciones ejecutadas localmente con éxito; cuatro exportaciones Python compiladas y celdas de código modificadas verificadas. Se sincronizaron los ejemplos de las páginas web, notebooks y scripts. El ZIP de descarga aún requiere regeneración.
- Pendiente: resolver dependencias opcionales con un lockfile reproducible, clasificar defectos de fiabilidad/mantenibilidad, revisar duplicaciones por tipo de contenido y verificar el siguiente análisis. El análisis automático no proporciona cobertura.

## English

- Branch: `main`. Baseline: `a2aa532c`. SonarCloud reported 421k lines of code, 15 security issues (D), approximately 9.4k reliability issues (E), 11k maintainability issues (A) and 57.7% duplication. Quality Gate was not yet computed.
- Reviewed all 15 security findings: a fixed password salt, missing dependency lock, seven random seed warnings and six private-IP warnings.
- Changes: per-password random salt and PBKDF2-HMAC-SHA-256 with 600,000 iterations; explicit seeds in split, silhouette and PCA examples. RFC 1918 private IP addresses remain as local instructional data with no host contact. No issues were suppressed and no educational material was excluded.
- Five lessons executed successfully locally; four Python exports compiled and modified code cells checked. Web lessons, notebooks and source scripts were synchronized. The downloadable ZIP still needs regeneration.
- Pending: generate a verified lockfile for optional dependencies, triage reliability and maintainability findings, classify duplication by content type, and verify the next scan. Automatic analysis does not provide coverage.

Reference: [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
