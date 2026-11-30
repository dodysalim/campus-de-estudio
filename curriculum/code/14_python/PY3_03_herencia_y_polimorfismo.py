# Python · PY3 · Herencia y polimorfismo
#
# EXPLICADO FÁCIL:
# La herencia funciona como en las familias: un hijo hereda rasgos de sus padres y
# puede añadir o cambiar los suyos. Un 'Perro' es un 'Animal': ya sabe comer y dormir,
# y solo se agrega ladrar.
#
# FÓRMULAS / SINTAXIS:
#   class Hija(Padre):
#   super().__init__(...)
#   sobrescribir método
#   isinstance(obj, Clase)

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    def hablar(self):
        return "..."

class Perro(Animal):
    def hablar(self):
        return "Guau"

class Gato(Animal):
    def hablar(self):
        return "Miau"

for a in [Perro("Rex"), Gato("Misu")]:
    print(a.nombre, a.hablar())

# --- RESULTADO ESPERADO ---
# Rex Guau
# Misu Miau
