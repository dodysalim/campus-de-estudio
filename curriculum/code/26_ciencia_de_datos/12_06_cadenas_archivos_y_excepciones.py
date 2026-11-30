# Ciencia de Datos · 12 · Cadenas, archivos y excepciones
#
# EXPLICADO FÁCIL:
# Un texto (string) se puede cortar, juntar o convertir a mayúsculas. Los archivos
# guardan información aunque apagues la computadora. Las excepciones son el plan B: si
# el usuario escribe «hola» donde iba un número, el programa no se rompe, avisa.
#
# FÓRMULAS / SINTAXIS:
#   with open("datos.txt") as f:
#   try: ... except ValueError: ...

try:
    n = int(input("Número: "))
except ValueError:
    print("Eso no es un número")
