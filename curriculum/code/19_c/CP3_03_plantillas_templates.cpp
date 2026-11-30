// C++ · CP3 · Plantillas (templates)
//
// EXPLICADO FÁCIL:
// Una plantilla es un molde universal: escribes la función una vez y sirve para
// enteros, decimales o texto, como una receta de masa que funciona con cualquier
// relleno.
//
// FÓRMULAS / SINTAXIS:
//   template <typename T> T f(T a, T b)
//   vector<int>
//   clase genérica template <typename T> class Caja

#include <iostream>
using namespace std;
template <typename T>
T maximo(T a, T b) { return a > b ? a : b; }
template <typename T>
class Caja {
    T valor;
public:
    Caja(T v) : valor(v) {}
    T get() const { return valor; }
};
int main() {
    cout << maximo(3, 7) << " " << maximo(2.5, 1.5) << " " << maximo(string("pera"), string("uva")) << endl;
    Caja<int> a(5); Caja<string> b("hola");
    cout << a.get() << " " << b.get() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 7 2.5 uva
// 5 hola
