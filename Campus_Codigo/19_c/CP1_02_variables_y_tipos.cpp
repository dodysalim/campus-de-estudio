// C++ · CP1 · Variables y tipos
//
// EXPLICADO FÁCIL:
// En C++ cada caja tiene un tamaño y un tipo fijos: una caja para enteros, otra para
// decimales, otra para letras. Si metes algo que no cabe, se pierde información.
//
// FÓRMULAS / SINTAXIS:
//   int x = 5;
//   double d = 3.14;
//   char c = 'A';
//   bool b = true;
//   string s = "hola";
//   const int N = 10;
//   auto v = 2.5;

int edad = 28;
double altura = 1.65;
char inicial = 'A';
bool estudiante = true;
string nombre = "Ana";
const int MAXIMO = 100;
cout << nombre << " " << edad << " " << altura << " " << inicial << " " << estudiante << endl;
cout << 7 / 2 << " " << 7 / 2.0 << " " << static_cast<double>(7) / 2 << endl;
cout << sizeof(int) << " " << sizeof(double) << endl;

// --- RESULTADO ESPERADO ---
// Ana 28 1.65 A 1
// 3 3.5 3.5
// 4 8
