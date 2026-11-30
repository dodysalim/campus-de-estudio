// C++ · CP4 · Lambdas, std::function y programación funcional
//
// EXPLICADO FÁCIL:
// Una lambda es una función pequeña sin nombre que escribes justo donde la necesitas y
// que puede 'capturar' variables de su alrededor.
//
// FÓRMULAS / SINTAXIS:
//   [captura](params){…}
//   [=]
//   [&]
//   auto en parámetros
//   std::function
//   std::bind

#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>
int main() {
    int umbral = 10;
    std::vector<int> v{4, 12, 7, 20, 15};
    int n = std::count_if(v.begin(), v.end(), [umbral](int x) { return x > umbral; });
    std::cout << n << "\n";
    auto sumar = [](auto a, auto b) { return a + b; };
    std::cout << sumar(2, 3) << " " << sumar(1.5, 2.0) << "\n";
    std::function<int(int)> fact = [&](int k) { return k <= 1 ? 1 : k * fact(k - 1); };
    std::cout << fact(5) << "\n";
}

// --- RESULTADO ESPERADO ---
// 3
// 5 3.5
// 120
