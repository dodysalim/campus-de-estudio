// C++ · CP3 · Proyecto: gestor de calificaciones
//
// EXPLICADO FÁCIL:
// Juntas clases, vectores y algoritmos: una pequeña aplicación que guarda alumnos,
// calcula promedios y muestra el mejor. Es el tipo de ejercicio con el que se aprende
// C++ de verdad.
//
// FÓRMULAS / SINTAXIS:
//   class Alumno
//   vector<Alumno>
//   algoritmos
//   -Wall -Wextra
//   CMake
//   GoogleTest

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <numeric>
using namespace std;
class Alumno {
    string nombre; vector<double> notas;
public:
    Alumno(string n, vector<double> ns) : nombre(n), notas(ns) {}
    string getNombre() const { return nombre; }
    double promedio() const { return accumulate(notas.begin(), notas.end(), 0.0) / notas.size(); }
};
int main() {
    vector<Alumno> curso = { {"Ana", {18, 16, 17}}, {"Luis", {12, 14, 13}}, {"Sofía", {19, 20, 18}} };
    auto mejor = max_element(curso.begin(), curso.end(), [](const Alumno& a, const Alumno& b) { return a.promedio() < b.promedio(); });
    for (const auto& a : curso) cout << a.getNombre() << ": " << a.promedio() << endl;
    cout << "Mejor: " << mejor->getNombre() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// Ana: 17
// Luis: 13
// Sofía: 19
// Mejor: Sofía
