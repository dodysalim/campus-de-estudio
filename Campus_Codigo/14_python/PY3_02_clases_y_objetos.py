# Python · PY3 · Clases y objetos
#
# EXPLICADO FÁCIL:
# Una clase es el molde de las galletas y cada objeto es una galleta hecha con ese
# molde. El molde define qué forma tienen (atributos) y qué pueden hacer (métodos);
# cada galleta tiene sus propios adornos.
#
# FÓRMULAS / SINTAXIS:
#   class Nombre:
#   def __init__(self, ...):
#   self.atributo
#   objeto = Nombre(...)
#   objeto.metodo()

class Cuenta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
    def depositar(self, monto):
        self.saldo += monto
    def __str__(self):
        return f"{self.titular}: ${self.saldo}"

c = Cuenta("Ana", 100)
c.depositar(50)
print(c)
print(c.saldo)

# --- RESULTADO ESPERADO ---
# Ana: $150
# 150
