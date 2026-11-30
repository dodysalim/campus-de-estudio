// C++ · CP2 · Strings
//
// EXPLICADO FÁCIL:
// En C++ moderno el texto se maneja con string, que sabe unirse, cortarse y buscarse
// solo, a diferencia del antiguo arreglo de caracteres de C.
//
// FÓRMULAS / SINTAXIS:
//   string s = "hola";
//   s.length()
//   s.substr(a, n)
//   s.find(x)
//   s + t
//   stoi(s)
//   to_string(n)

#include <iostream>
#include <string>
using namespace std;
int main() {
    string s = "Programar en C++";
    cout << s.length() << endl;
    cout << s.substr(0, 9) << endl;
    cout << s.find("C++") << endl;
    string t = s + " es genial";
    cout << t << endl;
    cout << stoi("42") + 8 << " " << to_string(3.5) << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// 16
// Programar
// 13
// Programar en C++ es genial
// 50 3.500000
