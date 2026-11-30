// C++ · CP3 · Clases y objetos
//
// EXPLICADO FÁCIL:
// Una clase es el plano de una casa y los objetos son las casas. Los datos privados
// son lo que está dentro de las paredes: se accede solo por las puertas que tú
// definas.
//
// FÓRMULAS / SINTAXIS:
//   class A { private: … public: A(…); ~A(); tipo metodo() const; };
//   this
//   lista de inicialización

#include <iostream>
#include <string>
using namespace std;
class Cuenta {
private:
    string titular;
    double saldo;
public:
    Cuenta(string t, double s = 0) : titular(t), saldo(s) {}
    void depositar(double m) { if (m > 0) saldo += m; }
    bool retirar(double m) { if (m > saldo) return false; saldo -= m; return true; }
    double getSaldo() const { return saldo; }
};
int main() {
    Cuenta c("Ana", 100);
    c.depositar(50);
    cout << c.retirar(30) << " " << c.retirar(500) << " " << c.getSaldo() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 1 0 120
