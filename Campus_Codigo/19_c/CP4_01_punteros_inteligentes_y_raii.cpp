// C++ · CP4 · Punteros inteligentes y RAII
//
// EXPLICADO FÁCIL:
// RAII es la regla 'quien abre, cierra': un objeto toma un recurso al nacer y lo
// devuelve solo al morir. Los punteros inteligentes aplican esa idea a la memoria, así
// no olvidas liberarla.
//
// FÓRMULAS / SINTAXIS:
//   unique_ptr
//   shared_ptr
//   weak_ptr
//   make_unique
//   std::move
//   RAII
//   regla de cero

#include <iostream>
#include <memory>
struct Recurso {
    Recurso() { std::cout << "abre\n"; }
    ~Recurso() { std::cout << "cierra\n"; }
};
int main() {
    {
        auto r = std::make_unique<Recurso>();
        std::cout << "usando\n";
    }
    auto a = std::make_shared<int>(7);
    auto b = a;
    std::cout << *a << " refs=" << a.use_count() << "\n";
}

// --- RESULTADO ESPERADO ---
// abre
// usando
// cierra
// 7 refs=2
