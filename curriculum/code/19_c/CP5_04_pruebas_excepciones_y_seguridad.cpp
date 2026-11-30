// C++ · CP5 · Pruebas, excepciones y seguridad
//
// EXPLICADO FÁCIL:
// En C++, un fallo de memoria no avisa: corrompe todo en silencio. Por eso un senior
// usa pruebas, herramientas y reglas claras de seguridad.
//
// FÓRMULAS / SINTAXIS:
//   GoogleTest
//   Catch2
//   fuzzing
//   noexcept
//   std::optional
//   std::expected
//   span
//   Core Guidelines

#include <iostream>
#include <optional>
#include <stdexcept>
#include <vector>
std::optional<int> dividir(int a, int b) {
    if (b == 0) return std::nullopt;
    return a / b;
}
int main() {
    std::cout << dividir(10, 2).value_or(-1) << " " << dividir(1, 0).value_or(-1) << "\n";
    std::vector<int> v{1, 2, 3};
    try { std::cout << v.at(10); }
    catch (const std::out_of_range&) { std::cout << "fuera de rango\n"; }
}

// --- RESULTADO ESPERADO ---
// 5 -1
// fuera de rango
