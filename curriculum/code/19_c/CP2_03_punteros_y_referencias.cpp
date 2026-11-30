// C++ · CP2 · Punteros y referencias
//
// EXPLICADO FÁCIL:
// Un puntero es una nota que dice 'la caja está en tal dirección', no la caja misma.
// Una referencia es un segundo nombre para la misma caja. Son poderosos y peligrosos:
// una dirección mal usada puede llevarte a una casa que no existe.
//
// FÓRMULAS / SINTAXIS:
//   int* p = &x;
//   *p = valor
//   p == nullptr
//   int& r = x;
//   &x dirección

#include <iostream>
using namespace std;
int main() {
    int x = 10;
    int* p = &x;
    *p = 25;
    cout << x << " " << *p << endl;
    int& r = x;
    r++;
    cout << x << endl;
    int* nulo = nullptr;
    cout << (nulo == nullptr) << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 25 25
// 26
// 1
