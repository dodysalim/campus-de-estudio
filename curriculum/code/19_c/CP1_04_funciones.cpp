// C++ · CP1 · Funciones
//
// EXPLICADO FÁCIL:
// Una función es una receta con nombre: la escribes una vez y la usas cuantas veces
// quieras. En C++ debes declarar el tipo de lo que devuelve y de cada ingrediente.
//
// FÓRMULAS / SINTAXIS:
//   tipo f(tipo a) { return …; }
//   void
//   int& x referencia
//   const T& x
//   sobrecarga

#include <iostream>
using namespace std;

int sumar(int a, int b) { return a + b; }
double sumar(double a, double b) { return a + b; }
void duplicar(int& x) { x *= 2; }
int potencia(int base, int exp = 2) {
    int r = 1;
    for (int i = 0; i < exp; i++) r *= base;
    return r;
}
int main() {
    cout << sumar(2, 3) << " " << sumar(1.5, 2.5) << endl;
    int n = 7; duplicar(n);
    cout << n << endl;
    cout << potencia(3) << " " << potencia(2, 10) << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 5 4
// 14
// 9 1024
