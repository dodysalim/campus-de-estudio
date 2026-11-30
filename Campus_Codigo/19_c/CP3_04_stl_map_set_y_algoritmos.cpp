// C++ · CP3 · STL: map, set y algoritmos
//
// EXPLICADO FÁCIL:
// La STL es una caja de herramientas lista: contenedores para guardar datos (como map,
// la agenda de contactos) y algoritmos para ordenar, buscar y contar sin escribir
// bucles a mano.
//
// FÓRMULAS / SINTAXIS:
//   map<K,V>
//   unordered_map
//   set
//   sort
//   find
//   count_if
//   accumulate
//   lambda [](…){…}

#include <iostream>
#include <map>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
int main() {
    map<string, int> stock = {{"laptop", 5}, {"mouse", 20}};
    stock["silla"] = 8;
    for (const auto& [nombre, cant] : stock) cout << nombre << ": " << cant << endl;
    vector<int> v = {5, 3, 8, 1, 9};
    sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
    for (int x : v) cout << x << " ";
    cout << endl;
    cout << accumulate(v.begin(), v.end(), 0) << " " << count_if(v.begin(), v.end(), [](int x) { return x > 4; }) << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// laptop: 5
// mouse: 20
// silla: 8
// 9 8 5 3 1
// 26 3
