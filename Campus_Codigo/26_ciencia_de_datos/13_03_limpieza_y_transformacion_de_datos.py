# Ciencia de Datos · 13 · Limpieza y transformación de datos
#
# EXPLICADO FÁCIL:
# Los datos reales llegan sucios: nombres escritos de varias formas, celdas vacías,
# edades de 300 años. Limpiar es lavar las frutas antes de hacer la ensalada: quitar
# duplicados, corregir formatos, decidir qué hacer con los vacíos y detectar valores
# raros.
#
# FÓRMULAS / SINTAXIS:
#   Atípico por IQR: x < Q1 − 1,5·RIC o x > Q3 + 1,5·RIC

df.drop_duplicates(); df["edad"].fillna(df["edad"].median())
