// C++ · CP4 · STL: contenedores y algoritmos
//
// EXPLICADO FÁCIL:
// La STL es una caja de herramientas lista: vector para listas, map para diccionarios
// y algoritmos como sort o find que funcionan con todos.
//
// FÓRMULAS / SINTAXIS:
//   vector
//   unordered_map
//   sort
//   find_if
//   accumulate
//   transform
//   ranges

#include <algorithm>
#include <iostream>
#include <numeric>
#include <ranges>
#include <vector>
int main() {
    std::vector<int> v{5, 2, 9, 1, 7};
    std::ranges::sort(v);
    for (int x : v) std::cout << x << " ";
    std::cout << "\n";
    std::cout << std::accumulate(v.begin(), v.end(), 0) << "\n";
    auto pares_cuad = v | std::views::filter([](int x) { return x % 2 == 1; }) | std::views::transform([](int x) { return x * x; });
    for (int x : pares_cuad) std::cout << x << " ";
    std::cout << "\n";
}

// --- RESULTADO ESPERADO ---
// 1 2 5 7 9
// 24
// 1 25 49 81
