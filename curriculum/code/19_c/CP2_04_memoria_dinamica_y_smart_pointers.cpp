// C++ · CP2 · Memoria dinámica y smart pointers
//
// EXPLICADO FÁCIL:
// Pedir memoria dinámica es alquilar un cuarto: tú decides cuándo devolver la llave.
// Si olvidas devolverla, se pierde (fuga de memoria). Los smart pointers devuelven la
// llave automáticamente.
//
// FÓRMULAS / SINTAXIS:
//   new / delete
//   unique_ptr<T> p = make_unique<T>(…)
//   shared_ptr
//   RAII

#include <iostream>
#include <memory>
using namespace std;
struct Caja { int valor; Caja(int v) : valor(v) { cout << "crear " << v << endl; } ~Caja() { cout << "destruir " << valor << endl; } };
int main() {
    {
        auto c = make_unique<Caja>(1);
        cout << c->valor << endl;
    }
    cout << "fuera del bloque" << endl;
    auto a = make_shared<Caja>(2);
    auto b = a;
    cout << a.use_count() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// crear 1
// 1
// destruir 1
// fuera del bloque
// crear 2
// 2
// destruir 2
