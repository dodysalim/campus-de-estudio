// C++ · CP4 · Semántica de movimiento y la regla de cinco
//
// EXPLICADO FÁCIL:
// Mover es mudar el contenido de una caja a otra sin copiar cosa por cosa: más rápido
// y barato cuando el original ya no se usará.
//
// FÓRMULAS / SINTAXIS:
//   lvalue / rvalue
//   T&&
//   std::move
//   std::forward
//   regla de cinco
//   RVO

#include <iostream>
#include <string>
#include <utility>
#include <vector>
int main() {
    std::string a = "una cadena bastante larga para evitar optimizaciones pequeñas";
    std::string b = std::move(a);
    std::cout << "a vacía: " << std::boolalpha << a.empty() << "\n";
    std::cout << "b: " << b.size() << " caracteres\n";
    std::vector<std::string> v;
    v.push_back(std::move(b));
    std::cout << v.size() << "\n";
}

// --- RESULTADO ESPERADO ---
// a vacía: true
// b: 62 caracteres
// 1
