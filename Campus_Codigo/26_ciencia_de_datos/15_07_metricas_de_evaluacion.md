**Ciencia de Datos · 15**

# 15.7 · Métricas de evaluación

### Explicado fácil
Acertar el 99% puede ser engañoso: si solo 1 de cada 100 personas está enferma, un modelo que siempre dice «sano» acierta el 99% y no sirve para nada. Por eso se usan precisión (cuando digo enfermo, ¿acierto?) y recall (¿encuentro a todos los enfermos?).

### Explicación completa
Regresión: MAE, RMSE, R². Clasificación con la matriz de confusión: VP, VN, FP, FN. Accuracy engaña con clases desbalanceadas. Precisión: de los que predije positivos, cuántos lo eran. Recall: de los positivos reales, cuántos detecté. F1: media armónica de ambas. ROC-AUC: capacidad de separar clases (0,5 = azar, 1 = perfecto).

### Fórmulas y reglas

$$\displaystyle \text{Precisión } = \frac{VP}{VP + FP}$$

$$\displaystyle \text{Recall } = \frac{VP}{VP + FN}$$

$$\displaystyle F1 = \frac{2PR}{P + R}$$

$$\displaystyle \text{Accuracy } = \frac{VP + VN}{\text{total}}$$


### Ejemplo

```
VP = 40, FP = 10, FN = 20: precisión = 0,80; recall = 0,67; F1 ≈ 0,73.
```

### Pregunta de práctica
En detección de cáncer es más grave no detectar a un enfermo. ¿Qué métrica priorizas?
- A) Precisión
- B) Recall
- C) Accuracy
- D) R²

<details><summary>Ver respuesta</summary>

**B**. El recall minimiza los falsos negativos.

</details>
