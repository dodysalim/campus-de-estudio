# Python · PY1 · Variables y tipos de datos
#
# EXPLICADO FÁCIL:
# Una variable es una cajita con etiqueta donde guardas algo para usarlo después. Si
# escribes edad = 25, estás poniendo el número 25 en una caja llamada edad. Después
# puedes pedirle a la caja su contenido las veces que quieras. Cada caja guarda un
# tipo de cosa: números, texto o verdadero/falso.
#
# FÓRMULAS / SINTAXIS:
#   nombre = valor
#   int: 5
#   float: 3.14
#   str: "texto"
#   bool: True / False
#   type(x)
#   convertir: int(), float(), str()

nombre = "Ana"
edad = 28
altura = 1.65
es_estudiante = True
print(nombre, edad, altura, es_estudiante)
print(type(edad), type(altura), type(nombre))
print(int("12") + 3)

# --- RESULTADO ESPERADO ---
# Ana 28 1.65 True
# <class 'int'> <class 'float'> <class 'str'>
# 15
