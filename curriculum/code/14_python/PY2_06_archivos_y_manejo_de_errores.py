# Python · PY2 · Archivos y manejo de errores
#
# EXPLICADO FÁCIL:
# Los archivos son como cuadernos: puedes abrirlos para leer o escribir, y debes
# cerrarlos al terminar. Los errores pueden pasar, como que el cuaderno no exista, y
# try/except es el plan B: si algo sale mal, tu programa no se rompe sino que responde
# con calma.
#
# FÓRMULAS / SINTAXIS:
#   with open("a.txt", "w") as f:
#   f.write(texto)
#   f.read()
#   try/except/finally
#   raise Error

with open("notas.txt", "w") as f:
    f.write("pera\nmanzana\n")
with open("notas.txt") as f:
    for linea in f:
        print(linea.strip())
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("No se puede dividir entre cero")
finally:
    print("Fin")

# --- RESULTADO ESPERADO ---
# pera
# manzana
# No se puede dividir entre cero
# Fin
