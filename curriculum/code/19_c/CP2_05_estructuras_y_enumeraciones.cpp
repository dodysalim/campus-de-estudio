// C++ · CP2 · Estructuras y enumeraciones
//
// EXPLICADO FÁCIL:
// Una estructura es una ficha que junta varios datos de distinto tipo: nombre, edad y
// altura de una persona.
//
// FÓRMULAS / SINTAXIS:
//   struct Persona { string nombre; int edad; };
//   p.nombre
//   ptr->nombre
//   enum class Color { Rojo, Verde }

#include <iostream>
#include <vector>
#include <string>
using namespace std;
struct Persona { string nombre; int edad; };
enum class Nivel { Bajo, Medio, Alto };
int main() {
    vector<Persona> grupo = {{"Ana", 28}, {"Luis", 35}, {"Sofía", 30}};
    int total = 0;
    for (const auto& p : grupo) { cout << p.nombre << " " << p.edad << endl; total += p.edad; }
    cout << "Edad media: " << total / grupo.size() << endl;
    Nivel n = Nivel::Medio;
    cout << (n == Nivel::Medio ? "Nivel medio" : "otro") << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// Ana 28
// Luis 35
// Sofía 30
// Edad media: 31
// Nivel medio
