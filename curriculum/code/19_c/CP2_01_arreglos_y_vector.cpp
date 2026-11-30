// C++ · CP2 · Arreglos y vector
//
// EXPLICADO FÁCIL:
// Un arreglo es una fila de casilleros de tamaño fijo; un vector es una fila elástica
// que crece cuando hace falta. En la práctica casi siempre usas vector.
//
// FÓRMULAS / SINTAXIS:
//   vector<int> v;
//   v.push_back(x)
//   v.size()
//   v[i]
//   sort(v.begin(), v.end())
//   for (int x : v)

#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;
int main() {
    vector<int> notas = {15, 9, 18};
    notas.push_back(12);
    sort(notas.begin(), notas.end());
    for (int n : notas) cout << n << " ";
    cout << endl << "Tamaño: " << notas.size() << endl;
    int suma = 0;
    for (int n : notas) suma += n;
    cout << "Promedio: " << static_cast<double>(suma) / notas.size() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 9 12 15 18
// Tamaño: 4
// Promedio: 13.5
