// C++ · CP4 · Plantillas (templates)
//
// EXPLICADO FÁCIL:
// Una plantilla es un molde de galletas: escribes la forma una vez y el compilador
// fabrica una versión para cada tipo (int, double, string).
//
// FÓRMULAS / SINTAXIS:
//   template<typename T>
//   especialización
//   concepts
//   plantillas variádicas
//   if constexpr

#include <iostream>
#include <concepts>
template <std::integral T>
T cuadrado(T x) { return x * x; }
template <typename T, typename... Resto>
T sumar(T a, Resto... r) { return (a + ... + r); }
int main() {
    std::cout << cuadrado(7) << "\n";
    std::cout << sumar(1, 2, 3, 4) << " " << sumar(1.5, 2.5) << "\n";
}

// --- RESULTADO ESPERADO ---
// 49
// 10 4
