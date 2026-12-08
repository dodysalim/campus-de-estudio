# Ciencia de Datos · 15 · Preparación de datos y división train/validación/test
#
# EXPLICADO FÁCIL:
# Para saber si un estudiante aprendió de verdad, no le tomas el examen con las mismas
# preguntas que practicó. Igual con la IA: aprende con unos datos (entrenamiento) y la
# evalúas con otros que nunca vio (prueba). Si ve las respuestas antes, hace trampa
# sin querer.
#
# FÓRMULAS / SINTAXIS:
#   Estandarización: z = (x − μ)/σ
#   Normalización min-max: (x − min)/(max − min)

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Ejemplo reproducible / Reproducible example.
X, y = load_iris(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
